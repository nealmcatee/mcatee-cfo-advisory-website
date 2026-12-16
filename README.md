# McAtee CFO Advisory website

Static site for McAteeCFOAdvisory.com, served by a Cloudflare Worker with static assets and deployed automatically from this repo (Workers Builds).

## Layout
- `src/` – source: `build.py` (pages/template), `content.py` (service + situation copy), `styles.css`, `site.js`, images.
- `site/` – built output that Cloudflare serves. Don't edit by hand; rebuild.
- `worker.js` – handles `POST /api/request` (review-request form: honeypot, Turnstile check, optional Resend email). Everything else is served from `site/`.
- `wrangler.jsonc` – Worker config (assets dir `./site`, 404 page, trailing-slash handling).

## Editing
See `CLAUDE.md` for the approved positioning, facts, case study rules and maintenance schedule.
1. Create a branch (never commit straight to `main`; only `main` publishes to the live domain).
2. Edit files in `src/`, then `cd src && python3 build.py` (rebuilds `site/`, sitemap.xml, robots.txt, _redirects, _headers).
3. Push the branch. Cloudflare builds a private preview (Cloudflare Access protected, and `noindex` via `_headers`).
4. Open a pull request; merge to `main` only after Neal approves. Cloudflare redeploys in about a minute.
5. To undo a bad deploy: Cloudflare > the Worker > Deployments > Rollback, then revert the commit.

## Cloudflare setup (one time)
1. Workers & Pages → Create → Import a repository → connect GitHub and allow the Cloudflare app on this repo.
2. Pick this repo. Build command: none. Deploy command: `npx wrangler deploy`.
3. Settings → Variables and secrets: add secret `TURNSTILE_SECRET`. Optional: `RESEND_API_KEY`, `NOTIFY_FROM`, `NOTIFY_TO`.
4. Settings → Domains & Routes: add `mcateecfoadvisory.com` and `www.mcateecfoadvisory.com`.
5. Redirect McAteeAdvisory.com → https://mcateecfoadvisory.com (Rules → Redirect Rules on that zone).
6. Turn on Web Analytics.

## Status
- Turnstile site key and Google Calendar booking link are set in `src/site.js`.
- Contact form is hidden until `RESEND_API_KEY` and `NOTIFY_FROM` are set and tested; rebuild with `CONTACT_FORM=1` to show it.
