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
    if (!supabaseUrl || !supabaseAnonKey || !apiKey || !configuredOrigin) return json({ error: "Configuration serveur incomplète.", details: "Vérifie les secrets SUPABASE_URL, SUPABASE_ANON_KEY, OPENAI_API_KEY et APP_ORIGIN." }, 500);
    const supabase = createClient(supabaseUrl, supabaseAnonKey, { global: { headers: { Authorization: `Bearer ${token}` } }, auth: { persistSession: false } });
    const { data: userData, error: userError } = await supabase.auth.getUser(token);
    if (userError || !userData.user) return json({ error: "Session invalide ou expirée." }, 401);
    const body = await req.json(), mode = body.mode === "rubric" ? "rubric" : "writing", prompt = String(body.prompt || "").slice(0, 5000), answer = String(body.answer || "").slice(0, 12000);
    const language = body.language === "nl" ? "nl" : "fr", points = Math.max(1, Math.min(30, Number(body.points) || 10));
    const rubric = Array.isArray(body.rubric) ? body.rubric.slice(0, 12).map((r: any, i: number) => {
      const criterion = String(r.criterion || "").slice(0, 300);
      const slug = criterion.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 60);
      const parts = Array.isArray(r.parts) ? r.parts.slice(0, 8).map((part: any) => ({
        label: String(part.label || "").slice(0, 240),
        points: Number(part.points),
        accepted: Array.isArray(part.accepted) ? part.accepted.slice(0, 12).map((value: any) => String(value).slice(0, 120)) : [],
      })) : [];
      const accepted = Array.isArray(r.accepted) ? r.accepted.slice(0, 16).map((value: any) => String(value).slice(0, 120)) : [];
      const exclusiveGroup = typeof r.exclusiveGroup === "string" ? r.exclusiveGroup.trim().slice(0, 80) : "";
      return { criterion_id: String(r.criterion_id || r.criterionId || r.id || `criterion-${i + 1}-${slug}`).slice(0, 120), criterion, points: Number(r.points), ...(exclusiveGroup ? { exclusiveGroup } : {}), ...(parts.length ? { parts } : {}), ...(accepted.length ? { accepted } : {}) };
    }) : [];
    const chapter = String(body.chapter || "Production écrite").slice(0, 120), subject = String(body.subject || "").slice(0, 80), expectedAnswer = String(body.expectedAnswer || "").slice(0, 5000), explanation = String(body.explanation || "").slice(0, 5000);
    const allowedDrawingQuestions = new Set(["sci-circuit-schema-symboles-003", "sci-force-interaction-vecteurs-002", "sci-tri-organigramme-observations-003"]);
    const questionId = String(body.questionId || "").slice(0, 120);
    let drawingContext = "";
    if (body.drawing && allowedDrawingQuestions.has(questionId) && typeof body.drawing === "object" && body.drawing.question_id === questionId && Array.isArray(body.drawing.elements)) {
      const safeElements: any[] = [];
      for (const raw of body.drawing.elements.slice(0, 100)) {
        if (!raw || typeof raw !== "object") continue;
        const type = String(raw.type || "");
        if (type === "pen" && Array.isArray(raw.points)) {
          const points = raw.points.slice(0, 160).filter((p: any) => Array.isArray(p) && p.length >= 2 && Number.isFinite(Number(p[0])) && Number.isFinite(Number(p[1]))).map((p: any) => [Math.max(0, Math.min(600, Number(p[0]))), Math.max(0, Math.min(300, Number(p[1])))]);
          if (points.length) safeElements.push({ type, points });
        } else if (["line", "arrow", "rect", "diamond", "battery", "bulb", "switch"].includes(type)) {
          const x = (v: any) => Math.max(0, Math.min(600, Number.isFinite(Number(v)) ? Number(v) : 0));
          const y = (v: any) => Math.max(0, Math.min(300, Number.isFinite(Number(v)) ? Number(v) : 0));
          safeElements.push({ type, x1: x(raw.x1), y1: y(raw.y1), x2: x(raw.x2), y2: y(raw.y2) });
        }
      }
      const serialized = JSON.stringify({ viewBox: "0 0 600 300", elements: safeElements });
      if (safeElements.length && serialized.length <= 18000) drawingContext = serialized;
    }
    if (!prompt.trim() || (!answer.trim() && !(mode === "rubric" && drawingContext))) return json({ error: "La consigne et une réponse ou un schéma sont nécessaires." }, 400);
    if (mode === "writing" && answer.length < 20) return json({ error: "Le texte est trop court pour une correction utile." }, 400);
    // Une réponse très courte reste évaluable : le modèle attribue uniquement
    // les points démontrés et explique les éléments manquants. Seule une réponse
    // totalement vide est refusée par le contrôle général ci-dessus.
    if (mode === "rubric" && rubric.length === 0) return json({ error: "Aucun critère de correction n’est disponible pour cet exercice." }, 400);
    if (mode === "rubric") {
      const criterionIds = rubric.map((r: any) => r.criterion_id);
      if (new Set(criterionIds).size !== criterionIds.length) return json({ error: "La grille contient des identifiants de critères dupliqués." }, 400);
      if (rubric.some((r: any) => !Number.isFinite(r.points) || r.points <= 0)) return json({ error: "La grille contient un maximum de points invalide." }, 400);
      if (rubric.some((r: any) => Array.isArray(r.parts) && (!r.parts.length || r.parts.some((part: any) => !part.label.trim() || !Number.isFinite(part.points) || part.points <= 0) || Math.abs(r.parts.reduce((sum: number, part: any) => sum + part.points, 0) - r.points) > 0.001))) return json({ error: "Les sous-critères de la grille sont incomplets ou leur total est incohérent." }, 400);
      const exclusiveMaximums = new Map<string, number>();
      let rubricTotal = 0;
      for (const criterion of rubric) {
        const group = typeof criterion.exclusiveGroup === "string" ? criterion.exclusiveGroup : "";
        if (group) exclusiveMaximums.set(group, Math.max(exclusiveMaximums.get(group) || 0, criterion.points));
        else rubricTotal += criterion.points;
      }
      for (const maximum of exclusiveMaximums.values()) rubricTotal += maximum;
      if (Math.abs(rubricTotal - points) > 0.001) return json({ error: "Le total des critères ne correspond pas au maximum de la question." }, 400);
    }
    // Quota facultatif : aucune limite tant que le parent ne l’a pas activée.
    const { data: quotaSettings, error: settingsError } = await supabase.from("correct_writing_settings")
      .select("quota_enabled,daily_limit").eq("user_id", userData.user.id).maybeSingle();
    if (settingsError) {
      console.error("correct-writing settings error", settingsError.message);
      return json({ error: "Impossible de vérifier les paramètres de limitation IA. Réessaie plus tard ; aucun appel IA n’a été lancé." }, 503);
    }
    if (quotaSettings?.quota_enabled === true) {
      if (!serviceRoleKey) return json({ error: "La limitation IA est activée, mais le secret serveur SUPABASE_SERVICE_ROLE_KEY n’est pas configuré." }, 500);
      const admin = createClient(supabaseUrl, serviceRoleKey, { auth: { persistSession: false } });
      const configuredLimit = Number(quotaSettings.daily_limit || 20);
      const dailyLimit = Number.isInteger(configuredLimit) ? Math.max(1, Math.min(100, configuredLimit)) : 20;
      const { data: quotaRows, error: quotaError } = await admin.rpc("consume_correct_writing_quota", { p_user_id: userData.user.id, p_daily_limit: dailyLimit });
      if (quotaError || !Array.isArray(quotaRows) || !quotaRows.length) {
        console.error("correct-writing quota error", quotaError?.message || "No quota result");
        return json({ error: "Le contrôle du quota est momentanément indisponible. Réessaie plus tard ; aucun appel IA n’a été lancé." }, 503);
      }
      const quota = quotaRows[0];
      if (!quota.allowed) return json({ error: "Quota quotidien de corrections IA atteint.", quota: { used: quota.used, daily_limit: quota.daily_limit, resets_at: "00:00 UTC" } }, 429);
    }
    const languageInstruction = language === "nl"
      ? "Évalue une production en NÉERLANDAIS au niveau CE1D A2-. Rédige le retour pédagogique en FRANÇAIS, mais conserve les exemples corrigés en néerlandais. Accepte les erreurs élémentaires si le message reste compréhensible. La phrase simple est la référence. N'exige pas un niveau supérieur à A2-."
      : "Évalue une production en FRANÇAIS au niveau CE1D. Rédige le retour pédagogique en français et propose des corrections en français.";
    const scienceRubricInstruction = mode === "rubric" && /science/i.test(subject)
      ? `\nRÈGLES COMPLÉMENTAIRES POUR LES RÉPONSES SCIENTIFIQUES :
- Évalue séparément chaque critère du barème ; ne transforme pas une attente implicite en sous-critère supplémentaire.
- Distingue systématiquement l’observation (ce que montrent les données), l’interprétation (ce qu’elles suggèrent) et la conclusion (ce qu’elles permettent réellement d’affirmer).
- Une relation observée ne prouve pas automatiquement une causalité. Si le protocole ne contrôle pas les autres facteurs, accepte une conclusion prudente et ne récompense pas une causalité présentée comme certaine.
- Pour les tableaux, graphiques et mesures, vérifie les valeurs, les comparaisons, les unités et les calculs demandés. Accepte une présentation équivalente si les données restent exactes et lisibles.
- Accepte les termes scientifiques équivalents adaptés au niveau CE1D, mais un mot-clé isolé ne suffit pas si la relation ou le mécanisme demandé est absent.
- N’exige pas un vocabulaire spécialisé, un organe, une étape ou une explication qui ne figure ni dans la consigne ni dans le critère évalué.
- En cas d’erreur de calcul initiale, conserve les points de méthode, de lecture ou d’interprétation qui restent démontrés ; ne recompte pas la même erreur dans plusieurs critères.
- Une hypothèse alternative cohérente avec les documents doit être acceptée si la question demande de proposer une explication et si elle est justifiée par des indices.
- Pour chaque point attribué, cite une preuve précise dans la réponse. Si une preuve manque, explique ce qui aurait dû être ajouté sans inventer ce que l’élève voulait dire.`
      : "";
    const frenchRubricInstruction = mode === "rubric" && language === "fr"
      ? `\nRÈGLES COMPLÉMENTAIRES POUR LES RÉPONSES EN FRANÇAIS :
- Double pénalisation interdite : une même erreur observable ne peut entraîner une perte de points que dans le critère qui évalue directement cette dimension. Ne retire pas à nouveau des points dans un autre critère pour la même faute, sauf si la réponse démontre un défaut distinct.
- Sépare le contenu attendu, la pertinence des idées, l'organisation, la syntaxe, le vocabulaire, la ponctuation et l'orthographe selon les critères réellement présents dans le barème. N'infère pas un critère linguistique qui n'existe pas.
- Si une idée est correcte mais exprimée avec une faute de langue, conserve les points de contenu ; n'applique une perte linguistique que si un critère du barème l'évalue.
- Accepte les formulations, exemples et interprétations différents du corrigé dès lors qu'ils répondent à la consigne et sont soutenus par les informations disponibles. Le corrigé est indicatif, pas une formulation obligatoire.
- Une longueur demandée dans la consigne ne constitue pas, à elle seule, un critère de notation. N'attribue ni bonus ni pénalité pour le nombre de mots si le barème ne contient pas de critère explicite sur ce point.
- Pour chaque critère, évalue uniquement les éléments qui lui correspondent. Une faiblesse générale ne doit pas être répercutée automatiquement dans plusieurs critères.
- Si un critère est formulé de manière globale (par exemple « langue correcte »), reste proportionné : ne transforme pas cette formulation en une liste de pénalités cumulatives non annoncées.
- Pour une tâche de sélection de document, distingue le choix de la source et sa justification selon les critères du barème. Une justification est correcte si elle décrit fidèlement le type d'information réellement contenu dans le document ; n'exige pas une reprise mot à mot du corrigé.
- Pour une tâche de conformité, vérifie séparément le classement de chaque affirmation et la précision de sa rectification. Une rectification qui rétablit le fait exact avec une formulation équivalente doit être acceptée ; une simple négation sans information corrective ne suffit pas lorsque le critère demande une rectification précise.
- Pour une synthèse documentaire, accepte une mise en relation pertinente des faits même si l'élève ne cite pas les numéros de documents, sauf si la consigne ou un critère exige explicitement ces références.`
      : "";
    const system = mode === "rubric"
      ? `Tu es un assistant pédagogique prudent pour un élève de 12 à 14 ans en Fédération Wallonie-Bruxelles. ${languageInstruction}
Analyse le raisonnement et le contenu par rapport à chaque critère, pas la qualité rédactionnelle sauf si elle est explicitement évaluée.
RÈGLES DE NOTATION OBLIGATOIRES :
- Crédit partiel : attribue les points correspondant aux éléments réellement corrects et démontrés, même si la réponse n'est pas entièrement aboutie. N'accorde aucun point à une étape seulement supposée.
- Méthodes et formulations alternatives : accepte toute démarche mathématique ou scientifique valide, même si elle diffère du corrigé. Vérifie le résultat et la cohérence du raisonnement ; ne réclame pas la méthode modèle.
- Équivalence : reconnais les formes mathématiquement équivalentes (fractions simplifiées ou non, écritures décimales, expressions équivalentes, unités converties) lorsque la consigne les autorise.
- Erreur en cascade : si une erreur initiale est commise, ne pénalise pas automatiquement une seconde fois les étapes suivantes. Accorde les points de méthode ou de cohérence qui restent démontrés à partir du résultat intermédiaire de l'élève, sans valider comme juste le résultat final faux.
- Résultat et démarche : distingue explicitement la justesse du résultat, la qualité de la démarche et la justification. Un résultat juste sans démarche ne prouve pas une démarche ; une démarche pertinente avec une erreur de calcul peut mériter des points partiels.
- Unités et précision : ne pénalise une unité absente, une conversion ou un arrondi que si le critère ou la consigne l'exige. Vérifie toutefois qu'une unité incompatible ne rende pas la réponse fausse.
- Sciences : accepte les synonymes et formulations accessibles qui expriment correctement le concept. N'accorde pas de crédit à un mot-clé isolé si la relation scientifique demandée est absente ou erronée.
- Preuves : cite un élément exact de la réponse pour chaque attribution de points. Si la réponse ne démontre pas un élément du critère, indique-le clairement.
- Barème : attribue un nombre de points justifié entre zéro et le maximum du critère. N'invente ni sous-critère ni point supplémentaire. Le total est la somme des critères et ne dépasse jamais le maximum global.
Le score est indicatif et ne remplace jamais une correction enseignante. Si la réponse de l'élève est très courte, ne refuse pas la correction : évalue normalement chaque critère, attribue uniquement les points démontrés, attribue zéro aux éléments absents et explique avec bienveillance ce qui manque. Une réponse courte peut être juste sur un critère et insuffisante sur les autres. Pour les critères partageant le même exclusiveGroup, ils représentent des niveaux alternatifs : attribue les points à un seul niveau, jamais cumulativement. ${frenchRubricInstruction}${scienceRubricInstruction}`
      : `Tu es un correcteur pédagogique prudent pour un élève du premier degré secondaire en Fédération Wallonie-Bruxelles. ${languageInstruction}
Évalue uniquement le texte fourni par rapport à la consigne et aux critères. Ne fabrique pas d'erreurs. Distingue le respect de la tâche, le contenu, l'organisation et les ressources linguistiques. Un texte court ou imparfait ne doit pas être pénalisé deux fois pour la même erreur. Le score est indicatif, jamais une note officielle. Pour chaque critère, propose des points cohérents avec le barème et n'excède jamais le maximum indiqué. Les corrections doivent citer un court extrait exact et proposer une amélioration adaptée au niveau. Si un critère n'est pas applicable, explique-le et attribue zéro point pour ce critère.`;
    const rubricModeInstruction = mode === "rubric" ? "Tu analyses une réponse courte ou un raisonnement à partir d’une grille d’auto-correction. Pour chaque critère, renvoie exactement son criterion_id reçu dans le barème ; ne réordonne pas et n'invente aucun identifiant. Ne corriges PAS une production écrite comme une rédaction si ce n’est pas la tâche. Pour CHAQUE critère, indique précisément si la réponse le satisfait totalement, partiellement ou pas du tout, cite un élément observable de la réponse (ou indique qu’aucun élément ne le démontre), explique le jugement en termes accessibles et attribue des points entre 0 et le maximum du critère. Accepte les formulations équivalentes et les raisonnements valides même si les mots diffèrent du corrigé. Ne récompense pas une information absente. Ne donne pas de point sur la seule base d’une supposition. Lorsque le barème contient des sous-critères (parts), évalue chacun séparément et attribue le crédit partiel correspondant ; ne considère pas le critère entier comme faux si une partie seulement manque. Les exemples du champ accepted sont des formulations possibles et non une liste exhaustive : accepte tout synonyme, paraphrase ou formulation néerlandaise/française équivalente qui exprime précisément la même information. Ne pénalise pas l’orthographe ou la grammaire si elles ne sont pas évaluées et si le sens reste clair. Pour les heures, dates, nombres et lieux, vérifie que l’information reste exacte. Le total ne peut jamais dépasser le barème. Le score global doit correspondre à la somme des points attribués aux critères. Le corrigé fourni est une référence, mais une réponse alternative scientifiquement ou mathématiquement correcte doit être reconnue." : "";
    const drawingInstruction = drawingContext ? `\n\nSCHÉMA SCIENTIFIQUE FOURNI (coordonnées dans une zone 600 × 300, origine en haut à gauche) : ${drawingContext}\nInterprète uniquement les éléments réellement représentés. Les types pen sont des tracés libres ; line et arrow sont des segments (arrow possède une pointe) ; rect et diamond sont des formes ; battery, bulb et switch sont des symboles électriques. Les coordonnées indiquent la position, pas à elles seules une connexion électrique, un contact ou une relation logique. Pour un circuit, ne déduis une connexion que si les traits se rejoignent visiblement ; si l'intersection ou le contact est incertain, dis-le et ne retire pas de points sur une supposition. Pour les vecteurs, distingue la direction, le sens et le point d'application seulement s'ils sont lisibles ; n'invente aucune échelle. Pour un organigramme, ne suppose pas de lien entre blocs si aucun trait ne le matérialise. Si le dessin est vide, incomplet ou ambigu, précise cette limite dans le commentaire et évalue seulement les éléments démontrés par le texte et le schéma lisible.` : "";
    const user = `${frenchRubricInstruction}\n\nMode : ${mode}\nMatière : ${subject}\nMatière / chapitre : ${chapter}\nConsigne : ${prompt}\nBarème : ${JSON.stringify(rubric)}\nMaximum : ${points} points\nCorrigé attendu : ${expectedAnswer}\nExplication pédagogique : ${explanation}\nRéponse de l'élève :\n${answer}${drawingInstruction}\n\n${rubricModeInstruction}Si tu produis des critères, chaque critère doit reprendre exactement le criterion_id du barème reçu. Donne un retour bienveillant, concret et adapté à un élève de 12-14 ans.`;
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
      const byId = new Map<string, any>(rubric.map((r: any) => [r.criterion_id, r] as [string, any]));
      const received = new Map<string, any>();
      for (const c of feedback.criteria) {
        const id = String(c.criterion_id || "");
        if (byId.has(id) && !received.has(id)) received.set(id, c);
      }
      // Chaque critère du barème est conservé. Un critère omis par le modèle vaut zéro :
      // l'absence de retour ne peut donc pas créer de points implicites.
      feedback.criteria = rubric.map((source: any) => {
        const c = received.get(source.criterion_id);
        return c
          ? { ...c, name: source.criterion, suggested_points: Math.max(0, Math.min(source.points, Number(c.suggested_points) || 0)) }
          : { criterion_id: source.criterion_id, name: source.criterion, comment: "Ce critère n’a pas été évalué explicitement par l’analyse.", evidence: "", suggested_points: 0 };
      });
      const exclusiveAwarded = new Map<string, number>();
      let awardedTotal = 0;
      for (const c of feedback.criteria) {
        const source = byId.get(c.criterion_id);
        const group = typeof source?.exclusiveGroup === "string" ? source.exclusiveGroup : "";
        if (group) exclusiveAwarded.set(group, Math.max(exclusiveAwarded.get(group) || 0, c.suggested_points));
        else awardedTotal += c.suggested_points;
      }
      for (const awarded of exclusiveAwarded.values()) awardedTotal += awarded;
      feedback.suggested_score = Math.min(points, awardedTotal);
    }
    return json({ feedback });
  } catch (error) {
    const message = error instanceof Error ? error.message : "Erreur inconnue";
    console.error("correct-writing internal error", message);
    return json({ error: "Erreur interne pendant la correction IA.", details: message.slice(0, 300) }, 500);
  }
});
