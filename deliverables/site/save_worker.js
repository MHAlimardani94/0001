// Cloudflare Worker: stores one JSON record per participant in a KV namespace bound as DATA.
// Set a secret variable READ_KEY (Settings -> Variables and Secrets) to read the data back.
//   POST /save                    -> stores the request body
//   GET  /all?key=READ_KEY        -> returns every record as one JSON array (download this)
//   GET  /count?key=READ_KEY      -> number of stored records
const CORS = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Methods': 'POST, GET, OPTIONS',
  'Access-Control-Allow-Headers': 'content-type',
};

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (req.method === 'OPTIONS') return new Response(null, { headers: CORS });

    if (req.method === 'POST' && url.pathname === '/save') {
      const body = await req.text();
      if (body.length > 20_000_000) return new Response('too large', { status: 413, headers: CORS });
      try { JSON.parse(body); } catch { return new Response('bad json', { status: 400, headers: CORS }); }
      const id = `p_${new Date().toISOString().replace(/[:.]/g, '-')}_${crypto.randomUUID().slice(0, 8)}`;
      await env.DATA.put(id, body);
      return new Response(JSON.stringify({ ok: true, id }), { headers: { ...CORS, 'content-type': 'application/json' } });
    }

    if (req.method === 'GET' && (url.pathname === '/all' || url.pathname === '/count')) {
      if (!env.READ_KEY || url.searchParams.get('key') !== env.READ_KEY) return new Response('forbidden', { status: 403 });
      const keys = []; let cursor;
      do { const r = await env.DATA.list({ cursor }); keys.push(...r.keys.map(k => k.name)); cursor = r.list_complete ? null : r.cursor; } while (cursor);
      if (url.pathname === '/count') return new Response(String(keys.length));
      const out = [];
      for (const k of keys) out.push({ id: k, data: JSON.parse(await env.DATA.get(k)) });
      return new Response(JSON.stringify(out), {
        headers: { 'content-type': 'application/json', 'content-disposition': 'attachment; filename="kpop_eyetracking_all.json"' },
      });
    }
    return new Response('ok', { headers: CORS });
  },
};
