import { createClient } from "https://esm.sh/@supabase/supabase-js@2";

const cors = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const json = (body: unknown, status = 200) =>
  new Response(JSON.stringify(body), { status, headers: { ...cors, "Content-Type": "application/json" } });

const url = Deno.env.get("SUPABASE_URL")!;
const anonKey = Deno.env.get("SUPABASE_ANON_KEY")!;
const serviceKey = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!;
const admin = createClient(url, serviceKey, { auth: { autoRefreshToken: false, persistSession: false } });

function bytesToHex(bytes: Uint8Array) {
  return [...bytes].map((b) => b.toString(16).padStart(2, "0")).join("");
}
function hexToBytes(hex: string) {
  return new Uint8Array((hex.match(/.{1,2}/g) || []).map((x) => parseInt(x, 16)));
}
async function hashPin(pin: string, saltHex: string) {
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(pin), "PBKDF2", false, ["deriveBits"]);
  const bits = await crypto.subtle.deriveBits(
    { name: "PBKDF2", salt: hexToBytes(saltHex), iterations: 310000, hash: "SHA-256" },
    key,
    256,
  );
  return bytesToHex(new Uint8Array(bits));
}
function constantTimeEqual(a: string, b: string) {
  if (a.length !== b.length) return false;
  let diff = 0;
  for (let i = 0; i < a.length; i++) diff |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return diff === 0;
}
function randomHex(bytes = 24) {
  const b = crypto.getRandomValues(new Uint8Array(bytes));
  return bytesToHex(b);
}
function randomCode() {
  const chars = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";
  const b = crypto.getRandomValues(new Uint8Array(8));
  return [...b].map((v) => chars[v % chars.length]).join("");
}
async function parentUser(req: Request) {
  const auth = req.headers.get("Authorization");
  if (!auth) return null;
  const client = createClient(url, anonKey, { global: { headers: { Authorization: auth } }, auth: { persistSession: false } });
  const { data, error } = await client.auth.getUser();
  return error ? null : data.user;
}
async function ownedStudent(parentId: string, studentId: string) {
  const { data, error } = await admin.from("students").select("id,family_id,auth_user_id,login_code")
    .eq("id", studentId).maybeSingle();
  if (error || !data) return null;
  const { data: family } = await admin.from("families").select("id")
    .eq("id", data.family_id).eq("owner_user_id", parentId).maybeSingle();
  return family ? data : null;
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors });
  if (req.method !== "POST") return json({ error: "Méthode non autorisée." }, 405);
  try {
    const body = await req.json();
    const action = String(body.action || "");

    if (action === "login") {
      const code = String(body.login_code || "").trim().toUpperCase();
      const pin = String(body.pin || "");
      if (!/^[A-HJ-NP-Z2-9]{8}$/.test(code) || !/^\d{4,6}$/.test(pin)) {
        return json({ error: "Code élève ou PIN invalide." }, 400);
      }
      const { data: attempt } = await admin.from("student_login_attempts").select("*").eq("login_code", code).maybeSingle();
      if (attempt?.locked_until && new Date(attempt.locked_until).getTime() > Date.now()) {
        return json({ error: "Trop de tentatives. Réessaie dans 15 minutes." }, 429);
      }
      const { data: student } = await admin.from("students")
        .select("id,display_name,auth_user_id,login_code,pin_salt,pin_hash,student_login_enabled")
        .eq("login_code", code).eq("student_login_enabled", true).maybeSingle();

      const valid = !!student?.pin_hash && !!student?.pin_salt &&
        constantTimeEqual(await hashPin(pin, student.pin_salt), student.pin_hash);
      if (!valid) {
        const now = Date.now();
        const withinWindow = attempt && now - new Date(attempt.window_started_at).getTime() < 15 * 60 * 1000;
        const count = withinWindow ? (attempt.failed_attempts || 0) + 1 : 1;
        await admin.from("student_login_attempts").upsert({
          login_code: code, failed_attempts: count,
          window_started_at: withinWindow ? attempt.window_started_at : new Date().toISOString(),
          locked_until: count >= 5 ? new Date(now + 15 * 60 * 1000).toISOString() : null,
        });
        return json({ error: "Code élève ou PIN incorrect." }, 401);
      }
      await admin.from("student_login_attempts").delete().eq("login_code", code);
      const email = `student-${student.id}@students.capce1d.invalid`;
      const { data: link, error: linkError } = await admin.auth.admin.generateLink({ type: "magiclink", email });
      if (linkError || !link?.properties?.hashed_token) {
        return json({ error: "Impossible de créer la session élève." }, 500);
      }
      return json({ token_hash: link.properties.hashed_token, display_name: student.display_name });
    }

    if (action === "set_pin" || action === "disable") {
      const parent = await parentUser(req);
      if (!parent) return json({ error: "Connexion parent requise." }, 401);
      const studentId = String(body.student_id || "");
      const student = await ownedStudent(parent.id, studentId);
      if (!student) return json({ error: "Profil introuvable dans cette famille." }, 404);

      if (action === "disable") {
        if (student.auth_user_id) {
          const { error } = await admin.auth.admin.deleteUser(student.auth_user_id);
          if (error) return json({ error: "Impossible de désactiver la session élève : " + error.message }, 500);
        }
        const { error } = await admin.from("students").update({
          auth_user_id: null, login_code: null, pin_salt: null, pin_hash: null, student_login_enabled: false,
        }).eq("id", studentId);
        if (error) return json({ error: error.message }, 500);
        return json({ ok: true });
      }

      const pin = String(body.pin || "");
      if (!/^\d{4,6}$/.test(pin)) return json({ error: "Le PIN doit contenir 4 à 6 chiffres." }, 400);
      let authUserId = student.auth_user_id;
      let loginCode = student.login_code;
      if (!authUserId) {
        const { data: created, error } = await admin.auth.admin.createUser({
          email: `student-${studentId}@students.capce1d.invalid`,
          password: randomHex(32), email_confirm: true, user_metadata: { role: "student", student_id: studentId },
        });
        if (error || !created.user) return json({ error: "Création du compte élève impossible : " + (error?.message || "") }, 500);
        authUserId = created.user.id;
      }
      if (!loginCode) loginCode = randomCode();
      const salt = randomHex(16);
      const digest = await hashPin(pin, salt);
      const { error } = await admin.from("students").update({
        auth_user_id: authUserId, login_code: loginCode, pin_salt: salt,
        pin_hash: digest, student_login_enabled: true,
      }).eq("id", studentId);
      if (error) return json({ error: error.message }, 500);
      return json({ ok: true, login_code: loginCode });
    }

    return json({ error: "Action inconnue." }, 400);
  } catch (e) {
    console.error(e);
    return json({ error: "Erreur interne du service d'accès élève." }, 500);
  }
});
