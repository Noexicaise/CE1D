import { createClient } from "https://esm.sh/@supabase/supabase-js@2";
const configuredOrigin = (Deno.env.get("APP_ORIGIN") || "").replace(/\/$/, "");
const corsHeaders = (origin: string) => ({
  "Access-Control-Allow-Origin": configuredOrigin && origin === configuredOrigin ? configuredOrigin : "null",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
  "Vary": "Origin",
});
const feedbackJsonSchema = {
  type: "object",
  additionalProperties: false,
  properties: {
    overall: { type: "string" },
    strengths: { type: "string" },
    improvements: { type: "string" },
    next_step: { type: "string" },
    suggested_score: { type: "number" },
    criteria: { type: "array", items: { type: "object", additionalProperties: false, properties: {
      criterion_id: { type: "string" }, name: { type: "string" }, comment: { type: "string" }, evidence: { type: "string" }, suggested_points: { type: "number" }
    }, required: ["criterion_id", "name", "comment", "evidence", "suggested_points"] } },
    corrections: { type: "array", items: { type: "object", additionalProperties: false, properties: {
      excerpt: { type: "string" }, suggestion: { type: "string" }, explanation: { type: "string" }
    }, required: ["excerpt", "suggestion", "explanation"] } },
  },
  required: ["overall", "strengths", "improvements", "next_step", "suggested_score", "criteria", "corrections"],
};
Deno.serve(async (req) => {
  const origin = (req.headers.get("Origin") || "").replace(/\/$/, "");
  const allowedOrigin = !!configuredOrigin && origin === configuredOrigin;
  const headers = corsHeaders(origin);
  if (req.method === "OPTIONS") return new Response(allowedOrigin ? "ok" : "origin denied", { status: allowedOrigin ? 200 : 403, headers });
  const json = (body: unknown, status = 200) => new Response(JSON.stringify(body), { status, headers: { ...headers, "Content-Type": "application/json" } });
  if (!allowedOrigin) return json({ error: "Origine non autorisée." }, 403);
  if (req.method !== "POST") return json({ error: "Method not allowed" }, 405);
  try {
    const authHeader = req.headers.get("Authorization") || "";
    const token = authHeader.startsWith("Bearer ") ? authHeader.slice(7) : "";
    if (!token) return json({ error: "Authentification requise." }, 401);
    const supabaseUrl = Deno.env.get("SUPABASE_URL"), supabaseAnonKey = Deno.env.get("SUPABASE_ANON_KEY"), serviceRoleKey = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY"), apiKey = Deno.env.get("OPENAI_API_KEY");
    if (!supabaseUrl || !supabaseAnonKey || !serviceRoleKey || !apiKey || !configuredOrigin) return json({ error: "Configuration serveur incomplète.", details: "Vérifie les secrets SUPABASE_URL, SUPABASE_ANON_KEY, SUPABASE_SERVICE_ROLE_KEY, OPENAI_API_KEY et APP_ORIGIN." }, 500);
    const supabase = createClient(supabaseUrl, supabaseAnonKey, { global: { headers: { Authorization: `Bearer ${token}` } }, auth: { persistSession: false } });
    const { data: userData, error: userError } = await supabase.auth.getUser(token);
    if (userError || !userData.user) return json({ error: "Session invalide ou expirée." }, 401);
    const body = await req.json(), mode = body.mode === "rubric" ? "rubric" : "writing", prompt = String(body.prompt || "").slice(0, 5000), answer = String(body.answer || "").slice(0, 12000);
    const language = body.language === "nl" ? "nl" : "fr", points = Math.max(1, Math.min(30, Number(body.points) || 10));
    const rubric = Array.isArray(body.rubric) ? body.rubric.slice(0, 12).map((r: any, i: number) => {
      const criterion = String(r.criterion || "").slice(0, 300);
      const slug = criterion.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 60);
      return { criterion_id: String(r.criterion_id || r.criterionId || r.id || `criterion-${i + 1}-${slug}`).slice(0, 120), criterion, points: Math.max(0, Number(r.points) || 0) };
    }) : [];
    const chapter = String(body.chapter || "Production écrite").slice(0, 120), subject = String(body.subject || "").slice(0, 80), expectedAnswer = String(body.expectedAnswer || "").slice(0, 5000), explanation = String(body.explanation || "").slice(0, 5000);
    if (!prompt.trim() || !answer.trim()) return json({ error: "La consigne et le texte sont nécessaires." }, 400);
    if (mode === "writing" && answer.length < 20) return json({ error: "Le texte est trop court pour une correction utile." }, 400);
    if (mode === "rubric" && answer.length < 3) return json({ error: "La réponse est trop courte pour être analysée." }, 400);
    if (mode === "rubric" && rubric.length === 0) return json({ error: "Aucun critère de correction n’est disponible pour cet exercice." }, 400);
    // Quota journalier par compte : le contrôle est atomique côté PostgreSQL.
    const adminClient = createClient(supabaseUrl, serviceRoleKey, { auth: { persistSession: false } });
    const dailyLimit = Math.max(1, Math.min(50, Number(Deno.env.get("CORRECT_WRITING_DAILY_LIMIT") || 10)));
    const { data: quota, error: quotaError } = await adminClient.rpc("consume_correct_writing_quota", { p_user_id: userData.user.id, p_limit: dailyLimit });
    if (quotaError) {
      console.error("correct-writing quota error", quotaError.message);
      return json({ error: "Le contrôle du quota est momentanément indisponible." }, 503);
    }
    if (!quota?.allowed) return json({ error: `Limite quotidienne de ${dailyLimit} corrections IA atteinte. Réessaie demain.` }, 429);
    const languageInstruction = language === "nl"
      ? "Évalue une production en NÉERLANDAIS au niveau CE1D A2-. Rédige le retour pédagogique en FRANÇAIS, mais conserve les exemples corrigés en néerlandais. Accepte les erreurs élémentaires si le message reste compréhensible. La phrase simple est la référence. N'exige pas un niveau supérieur à A2-."
      : "Évalue une production en FRANÇAIS au niveau CE1D. Rédige le retour pédagogique en français et propose des corrections en français.";
    const system = mode === "rubric"
      ? "Tu es un assistant pédagogique prudent pour un élève de 12 à 14 ans en Fédération Wallonie-Bruxelles. Rédige le retour en français, sauf les exemples linguistiques en néerlandais si la matière est le néerlandais. Analyse le raisonnement et le contenu par rapport à chaque critère, pas la qualité rédactionnelle sauf si elle est explicitement évaluée. Accepte les formulations équivalentes et les méthodes alternatives valides. N'invente jamais une étape absente. Cite un élément exact de la réponse comme preuve, ou indique qu'aucune preuve n'est présente. Le score est indicatif et ne remplace jamais l'auto-correction ni une correction enseignante. Respecte strictement les maxima par critère et le total."
      : `Tu es un correcteur pédagogique prudent pour un élève du premier degré secondaire en Fédération Wallonie-Bruxelles. ${languageInstruction}
Évalue uniquement le texte fourni par rapport à la consigne et aux critères. Ne fabrique pas d'erreurs. Distingue le respect de la tâche, le contenu, l'organisation et les ressources linguistiques. Un texte court ou imparfait ne doit pas être pénalisé deux fois pour la même erreur. Le score est indicatif, jamais une note officielle. Pour chaque critère, propose des points cohérents avec le barème et n'excède jamais le maximum indiqué. Les corrections doivent citer un court extrait exact et proposer une amélioration adaptée au niveau. Si un critère n'est pas applicable, explique-le et attribue zéro point pour ce critère.`;
    const rubricModeInstruction = mode === "rubric" ? "Tu analyses une réponse courte ou un raisonnement à partir d’une grille d’auto-correction. Pour chaque critère, renvoie exactement son criterion_id reçu dans le barème ; ne réordonne pas et n'invente aucun identifiant. Ne corriges PAS une production écrite comme une rédaction si ce n’est pas la tâche. Pour CHAQUE critère, indique précisément si la réponse le satisfait totalement, partiellement ou pas du tout, cite un élément observable de la réponse (ou indique qu’aucun élément ne le démontre), explique le jugement en termes accessibles et attribue des points entre 0 et le maximum du critère. Accepte les formulations équivalentes et les raisonnements valides même si les mots diffèrent du corrigé. Ne récompense pas une information absente. Ne donne pas de point sur la seule base d’une supposition. Le total ne peut jamais dépasser le barème. Le corrigé fourni est une référence, mais une réponse alternative scientifiquement ou mathématiquement correcte doit être reconnue." : "";
    const user = `Mode : ${mode}\nMatière : ${subject}\nMatière / chapitre : ${chapter}\nConsigne : ${prompt}\nBarème : ${JSON.stringify(rubric)}\nMaximum : ${points} points\nCorrigé attendu : ${expectedAnswer}\nExplication pédagogique : ${explanation}\nRéponse de l'élève :\n${answer}\n\n${rubricModeInstruction}Si tu produis des critères, chaque critère doit reprendre exactement le criterion_id du barème reçu. Donne un retour bienveillant, concret et adapté à un élève de 12-14 ans.`;
    const model = Deno.env.get("OPENAI_MODEL") || "gpt-6-luna";
    const effortValue = Deno.env.get("OPENAI_REASONING_EFFORT") || "medium";
    const reasoningEffort = ["low", "medium", "high", "xhigh", "max", "none"].includes(effortValue) ? effortValue : "medium";
    const isGpt6Model = /^gpt-6(?:\.|-)/.test(model);
    const response = await fetch("https://api.openai.com/v1/responses", {
      method: "POST", headers: { "Authorization": `Bearer ${apiKey}`, "Content-Type": "application/json" },
      body: JSON.stringify({
        model, store: false, max_output_tokens: 4000,
        ...(isGpt6Model ? { reasoning: { effort: reasoningEffort } } : { temperature: 0.2 }),
        input: [ { role: "system", content: [{ type: "input_text", text: system }] }, { role: "user", content: [{ type: "input_text", text: user }] } ],
        text: { format: { type: "json_schema", name: "student_feedback", strict: true, schema: feedbackJsonSchema } },
      }),
    });
    let result: any;
    try { result = await response.json(); } catch { result = null; }
    if (!response.ok) {
      const upstreamMessage = String(result?.error?.message || result?.message || "Erreur renvoyée par l’API OpenAI.").slice(0, 500);
      console.error("correct-writing OpenAI error", response.status, upstreamMessage);
      const friendly = response.status === 429 ? "Limite d’utilisation OpenAI temporairement atteinte." : response.status === 403 || response.status === 401 ? "La clé OpenAI est refusée ou n’a pas accès à l’API." : "OpenAI a refusé la demande.";
      return json({ error: friendly, details: upstreamMessage, upstream_status: response.status }, 502);
    }
    const outputText = (result?.output || []).flatMap((item: any) => item?.type === "message" ? (item.content || []).filter((part: any) => part.type === "output_text").map((part: any) => part.text || "") : []).join("").trim();
    if (!outputText) {
      const reason = result?.incomplete_details?.reason || result?.status || "Réponse vide";
      console.error("correct-writing OpenAI empty response", reason);
      return json({ error: "OpenAI n’a pas produit de correction exploitable.", details: String(reason).slice(0, 200) }, 502);
    }
    const feedback = JSON.parse(outputText);
    feedback.suggested_score = Math.max(0, Math.min(points, Number(feedback.suggested_score) || 0));
    if (Array.isArray(feedback.criteria)) {
      const byId = new Map(rubric.map((r: any) => [r.criterion_id, r]));
      const seen = new Set<string>();
      const rubricOrder = new Map(rubric.map((r: any, i: number) => [r.criterion_id, i]));
      feedback.criteria = feedback.criteria.filter((c: any) => byId.has(String(c.criterion_id)) && !seen.has(String(c.criterion_id)) && (seen.add(String(c.criterion_id)), true)).map((c: any) => {
        const source = byId.get(String(c.criterion_id)) as any;
        return { ...c, name: source.criterion, suggested_points: Math.max(0, Math.min(source.points, Number(c.suggested_points) || 0)) };
      }).sort((a: any, b: any) => Number(rubricOrder.get(a.criterion_id) ?? 999) - Number(rubricOrder.get(b.criterion_id) ?? 999));
    }
    return json({ feedback });
  } catch (error) {
    const message = error instanceof Error ? error.message : "Erreur inconnue";
    console.error("correct-writing internal error", message);
    return json({ error: "Erreur interne pendant la correction IA.", details: message.slice(0, 300) }, 500);
  }
});
