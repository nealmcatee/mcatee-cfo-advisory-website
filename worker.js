// Cloudflare Worker (static assets + form handler). Static files come from ./site via the ASSETS binding.
// Handles POST /api/request (review-request form); everything else is the static site.
//
// Settings in Cloudflare > Workers & Pages > (this project) > Settings > Variables and secrets:
//   TURNSTILE_SECRET  (required)  Turnstile secret key
//   RESEND_API_KEY    (optional)  to email each request to NOTIFY_TO; without it the
//                                 Google booking page still emails you when someone books
//   NOTIFY_TO         (optional)  defaults to neal@McAteeCFOAdvisory.com
//   NOTIFY_FROM       (optional)  a sender on a domain verified in Resend,
//                                 e.g. "Website <web@send.mcateecfoadvisory.com>"

const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json' } });
const clip = (v, n) => String(v ?? '').trim().slice(0, n);

async function handle(request, env) {
  if (request.method !== 'POST') return json({ ok: false, error: 'method' }, 405);
  let d; try { d = await request.json(); } catch { return json({ ok: false, error: 'bad request' }, 400); }

  // Honeypot: a hidden field only bots fill in. Pretend success.
  if (clip(d.website, 200)) return json({ ok: true });

  const f = {
    name: clip(d.name, 120), company: clip(d.company, 160), email: clip(d.email, 200),
    phone: clip(d.phone, 40), revenue: clip(d.revenue, 40), role: clip(d.role, 60), message: clip(d.message, 4000),
  };
  if (!f.name || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.email)) return json({ ok: false, error: 'Please add your name and a valid email.' }, 400);

  if (!env.TURNSTILE_SECRET) {
    // Temporary setup aid: list the setting NAMES (never values) this Worker can see.
    const seen = Object.keys(env).filter(k => k !== 'ASSETS').join(', ') || 'none';
    return json({ ok: false, error: `not configured; Worker sees: ${seen}` }, 500);
  }
  const v = new FormData();
  v.append('secret', env.TURNSTILE_SECRET);
  v.append('response', clip(d['cf-turnstile-response'], 4096));
  const ip = request.headers.get('CF-Connecting-IP'); if (ip) v.append('remoteip', ip);
  const tr = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', { method: 'POST', body: v });
  const tj = await tr.json();
  if (!tj.success) return json({ ok: false, error: 'Security check failed. Please try again.' }, 403);

  if (env.RESEND_API_KEY && env.NOTIFY_FROM) {
    const text = `New initial review request from the website\n\nName: ${f.name}\nCompany: ${f.company}\nRole: ${f.role}\nEmail: ${f.email}\nPhone: ${f.phone}\nAnnual revenue: ${f.revenue}\n\nWhat's on their mind:\n${f.message}\n`;
    const r = await fetch('https://api.resend.com/emails', {
      method: 'POST',
      headers: { authorization: `Bearer ${env.RESEND_API_KEY}`, 'content-type': 'application/json' },
      body: JSON.stringify({ from: env.NOTIFY_FROM, to: [env.NOTIFY_TO || 'neal@McAteeCFOAdvisory.com'], reply_to: f.email, subject: `Initial review request: ${f.name}${f.company ? ' (' + f.company + ')' : ''}`, text }),
    });
    if (!r.ok) return json({ ok: false, error: 'mail' }, 502);
  }
  return json({ ok: true });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === '/api/request') return handle(request, env);
    return env.ASSETS.fetch(request);
  },
};
