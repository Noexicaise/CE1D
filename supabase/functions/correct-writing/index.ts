import { createClient } from "https://esm.sh/@supabase/supabase-js@2";
const corsHeaders = { "Access-Control-Allow-Origin": Deno.env.get("APP_ORIGIN") || "*", "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type", "Access-Control-Allow-Methods": "POST, OPTIONS" };
const feedbackSchema = {
  type: "OBJECT",
  properties: {
    overall: { type: "STRING" }, strengths: { type: "STRING" }, improvements: { type: "STRING" }, next_step: { type: "STRING" }, suggested_score: { type: "NUMBER" },
    criteria: { type: "ARRAY", items: { type: "OBJECT", properties: { name: { type: "STRING" }, comment: { type: "STRING" }, evidence: { type: "STRING" }, suggested_points: { type: "NUMBER" } }, required: ["name", "comment", "suggested_points"] } },
    corrections: { type: "ARRAY", items: { type: "OBJECT", properties: { excerpt: { type: "STRING" }, suggestion: { type: "STRING" }, explanation: { type: "STRING" } }, required: ["excerpt", "suggestion", "explanation"] } },
  }, required: ["overall", "strengths", "improvements", "next_step", "suggested_score", "criteria", "corrections"],
};
Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: corsHeaders });
  const json = (body: unknown, status = 200) => new Response(JSON.stringify(body), { status, headers: { ...corsHeaders, "Content-Type": "application/json" } });
  if (req.method !== "POST") return json({ error: "Method not allowed" }, 405);
  try {
    const authHeader = req.headers.get("Authorization") || "";
    const token = authHeader.startsWith("Bearer ") ? authHeader.slice(7) : "";
    if (!token) return json({ error: "Authentification requise." }, 401);
    const supabaseUrl = Deno.env.get("SUPABASE_URL"), supabaseAnonKey = Deno.env.get("SUPABASE_ANON_KEY"), apiKey = Deno.env.get("GEMINI_API_KEY");
    if (!supabaseUrl || !supabaseAnonKey || !apiKey) return json({ error: "Configuration serveur incomplète.", details: "Vérifie les secrets Supabase SUPABASE_URL, SUPABASE_ANON_KEY et GEMINI_API_KEY." }, 500);
    const supabase = createClient(supabaseUrl, supabaseAnonKey, { global: { headers: { Authorization: `Bearer ${token}` } }, auth: { persistSession: false } });
    const { data: userData, error: userError } = await supabase.auth.getUser(token);
    if (userError || !userData.user) return json({ error: "Session invalide ou expirée." }, 401);
    const body = await req.json(), mode = body.mode === "rubric" ? "rubric" : "writing", prompt = String(body.prompt || "").slice(0, 5000), answer = String(body.answer || "").slice(0, 12000);
    const language = body.language === "nl" ? "nl" : "fr", points = Math.max(1, Math.min(30, Number(body.points) || 10));
    const rubric = Array.isArray(body.rubric) ? body.rubric.slice(0, 12).map((r: any) => ({ criterion: String(r.criterion || "").slice(0, 300), points: Math.max(0, Number(r.points) || 0) })) : [];
    const chapter = String(body.chapter || "Production écrite").slice(0, 120), subject = String(body.subject || "").slice(0, 80), expectedAnswer = String(body.expectedAnswer || "").slice(0, 5000), explanation = String(body.explanation || "").slice(0, 5000);
    if (!prompt.trim() || !answer.trim()) return json({ error: "La consigne et le texte sont nécessaires." }, 400);
    if (mode === "writing" && answer.length < 20) return json({ error: "Le texte est trop court pour une correction utile." }, 400);
    if (mode === "rubric" && answer.length < 3) return json({ error: "La réponse est trop courte pour être analysée." }, 400);
    if (mode === "rubric" && rubric.length === 0) return json({ error: "Aucun critère de correction n’est disponible pour cet exercice." }, 400);
    const languageInstruction = language === "nl"
      ? "Évalue une production en NÉERLANDAIS au niveau CE1D A2-. Rédige le retour pédagogique en FRANÇAIS, mais conserve les exemples corrigés en néerlandais. Accepte les erreurs élémentaires si le message reste compréhensible. La phrase simple est la référence. N'exige pas un niveau supérieur à A2-."
      : "Évalue une production en FRANÇAIS au niveau CE1D. Rédige le retour pédagogique en français et propose des corrections en français.";
    const system = mode === "rubric"
      ? `Tu es un assistant pédagogique prudent pour un élève de 12 à 14 ans en Fédération Wallonie-Bruxelles. Rédige le retour en français, sauf les exemples linguistiques en néerlandais si la matière est le néerlandais. Analyse le raisonnement et le contenu par rapport à chaque critère, pas la qualité rédactionnelle sauf si elle est explicitement évaluée. Accepte les formulations équivalentes et les méthodes alternatives valides. N'invente jamais une étape absente. Cite un élément exact de la réponse comme preuve, ou indique qu'aucune preuve n'est présente. Le score est indicatif et ne remplace jamais l'auto-correction ni une correction enseignante. Respecte strictement les maxima par critère et le total.`
      : `Tu es un correcteur pédagogique prudent pour un élève du premier degré secondaire en Fédération Wallonie-Bruxelles. ${languageInstruction}
Évalue uniquement le texte fourni par rapport à la consigne et aux critères. Ne fabrique pas d'erreurs. Distingue le respect de la tâche, le contenu, l'organisation et les ressources linguistiques. Un texte court ou imparfait ne doit pas être pénalisé deux fois pour la même erreur. Le score est indicatif, jamais une note officielle. Pour chaque critère, propose des points cohérents avec le barème et n'excède jamais le maximum indiqué. Les corrections doivent citer un court extrait exact et proposer une amélioration adaptée au niveau. Si un critère n'est pas applicable, explique-le et attribue zéro point pour ce critère.`;
    const rubricModeInstruction = mode === "rubric" ? `Tu analyses une réponse courte ou un raisonnement à partir d’une grille d’auto-correction. Ne corriges PAS une production écrite comme une rédaction si ce n’est pas la tâche. Pour CHAQUE critère, indique précisément si la réponse le satisfait totalement, partiellement ou pas du tout, cite un élément observable de la réponse (ou indique qu’aucun élément ne le démontre), explique le jugement en termes accessibles et attribue des points entre 0 et le maximum du critère. Accepte les formulations équivalentes et les raisonnements valides même si les mots diffèrent du corrigé. Ne récompense pas une information absente. Ne donne pas de point sur la seule base d’une supposition. Le total ne peut jamais dépasser le barème. Le corrigé fourni est une référence, mais une réponse alternative scientifiquement ou mathématiquement correcte doit être reconnue. ` : "";
    const user = `Mode : ${mode}\nMatière : ${subject}\nMatière / chapitre : ${chapter}\nConsigne : ${prompt}\nBarème : ${JSON.stringify(rubric)}\nMaximum : ${points} points\nCorrigé attendu : ${expectedAnswer}\nExplication pédagogique : ${explanation}\nRéponse de l'élève :\n${answer}\n\n${rubricModeInstruction}Donne un retour bienveillant, concret et adapté à un élève de 12-14 ans.`;
    const model = Deno.env.get("GEMINI_MODEL") || "gemini-3.8-flash";
    const response = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(model)}:generateContent`, {
      method: "POST", headers: { "x-goog-api-key": apiKey, "Content-Type": "application/json" },
      body: JSON.stringify({
        systemInstruction: { parts: [{ text: system }] },
        contents: [{ role: "user", parts: [{ text: user }] }],
        generationConfig: { responseMimeType: "application/json", responseSchema: feedbackSchema, temperature: 0.2, maxOutputTokens: 8192 },
      }),
    });
    let result: any;
    try { result = await response.json(); } catch { result = null; }
    if (!response.ok) {
      const upstreamMessage = String(result?.error?.message || result?.message || "Erreur renvoyée par l’API Gemini.").slice(0, 500);
      console.error("correct-writing Gemini error", response.status, upstreamMessage);
      const friendly = response.status === 429 ? "Quota Gemini temporairement atteint." : response.status === 403 || response.status === 401 ? "La clé Gemini est refusée ou n’a pas accès à l’API." : "Gemini a refusé la demande.";
      return json({ error: friendly, details: upstreamMessage, upstream_status: response.status }, 502);
    }
    const outputText = result?.candidates?.[0]?.content?.parts?.map((part: any) => part.text || "").join("").trim();
    if (!outputText) {
      const reason = result?.promptFeedback?.blockReason || result?.candidates?.[0]?.finishReason || "Réponse vide";
      console.error("correct-writing Gemini empty response", reason);
      return json({ error: "Gemini n’a pas produit de correction exploitable.", details: String(reason).slice(0, 200) }, 502);
    }
    const feedback = JSON.parse(outputText);
    feedback.suggested_score = Math.max(0, Math.min(points, Number(feedback.suggested_score) || 0));
    return json({ feedback });
  } catch (error) {
    const message = error instanceof Error ? error.message : "Erreur inconnue";
    console.error("correct-writing internal error", message);
    return json({ error: "Erreur interne pendant la correction IA.", details: message.slice(0, 300) }, 500);
  }
});
