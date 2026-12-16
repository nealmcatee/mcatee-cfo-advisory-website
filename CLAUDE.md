# McAtee CFO Advisory website: standing rules for AI-assisted changes

Read this before changing anything. The site is substantially complete. Most future work is a new case
study, an approved testimonial, a capability statement update or routine maintenance, not a redesign.

## Purpose and audience
- Establish credibility, start conversations, and make it easy for CPAs, bankers, attorneys and other
  fractional CFO firms to introduce Neal McAtee to their clients.
- Readers: owners of owner-led businesses and family offices, mainly in and
  around Birmingham, Alabama; referral partners second.
- It is not a lead-generation machine. No chatbots, pop-ups, marketing automation or aggressive CTAs.

## Positioning and tone (approved; do not reopen without Neal)
- Senior CFO advice only. "I work alongside, not instead of, your bookkeeper and CPA." Neal does not sell
  bookkeeping or tax work; he helps owners build and manage that team when needed.
- Experienced, approachable, collaborative, plain English. First person ("I") in body copy.
- Three engagement models, named exactly: Financial Clarity Diagnostic, Ongoing CFO Partner,
  Transactions and Special Situations.
- Local SEO is natural, not stuffed: "Fractional CFO, Birmingham AL" in titles and near the H1 is enough.

## Approved facts (must stay consistent across site, case studies and capability statement)
| Item | Approved treatment |
|---|---|
| CFO experience | 15 years of operating CFO experience (includes the part-time 2014 to 2018 period) |
| WorthPoint | Board from 2009; CFO 2011 to 2014; de facto part-time CFO 2014 to 2018; full-time CFO 2018 to the January 2026 sale |
| WorthPoint growth | Recurring revenue grew more than fourfold; headcount grew more than fourfold |
| Credentials | 15 years operating CFO experience, 4 boards, CFA charterholder |
| Contact | neal@McAteeCFOAdvisory.com, 901-230-0912, Birmingham, AL |

## Case study rules
- Only real results from Neal's materials. Never invent figures, quotes or clients.
- Every case study needs `ctx` (corporate role vs advisory engagement). Ongoing work gets `status='Ongoing'`.
- Current classifications: growth and sale = WorthPoint (named); profit diagnostic = independent advisory
  work before the firm, "a home services business"; turnaround = corporate CFO experience, unnamed;
  partner buyout = ongoing advisory engagement, no industry, place or people; corporate wind-down =
  ongoing assignment, company and entity unnamed. Do not expand the buyout or wind-down until Neal says so.
- Clients stay anonymous unless Neal confirms in writing that the client approved being named.
- `note` fields are draft-only questions; they render only when `DRAFT=1` and must never reach production.

## Testimonials
None are published. Add one only when Neal supplies the exact approved wording and attribution. Planned
placement: a "What clients say" band on Home after the results, plus quotes on About and For advisors.

## Brand and design
- Palette `kentucky` (Kentucky blue #0033a0, dark band #0b1f4a, tan). Set by `data-palette` on every page.
- Schibsted Grotesk, self-hosted in `src/fonts` (no Google Fonts calls, for privacy).
- Keep the existing layout and components; don't add frameworks, a CMS, a database or paid services.

## Architecture (low cost by design)
- `src/` is the source; `site/` is generated. Edit `src/`, then `cd src && python3 build.py`.
  - `build.py`: page template, nav, Home/About/Approach/For advisors/Contact/Privacy, sitemap, robots, redirects.
  - `content.py`: service pages, situation pages and case studies.
  - `_headers`: security and cache headers, plus `noindex` on workers.dev preview addresses.
- `worker.js`: Cloudflare Worker. Serves `site/` and handles `POST /api/request` (contact form:
  honeypot, Turnstile, then email through Resend). Secrets live only in the Cloudflare dashboard.
- The contact form is hidden (`CONTACT_FORM=1` at build time shows it) until Resend email delivery is set up
  and tested. Schedule, email and call always stay visible.
- Never commit secrets, API keys, client documents or draft notes.

## Change and approval workflow
1. Work on a branch, never directly on `main`. Only `main` publishes to mcateecfoadvisory.com.
2. Rebuild (`python3 build.py`), check for broken links, then push the branch.
   Cloudflare builds a preview of the branch (protected by Cloudflare Access).
3. Open a pull request and send Neal the preview. Merge to `main` only after Neal approves.
4. Cloudflare deploys `main` automatically in about a minute.
5. After each deploy, check the affected pages plus the contact page: Schedule opens the booking page,
   email and phone links work, the capability statement downloads.

## Restoring a previous version
- Fastest: Cloudflare > Workers & Pages > mcatee-cfo-advisory-website > Deployments > pick the last good
  version > Rollback. Takes effect in seconds.
- Permanent: `git revert` the bad commit on a branch, PR, merge.

## Updating the capability statement
- The public URL never changes: `/mcatee-cfo-advisory-capability-statement.pdf` (constant `CAPSTMT`).
  Visitors save it as "McAtee CFO Advisory - Capability Statement.pdf" (constant `CAPNAME`).
- Replace `src/mcatee-cfo-advisory-capability-statement.pdf` with the approved PDF (same filename), rebuild,
  PR, merge. Don't create versions per audience or dated filenames.
- Check: one page, clickable email/website/phone, title and author "McAtee CFO Advisory", no comments or
  personal metadata, under about 1 MB. `_headers` caches it for only 5 minutes, so the new one shows quickly.
- The ultimate reader is the business owner, even when an advisor forwards it.

## Adding a case study
Append a dict to `CASE_STUDIES` in `content.py` (see the comments there). Include `detail` for its own page,
or leave it out for a summary on the hub. Link it from related services via `services=[...]`. The build adds
it to the hub and the sitemap.

## Maintenance schedule
| When | What |
|---|---|
| Monthly (10 min) | Glance at Cloudflare Web Analytics; click Schedule, email and call on the Contact page |
| Quarterly (15 min) | Search Console: indexing and security issues; confirm published facts are still accurate |
| Annually | Domain renewals, two-factor and recovery on GitHub/Cloudflare/Google, costs, privacy policy, capability statement |
| As needed | Approved case studies, testimonials, service changes |
| After any change | Affected pages, links, contact options, and that the deploy succeeded |
