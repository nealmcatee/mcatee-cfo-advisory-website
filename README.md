# McAtee CFO Advisory website

Static site for McAteeCFOAdvisory.com, served by a Cloudflare Worker with static assets and deployed automatically from this repo (Workers Builds).

## Layout
- `src/` – source: `build.py` (pages/template), `content.py` (service + situation copy), `styles.css`, `site.js`, images.
- `site/` – built output that Cloudflare serves. Don't edit by hand; rebuild.
- `worker.js` – handles `POST /api/request` (review-request form: honeypot, Turnstile check, optional Resend email). Everything else is served from `site/`.
- `wrangler.jsonc` – Worker config (assets dir `./site`, 404 page, trailing-slash handling).

## Editing
1. Edit files in `src/`.
2. `cd src && python3 build.py` (rebuilds `site/`, sitemap.xml, robots.txt).
3. Commit and push to `main`. Cloudflare redeploys in about a minute.

## Cloudflare setup (one time)
1. Workers & Pages → Create → Import a repository → connect GitHub and allow the Cloudflare app on this repo.
2. Pick this repo. Build command: none. Deploy command: `npx wrangler deploy`.
3. Settings → Variables and secrets: add secret `TURNSTILE_SECRET`. Optional: `RESEND_API_KEY`, `NOTIFY_FROM`, `NOTIFY_TO`.
4. Settings → Domains & Routes: add `mcateecfoadvisory.com` and `www.mcateecfoadvisory.com`.
5. Redirect McAteeAdvisory.com → https://mcateecfoadvisory.com (Rules → Redirect Rules on that zone).
6. Turn on Web Analytics.

## Still to fill in
- `src/site.js`: `TURNSTILE_SITE_KEY` and `BOOKING_URL` (Google Calendar booking page). Until set, the button falls back to email.
