import fs from 'node:fs/promises';

const required = ['SUPABASE_URL', 'SUPABASE_ANON_KEY', 'SUPABASE_ACCESS_TOKEN'];

for (const key of required) {
  if (!process.env[key]) {
    console.error(`Variable manquante : ${key}`);
    process.exit(2);
  }
}

const base = process.env.SUPABASE_URL.replace(/\/$/, '');
const input = new URL('./corpus_cas_tests.json', import.meta.url);
const corpus = JSON.parse(await fs.readFile(input, 'utf8'));
const origin = 'https://noexicaise.github.io';

const limitArg = process.argv.find(x => x.startsWith('--limit='));
const limit = limitArg ? Math.max(1, Number(limitArg.split('=')[1]) || 1) : corpus.cases.length;
const cases = corpus.cases.slice(0, limit);
const output = [];

for (const c of cases) {
  const payload = {
    mode: 'rubric',
    prompt: c.question,
    answer: c.student_answer,
    rubric: c.rubric,
    points: c.max_points,
    chapter: 'Compréhension à l’écoute',
    subject: 'Français',
    expectedAnswer: c.reference_answer,
    explanation: c.expected_assessment,
    language: 'fr'
  };

  const started = Date.now();
  let record;

  try {
    const response = await fetch(`${base}/functions/v1/correct-writing`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'apikey': process.env.SUPABASE_ANON_KEY,
        'Authorization': `Bearer ${process.env.SUPABASE_ACCESS_TOKEN}`,
        'Origin': origin
      },
      body: JSON.stringify(payload)
    });

    const raw = await response.text();
    let body;
    try { body = JSON.parse(raw); } catch { body = { raw_text: raw }; }

    const f = body?.feedback;
    const criteria = Array.isArray(f?.criteria) ? f.criteria : [];
    const sum = criteria.reduce((s, x) => s + Number(x?.suggested_points ?? NaN), 0);
    const score = Number(f?.suggested_score);
    const structureOk = !!f && Number.isFinite(score) &&
      criteria.length === c.rubric.length &&
      criteria.every(x => Number.isFinite(Number(x?.suggested_points)));
    const scoreOk = structureOk && score >= 0 &&
      score <= c.max_points && Math.abs(score - sum) <= 0.01;

    record = {
      case_id: c.case_id,
      case_type: c.case_type,
      http_status: response.status,
      duration_ms: Date.now() - started,
      ok: response.ok,
      structure_ok: structureOk,
      score_consistent: scoreOk,
      max_points: c.max_points,
      suggested_score: Number.isFinite(score) ? score : null,
      criterion_sum: Number.isFinite(sum) ? sum : null,
      criteria,
      overall: f?.overall ?? null,
      strengths: f?.strengths ?? null,
      improvements: f?.improvements ?? null,
      error: response.ok ? null : body
    };
  } catch (e) {
    record = {
      case_id: c.case_id,
      case_type: c.case_type,
      ok: false,
      duration_ms: Date.now() - started,
      error: String(e)
    };
  }

  output.push(record);
  console.log(`${c.case_id} : ${record.ok ? 'HTTP OK' : 'ERREUR'}${record.score_consistent ? ' · score cohérent' : ''}`);
  await new Promise(r => setTimeout(r, 700));
}

const stamp = new Date().toISOString().replace(/[:.]/g, '-');
const path = new URL(`./resultats-benchmark-${stamp}.json`, import.meta.url);

await fs.writeFile(path, JSON.stringify({
  generated_at: new Date().toISOString(),
  source: corpus.title,
  total: output.length,
  requested_total: cases.length,
  origin,
  successful_http: output.filter(x => x.ok).length,
  structurally_valid: output.filter(x => x.structure_ok).length,
  score_consistent: output.filter(x => x.score_consistent).length,
  results: output
}, null, 2));

console.log(`\nRésultats enregistrés dans ${path.pathname}`);
console.log('Origine utilisée : ' + origin);
console.log('Chaque cas déclenche un appel à la fonction Edge et peut entraîner un coût API.');
