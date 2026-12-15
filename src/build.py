#!/usr/bin/env python3
"""Builds the McAtee CFO Advisory static site into ../site from the page content below.
Run: python3 build.py, then commit and push; Cloudflare deploys the ../site folder."""
import os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import SERVICE_PAGES, SITUATIONS, CASE_STUDIES, CASE_BY
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('SITE_OUT') or os.path.join(HERE, '..', 'site')
DRAFT = os.environ.get('DRAFT') == '1'   # shows review notes for Neal; never set for the live site
DOMAIN = 'https://mcateecfoadvisory.com'
EMAIL = 'neal@McAteeCFOAdvisory.com'
PHONE = '901-230-0912'
BOOKING = 'https://calendar.app.google/Nnd1B5ncs6eAFMmw8'
CAPSTMT = 'mcatee-cfo-advisory-capability-statement.pdf'
# The contact form needs email delivery (Resend) configured in Cloudflare. Off = the three direct contact options only.
CONTACT_FORM = os.environ.get('CONTACT_FORM', '1') == '1'
CAPNAME = 'McAtee CFO Advisory - Capability Statement.pdf'   # filename people get when they save it

import json as _json
_ORG = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": "McAtee CFO Advisory",
  "description": "Fractional CFO, interim CFO and financial advisory services for owner-led businesses and family offices.",
  "url": "https://mcateecfoadvisory.com", "email": "neal@McAteeCFOAdvisory.com", "telephone": "+1-901-230-0912",
  "address": {"@type": "PostalAddress", "addressLocality": "Birmingham", "addressRegion": "AL", "addressCountry": "US"},
  "areaServed": [{"@type": "GeoCircle", "geoMidpoint": {"@type": "GeoCoordinates", "latitude": 33.5186, "longitude": -86.8104}, "geoRadius": "100000"}, {"@type": "City", "name": "Birmingham"}, {"@type": "State", "name": "Alabama"}, {"@type": "Country", "name": "United States"}],
  "founder": {"@type": "Person", "name": "Neal McAtee", "jobTitle": "Founder and Fractional CFO"},
  "knowsAbout": ["Fractional CFO", "Cash flow forecasting", "13-week cash flow", "Three-statement financial forecasting", "Partner buyouts", "Ownership transitions", "Sale preparation", "Bank refinancing", "Business wind-downs"]}
_PERSON = {"@context": "https://schema.org", "@type": "Person", "name": "Neal McAtee", "honorificSuffix": "CFA",
  "jobTitle": "Founder and Fractional CFO", "worksFor": {"@type": "ProfessionalService", "name": "McAtee CFO Advisory"},
  "address": {"@type": "PostalAddress", "addressLocality": "Birmingham", "addressRegion": "AL", "addressCountry": "US"},
  "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Vanderbilt University, Owen Graduate School of Management"}, {"@type": "CollegeOrUniversity", "name": "Rhodes College"}],
  "hasCredential": "CFA charterholder", "image": "https://mcateecfoadvisory.com/neal-mcatee.jpg", "sameAs": ["https://www.linkedin.com/in/nealmcatee"]}
_ld = lambda o: '<script type="application/ld+json">' + _json.dumps(o).replace('</', '<\\/') + '</script>\n'
JSONLD = {'index.html': _ld(_ORG), 'about.html': _ld(_PERSON)}

NAV = [('services.html', 'Services'), ('situations.html', 'Situations'), ('case-studies.html', 'Case studies'), ('approach.html', 'How we work'), ('about.html', 'About'), ('partners.html', 'For advisors')]

def page(fname, title, desc, body):
    sec = 'services.html' if fname in SVC_FILES else 'situations.html' if fname in SIT_FILES else 'case-studies.html' if fname in CASE_FILES else fname
    nav = ''.join(f'<a href="{h}"{" aria-current=page" if h == sec else ""}>{t}</a>' for h, t in NAV)
    cur = ' aria-current=page' if fname == 'contact.html' else ''
    canon = DOMAIN + '/' + ('' if fname == 'index.html' else fname.replace('.html', ''))
    return f'''<!DOCTYPE html>
<html lang="en" data-palette="kentucky">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="A multi-page website for a fractional CFO advisory firm, with a home page, services, approach, about, a referral-partner page and a request-a-review form. Kentucky blue and warm tan, and a chart of revenue rising while profit falls. Also called a company website, firm site or professional services landing page.">
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{DOMAIN}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/schibsted-grotesk-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/schibsted-grotesk-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="styles.css">
{JSONLD.get(fname, "")}</head>
<body>
{DRAFT_BANNER if DRAFT else ""}<header><div class="in">
  <a class="logo" href="index.html"><i aria-hidden="true"></i>McAtee CFO Advisory</a>
  <nav aria-label="Main">{nav}<a class="cta" href="contact.html"{cur}>Let&rsquo;s talk</a></nav>
</div></header>
<main>
{body}
</main>
<footer class="band"><div class="in">
  <div><p class="q">Every business owner deserves the truth about their numbers.</p><p>Fractional CFO, interim CFO and advisory services for owner-led businesses and family offices. Based in Birmingham, Alabama, serving clients locally and nationwide.</p></div>
  <div><h3>Pages</h3><a href="index.html">Home</a>{''.join(f'<a href="{h}">{t}</a>' for h, t in NAV)}<a href="contact.html">Let&rsquo;s talk</a></div>
  <div><h3>Contact</h3><p>Neal McAtee, CFA</p><a href="mailto:{EMAIL}">{EMAIL}</a><a href="tel:+19012300912">{PHONE}</a><a href="https://www.linkedin.com/in/nealmcatee">LinkedIn</a></div>
</div>
<div class="legal"><span>&copy; 2026 McAtee CFO Advisory &middot; <a href="privacy.html" style="display:inline;color:inherit;text-decoration:underline">Privacy</a></span><span>Works alongside your accounting team, CPA and other advisors. Does not provide audit, tax preparation or legal services.</span></div>
</footer>
<script src="site.js"></script>
</body>
</html>
'''

lis = lambda l: ''.join(f'<li>{i}</li>' for i in l)
DRAFT_BANNER = '<div class="draft-banner">Draft for review. Notes in dashed boxes are questions for Neal and will not appear on the live site.</div>\n'
note = lambda t: f'<p class="draft-note">{t}</p>' if (DRAFT and t) else ''

CTA = '''<section class="band dark"><div class="in cta-band">
  <h2>Whether you&rsquo;re planning for growth or working through a challenge, let&rsquo;s talk.</h2>
  <div class="btns"><a class="btn" href="contact.html">Let&rsquo;s talk</a></div>
</div></section>'''

# ------------------------------------------------------------------ what makes us different
DIFF = [
 ('Direct access to a senior CFO', 'You work with me personally.'),
 ('Independent advice', 'Recommendations based on the needs of your business.'),
 ('Collaborative approach', 'I work alongside your existing accounting team and professional advisors.'),
 ('Flexible engagements', 'You pay for the level of CFO support your business needs.'),
 ('Operating and transaction experience', 'Advice informed by practical, real-world experience.'),
]
DIFF_ROWS = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in DIFF)

# ------------------------------------------------------------------ case studies
SVC_NAME = {d['slug']: d['name'] for d in SERVICE_PAGES}
def case_card(c, big=False):
    metric = f'<p class="metric"><b>{c["metric"][0]}</b>{c["metric"][1]}</p>' if c.get('metric') else ''
    status = f'<span class="status-tag">{c["status"]}</span>' if c.get('status') else ''
    ctx = f'<p class="ctx">{c["ctx"]}</p>' if c.get('ctx') else ''
    link = f'<a class="more" href="{c["slug"]}.html">Read the case study</a>' if c.get('detail') else ''
    return f'''<div class="case" id="{c['slug']}"><p class="cat">{c['cat']}{status}</p>{metric}<h3>{c['title']}</h3><p class="sum">{c['summary']}</p>{ctx}{note(c.get('note'))}{link}</div>'''
cases_html = ''.join(case_card(c) for c in CASE_STUDIES)

def case_page(c):
    d = c['detail']
    paras = lambda l: ''.join(f'<p>{x}</p>' for x in l)
    svcs = ''.join(f'<a href="{s}.html">{SVC_NAME[s]}</a>' for s in c['services'])
    metric = f'<p class="metric big"><b>{c["metric"][0]}</b>{c["metric"][1]}</p>' if c.get('metric') else ''
    ctx = f'<p class="ctx">{c["ctx"]}</p>' if c.get('ctx') else ''
    return f'''<section class="band stone"><div class="in">
  <p class="crumb"><a href="case-studies.html">Back to Case studies</a></p>
  <p class="cat">Case study: {c['cat']}</p>
  <h1>{c['title']}</h1>
  {metric}{ctx}{note(c.get('note'))}
</div></section>
<section class="band"><div class="in story">
  <div><h2>The situation</h2>{paras(d['situation'])}</div>
  <div><h2>The challenge</h2>{paras(d['challenge'])}</div>
  <div><h2>My role</h2><ul class="big">{lis(d['role'])}</ul></div>
  <div><h2>The results</h2><ul class="big">{lis(d['results'])}</ul></div>
</div></section>
<section class="band ground"><div class="in twocol">
  <div><h2>How this applies to your business</h2><p class="mute" style="margin-top:14px;font-size:19px">{d['applies']}</p></div>
  <div><h2>Related services</h2><div class="chips" style="margin-top:14px">{svcs}</div>
  <div class="btns"><a class="btn" href="contact.html">Let&rsquo;s talk</a></div></div>
</div></section>
{CTA}'''

case_studies = f'''<section class="band stone"><div class="in">
  <h1>Case studies</h1>
  <p class="lede">Real-world examples of how experienced financial leadership can help business owners grow, understand their financial performance, navigate challenges and manage transitions.</p>
  <p class="fine" style="font-size:16px;max-width:44em">Some of these come from my years as a corporate CFO and board member; others are advisory engagements. Each one says which. Client names stay confidential unless the client has agreed, and ongoing work is labeled as ongoing.</p>
</div></section>
<section class="band ground"><div class="in"><div class="cases">{cases_html}</div></div></section>
{CTA}'''

# ------------------------------------------------------------------ home
CREDS = [('15 years', 'operating CFO experience'), ('4 boards', 'governance and audit committee experience'), ('CFA', 'charterholder')]
creds_html = ''.join(f'<div><b>{a}</b>{b}</div>' for a, b in CREDS)

STEPS = [('Listen', 'I start with you, your business and your goals, and talk with your accounting team and CPA.'),
         ('Understand', 'We look at the numbers together and find what is really driving profit and cash.'),
         ('Advise', 'You get practical recommendations and an honest answer, even when it isn&rsquo;t the easy one.'),
         ('Carry it out', 'I can stay involved to help put the plan to work, at whatever level makes sense.')]
steps_html = ''.join(f'<div><span class="n">0{i}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(STEPS, 1))

SERVICES = [
 ('Financial Clarity Diagnostic', 'A fixed-fee review over two to three weeks.', 'financial-clarity-diagnostic',
  'An easy place to start. We normalize your financials, find what is really driving profit and cash, and walk through a short, practical plan.'),
 ('Ongoing CFO Partner', 'CFO involvement at the level your business needs.', 'ongoing-cfo-partner',
  'An ongoing relationship structured around your business, from periodic financial reviews to active monthly CFO involvement.'),
 ('Transactions and Special Situations', 'For the decisions that only come once.', 'transactions-and-special-situations',
  'Partner buyouts, acquisitions, sale preparation and diligence, bank refinancing, lender negotiations, turnarounds and orderly wind-downs.'),
]
svc_cards = ''.join(f'<div class="card"><p class="k">{k}</p><h3>{t}</h3><p>{d}</p><a class="more" href="{a}.html">More about this</a></div>' for t, k, a, d in SERVICES)

home = f'''<section class="band stone"><div class="in hero">
  <div>
    <p class="eyebrow">McAtee CFO Advisory</p>
    <h1>Helping business owners make better financial decisions.</h1>
    <p class="sub">Your accounting team tells you where you&rsquo;ve been. <b>I help you decide where to go next.</b></p>
    <p class="who">Experienced <b style="color:var(--ink)">fractional CFO</b> services for owner-led businesses and family offices. Based in Birmingham, Alabama, serving clients locally and nationwide.</p>
    <div class="btns"><a class="btn" href="contact.html">Let&rsquo;s talk</a><a class="btn ghost" href="services.html">See how I help</a></div>
  </div>
  <div class="fig" role="img" aria-label="Illustration: revenue climbing while profit falls, with the widening gap marked as the question owners bring"><svg id="chart"></svg></div>
</div></section>

<section class="band"><div class="in">
  <div class="sec-head"><h2>Owners usually call when&hellip;</h2></div>
  <ul class="calls">
    <li><a href="growth-planning.html">You&rsquo;re growing and want to plan the next hire, truck or location</a></li>
    <li><a href="profit-not-growing.html">Revenue is growing but profit isn&rsquo;t</a></li>
    <li><a href="cash-is-tight.html">Cash is tight and you can&rsquo;t see why</a></li>
    <li><a href="bank-and-lenders.html">The bank wants better reporting, or you want a better deal</a></li>
    <li><a href="partner-buyouts.html">A partner buyout, acquisition or sale is on the horizon</a></li>
    <li><a href="ongoing-cfo-partner.html">You want a sounding board who will challenge your thinking</a></li>
  </ul>
  <p class="fine" style="margin-top:8px"><a class="more" href="situations.html">See all the situations I help with</a></p>
</div></section>

<section class="band ground"><div class="in">
  <div class="sec-head"><h2>Three ways to work together</h2><p>From a one-time diagnostic to an ongoing relationship, at the level of involvement that fits your business.</p></div>
  <div class="cards">{svc_cards}</div>
</div></section>

<section class="band"><div class="in not">
  <div><h2>I work alongside your accounting team and CPA.</h2><p class="mute" style="margin-top:18px">Many businesses have a capable accounting team and a CPA whose advice they value. What&rsquo;s often missing is someone at the table on a regular basis, focused on the decisions ahead. <b style="color:var(--ink)">That&rsquo;s the seat I fill.</b></p></div>
  <div class="split">
    <div><h3>Your accounting team and CPA</h3><ul><li>Keep the books and close the month</li><li>Prepare financial statements</li><li>Handle tax and compliance</li><li>Often provide valuable advice, too</li></ul></div>
    <div><h3>A CFO adds</h3><ul><li>Cash and profit forecasts</li><li>Profit diagnostics</li><li>KPIs</li><li>Lender relationships</li><li>Judgment on the big decisions</li></ul></div>
  </div>
</div>
<div class="in cmp">
  <h3>What makes McAtee CFO Advisory different</h3>
  <div class="scroll"><table>
    <thead><tr><th>What makes us different</th><th>What it means for you</th></tr></thead>
    <tbody>{DIFF_ROWS}</tbody>
  </table></div>
  <p class="mute" style="margin-top:20px;max-width:46em">Some businesses need a comprehensive outsourced finance function. Others have strong accounting resources in place and need experienced CFO-level guidance. My focus is understanding what your business needs and providing the right level of support, working alongside other professionals where appropriate.</p>
  <p class="fine">CPA, banker, fractional CFO firm or other advisor? <a href="partners.html">See how I work with referral partners.</a></p>
</div></section>

<section class="band stone"><div class="in">
  <div class="sec-head"><p class="eyebrow">Experience in action</p><h2>Helping businesses at every stage</h2><p>Real-world examples of how experienced financial leadership can help business owners grow, understand their financial performance, navigate challenges and manage transitions.</p></div>
  <div class="cases">{cases_html}</div>
  <p class="fine"><a class="more" href="case-studies.html">See all case studies</a></p>
</div></section>

<section class="band"><div class="in">
  <div class="sec-head"><div class="who-row"><img class="face" src="neal-mcatee-sq.jpg" alt="Neal McAtee, CFA" width="120" height="120"><h2>An experienced CFO who listens first</h2></div><p>Fifteen years of operating CFO experience, service on four boards, and an extensive background in investment management, company analysis and corporate transactions. That mix lets me see your business the way an owner, a lender and a buyer each will, and keep the advice practical.</p></div>
  <div class="creds">{creds_html}</div>
  <div class="btns"><a class="btn ghost" href="about.html">About Neal</a></div>
</div></section>

<section class="band ground"><div class="in">
  <div class="sec-head"><h2>Every engagement starts by listening</h2><p>Then the numbers. The goal is better decisions, not more reports.</p></div>
  <div class="steps">{steps_html}</div>
</div></section>
{CTA}'''

# ------------------------------------------------------------------ services
AREAS = [
 ('Grow', ['Strategic CFO leadership', 'Cash flow planning', 'Capital and banking', 'Forecasting', 'Board reporting']),
 ('Understand', ['Financial diagnostics', 'Profitability analysis', 'KPI development', 'Process improvement', 'AI in finance']),
 ('Navigate', ['Liquidity management', 'Turnarounds', 'Wind-downs and dissolutions', 'Interim CFO']),
 ('Build', ['Choosing bookkeepers and CPA firms', 'PEO and payroll providers', 'Finding the right attorneys', 'Insurance and banking relationships', 'Finance and HR policies']),
 ('Sell', ['Sale preparation', 'Diligence files and data rooms', 'Banker and buyer coordination', 'Deal negotiation', 'Support through closing']),
]
areas_html = ''.join(f'<div><h3>{t}</h3><ul>' + ''.join(f'<li>{i}</li>' for i in l) + '</ul></div>' for t, l in AREAS)

def levels_table(levels):
    rows = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in levels)
    return f'''<div class="cmp levels"><div class="scroll"><table><thead><tr><th>Engagement level</th><th>Illustrative services</th></tr></thead><tbody>{rows}</tbody></table></div>
  <p class="fine">These are illustrative levels of involvement, not separate standardized packages or fixed commitments.</p></div>'''

def svc(d):
    lv = levels_table(d['levels']) if d.get('levels') else ''
    gn = f'<p class="fine" style="margin:0 0 8px">{d["get_note"]}</p>' if d.get('get_note') else ''
    return f'''<div class="svc" id="{d['slug']}">
  <div><h2>{d['name']}</h2><p class="tag">{d['tag']}</p><p style="margin-top:16px"><a class="more" href="{d['slug']}.html">Full details</a></p></div>
  <div><p style="font-size:19px;color:var(--ink);margin-bottom:24px">{d['lede']}</p>{lv}
  <div class="cols"><div><h4>{d['get_h']}</h4>{gn}<ul class="mute">{lis(d['get'])}</ul></div>
  <div><h4>A good fit when</h4><ul class="mute">{lis(d['fit'])}</ul><h4 style="margin-top:18px">How it&rsquo;s priced</h4><p>{d['price']}</p></div></div></div>
</div>'''

lis = lambda l: ''.join(f'<li>{i}</li>' for i in l)
services = f'''<section class="band stone"><div class="in">
  <h1>Services</h1>
  <p class="lede">Three ways to work together, each scaled to what your business needs. Every engagement starts with listening, and every one works alongside your accounting team and CPA.</p>
</div></section>
<section class="band"><div class="in">
{''.join(svc(d) for d in SERVICE_PAGES)}
</div></section>
<section class="band dark" id="family-offices"><div class="in not">
  <div><h2>For family offices</h2></div>
  <div><p style="font-size:19px">I also work with family offices and their operating companies, bringing an investor&rsquo;s discipline to oversight, deal review and governance: independent review of operating results, board and audit-committee experience, and a second set of eyes on acquisitions and capital decisions.</p></div>
</div></section>
<section class="band ground"><div class="in">
  <div class="sec-head"><h2>Where I can help</h2><p>The full range of CFO work, from the monthly numbers to the sale of the company.</p></div>
  <div class="areas">{areas_html}</div>
</div></section>
{CTA}'''

# ------------------------------------------------------------------ about
TL = [
 ('2026 &ndash; now', 'McAtee CFO Advisory, Founder &amp; Fractional CFO', 'Fractional CFO, interim CFO and advisory services for owner-led businesses and family offices.'),
 ('2011 &ndash; 2026', 'WorthPoint Corporation, CFO and Board Member', 'CFO and audit committee member of a subscription information company through its January 2026 sale. 4x recurring revenue growth, a close cut from 30+ days to under 5, three refinancings, acquisitions and dispositions, and finance, HR and payroll built as headcount grew more than fourfold. Director since 2009.'),
 ('2009 &ndash; 2018', 'Reliant Investment Management, Portfolio Manager', 'Co-managed a $150M core equity portfolio and served on the strategy team for a $600M fixed income portfolio.'),
 ('2004 &ndash; 2016', 'Red Rock Partners, Co-Founder &amp; Managing Member', 'Founded and ran a long/short equity hedge fund, overseeing investments, fund administration, compliance and annual audits.'),
 ('1996 &ndash; 2004', 'Morgan Keegan &amp; Co., Managing Director, Equity Research', 'Oil services and distributed power analyst and co-research director. Five-time Wall Street Journal All-Star and Forbes Top Analyst.'),
]
tl_html = ''.join(f'<div><span class="yr">{y}</span><h3>{t}</h3><p>{d}</p></div>' for y, t, d in TL)
BOARDS = [('WorthPoint Corporation', 'Director and audit committee'), ('Boomerang Tube', 'Outside director and audit committee'), ('Alden Resources', 'Outside director'), ('St. Mary&rsquo;s Episcopal School', 'Trustee and audit committee chair')]
boards_html = ''.join(f'<div><b>{a}</b>{b}</div>' for a, b in BOARDS)
ABOUT_CREDS = [('15 years', 'as an operating CFO'), ('4 boards', 'two audit committees, one audit chair'), ('CFA', 'charterholder'), ('$750M+', 'assets co-managed'), ('5&times; WSJ', 'All-Star analyst'), ('Vanderbilt', 'MBA, finance &amp; accounting')]
about_creds_html = ''.join(f'<div><b>{a}</b>{b}</div>' for a, b in ABOUT_CREDS)

about = f'''<section class="band stone"><div class="in bio">
  <div class="photo"><img src="neal-mcatee.jpg" alt="Neal McAtee, CFA" width="800" height="1000"></div>
  <div>
    <h1>Neal McAtee, CFA</h1>
    <p class="lede" style="color:var(--accent);font-weight:700">Founder, McAtee CFO Advisory</p>
    <p style="margin-top:20px">I started McAtee CFO Advisory after 15 years as an operating CFO and board member. Many owner-led businesses have a capable accounting team and a CPA they trust, but no one at the table focused on the decisions ahead. That&rsquo;s the seat I fill, alongside the professionals you already rely on.</p>
    <p>As CFO of WorthPoint I built the finance function, raised capital, refinanced debt and helped lead the company through its 2026 sale. Before that I spent years on the investing side, as a portfolio manager, hedge fund founder and Wall Street research analyst. I&rsquo;ve served on four boards, including two audit committees and one audit chair.</p>
    <p>I&rsquo;m a CFA charterholder with an MBA from Vanderbilt&rsquo;s Owen School (concentrations in both finance and accounting) and a degree in mathematics and economics from Rhodes College. I live in Birmingham, Alabama, and work with clients locally and nationwide.</p>
    <div class="btns"><a class="btn" href="contact.html">Let&rsquo;s talk</a><a class="btn ghost" href="{CAPSTMT}" download="{CAPNAME}">Download the capability statement (PDF)</a></div>
  </div>
</div></section>
<section class="band"><div class="in">
  <blockquote>&ldquo;Every business owner deserves the truth.&rdquo;</blockquote>
  <p class="mute">My job is to listen first, understand the business, and give honest, practical financial advice, even when the answer isn&rsquo;t the easy one. As an analyst I learned that the story behind the numbers matters as much as the numbers. As a CFO I learned that owners need practical answers, not more reports.</p>
</div></section>
<section class="band ground"><div class="in">
  <div class="sec-head"><h2>Credentials and background</h2><p>Operating experience first, backed by years on the investing and capital markets side.</p></div>
  <div class="creds">{about_creds_html}</div>
  <div class="twocol" style="margin-top:36px">
    <div><h3 style="font-size:22px">Why an investor&rsquo;s background helps an owner</h3><p class="mute" style="margin-top:10px">Years of evaluating companies as an analyst and portfolio manager shape how I look at yours. I know the questions a lender, buyer or investor will ask, what tends to drive value, and how to weigh financing alternatives, acquisitions and other strategic decisions on their merits. It also makes me a useful second opinion for family offices and owners weighing a large capital decision.</p></div>
    <div><h3 style="font-size:22px">Capital markets and transactions</h3><ul class="mute" style="margin-top:10px"><li>Raised debt and equity capital, much of it without an investment bank</li><li>Refinanced company debt three times</li><li>Negotiated acquisitions, dispositions and a company sale</li><li>Worked with lenders from both sides of the table, including through forbearance</li><li>Investment management across equities, fixed income and alternative assets</li></ul></div>
  </div>
</div></section>
<section class="band"><div class="in">
  <div class="sec-head"><h2>Career</h2><p>Three decades across operating companies, investment management and research.</p></div>
  <div class="tl">{tl_html}</div>
</div></section>
<section class="band ground"><div class="in">
  <div class="sec-head"><h2>Board service</h2><p>Board and audit-committee work means I know what directors, lenders and buyers look for.</p></div>
  <div class="creds">{boards_html}</div>
</div></section>
{CTA}'''

# ------------------------------------------------------------------ how we work + FAQ
FAQ = [
 ('Will I need to replace my CPA or accounting team?', 'No. I work alongside your existing accounting team, CPA and other professional advisors. My focus is helping you understand financial performance, evaluate alternatives, plan for the future and make better business decisions. If your business needs improvements to its accounting systems, reporting or financial processes, I can help identify those needs and oversee implementation in collaboration with the appropriate professionals.'),
 ('How much does a fractional CFO cost?', 'Engagements are tailored to the needs and size of your business. Some clients need only a few hours of financial review each quarter, while others benefit from more active monthly involvement. Diagnostic and project fees are agreed upon in advance, and ongoing engagements are structured around a mutually agreed scope and fee. Our initial conversation is complimentary.'),
 ('What size companies do you work with?', 'I work mainly with owner-led businesses with roughly $2 million to $50 million in revenue, across industries, including founders, family businesses, franchise owners and owners who bought their companies. That range is a guide, not a rule: the nature of the business, its financial complexity and what you need matter as much as its size. I also work with family offices and the companies they own.'),
 ('What if I need a whole finance team?', 'Some businesses are best served by a comprehensive outsourced finance firm, and I&rsquo;m glad to help you think that through. Others prefer to assemble their own team. In that case I can help you choose a bookkeeper or CPA firm, a PEO or payroll provider, attorneys, insurance and banking relationships, then help keep everyone coordinated, the way an in-house CFO would.'),
 ('How is this different from hiring a full-time CFO?', 'You get experienced CFO judgment, scaled to what your business needs today. Many growing companies don&rsquo;t need a full-time CFO yet, but they do benefit from CFO-level thinking.'),
 ('What happens in the introductory conversation?', 'It&rsquo;s a complimentary 30-minute conversation. You don&rsquo;t need to know exactly what you need. You tell me about your business and what&rsquo;s on your mind, I ask questions, and we decide together whether working together makes sense, and in what form. If I&rsquo;m not the right fit, I&rsquo;ll say so, and I&rsquo;m happy to suggest someone who is.'),
 ('Do you work in person or remotely?', 'Both. I&rsquo;m based in Birmingham and meet in person with owners within about an hour&rsquo;s drive, including Hoover, Tuscaloosa, Cullman, Gadsden, Anniston and Talladega. I work by video with clients anywhere in the country.'),
 ('How do you handle confidentiality?', 'Everything you share stays confidential, and I&rsquo;m glad to sign a non-disclosure agreement before we look at your numbers. Client names are never used without permission.'),
]
faq_html = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)

approach = f'''<section class="band stone"><div class="in">
  <h1>How we work</h1>
  <p class="lede">Every engagement starts by listening: to you, your team, your accounting team and your CPA. Then the numbers.</p>
</div></section>
<section class="band"><div class="in">
  <div class="steps">{steps_html}</div>
</div></section>
<section class="band ground"><div class="in not">
  <div><h2>Your accounting team tells you where you&rsquo;ve been. I help you decide where to go next.</h2></div>
  <div class="split">
    <div><h3>Your accounting team and CPA</h3><ul><li>Record transactions and close the month</li><li>Prepare financial statements</li><li>File tax returns and keep you compliant</li><li>Often advise on the road ahead, too</li></ul></div>
    <div><h3>McAtee CFO Advisory</h3><ul><li>Explain what the numbers mean for your decisions</li><li>Forecast cash and plan ahead</li><li>Work with lenders, guide transactions and help you make the big decisions</li></ul></div>
  </div>
</div></section>
<section class="band"><div class="in">
  <div class="sec-head"><h2>Common questions</h2><p>If yours isn&rsquo;t here, just ask when we talk.</p></div>
  <div>{faq_html}</div>
</div></section>
{CTA}'''

# ------------------------------------------------------------------ contact
REV = ['Under $2 million', '$2 million to $10 million', '$10 million to $25 million', '$25 million to $50 million', 'Over $50 million', 'Family office', 'Prefer not to say']
ROLES = ['Owner or CEO', 'Family office', 'CPA or accounting firm', 'Fractional CFO or outsourced accounting firm', 'Banker, attorney or other advisor', 'Other']
FORM_SECTION = f'''<section class="band"><div class="in contact">
  <div>
    <h2>Or send a short note</h2>
    <p class="mute" style="margin-top:10px">Only your name and email are required. Share as much or as little as you like.</p>
    <p class="notice">Please do not include confidential financial information, account numbers, financial statements or other sensitive business information in this form. We can arrange a secure method for exchanging information if appropriate. Your note is sent to Neal by email and is not used for marketing. See the <a href="privacy.html">privacy policy</a>.</p>
    <form id="review" novalidate style="margin-top:24px">
      <label>Your name<input id="name" name="name" autocomplete="name" required></label>
      <label>Email<input id="email" name="email" type="email" autocomplete="email" required></label>
      <label><span class="lt">Company <i>(optional)</i></span><input id="company" name="company" autocomplete="organization"></label>
      <label><span class="lt">Phone <i>(optional)</i></span><input id="phone" name="phone" type="tel" autocomplete="tel"></label>
      <label><span class="lt">Your role <i>(optional)</i></span><select id="role" name="role"><option value="">Choose one</option>{''.join(f'<option>{r}</option>' for r in ROLES)}</select></label>
      <label><span class="lt">Annual revenue <i>(optional)</i></span><select id="revenue" name="revenue"><option value="">Choose one</option>{''.join(f'<option>{r}</option>' for r in REV)}</select></label>
      <label class="full"><span class="lt">How might I help? <i>(optional)</i></span><textarea id="message" name="message" placeholder="A sentence or two is plenty. It&rsquo;s fine to say you&rsquo;re not sure yet."></textarea></label>
      <div class="hp" aria-hidden="true"><label>Website<input id="website" name="website" tabindex="-1" autocomplete="off"></label></div>
      <div id="ts" class="full"></div>
      <div class="full"><button class="btn" type="submit">Schedule a conversation</button></div>
      <p id="status" class="status" role="status"></p>
    </form>
    <div id="done" class="done" style="margin-top:24px" tabindex="-1">
      <h2>Thank you. Your note is on its way.</h2>
      <p class="mute">If you&rsquo;d like, pick a time for a complimentary 30-minute conversation below. Otherwise, I&rsquo;ll be in touch.</p>
      <div class="btns"><a class="btn" id="book" href="{BOOKING}" target="_blank" rel="noopener">Schedule a conversation</a></div>
      <p class="fine">Prefer email? Write to {EMAIL}.</p>
    </div>
  </div>
  <aside class="side">
    <div><h3>What to expect</h3><p>A conversation, not a sales pitch. We&rsquo;ll talk about your business and decide together whether working together makes sense.</p></div>
    <div><h3>Referring a client?</h3><p>CPAs, bankers, attorneys, fractional CFO firms and other advisors are welcome to call, email or use this form. <a href="partners.html">How I work with advisors</a></p></div>
    <div><h3>Capability statement</h3><p>A one-page overview you can keep or forward.</p><a href="{CAPSTMT}" download="{CAPNAME}">Download the PDF</a></div>
  </aside>
</div></section>''' if CONTACT_FORM else ''
contact = f'''<section class="band stone"><div class="in">
  <h1>Let&rsquo;s talk</h1>
  <p class="lede"><b>Not sure exactly what you need? That&rsquo;s a good reason to talk.</b> Our initial conversation is an opportunity to discuss your business, understand your objectives and determine whether working together makes sense.</p>
  <div class="ways">
    <div><h3>Schedule a conversation</h3><p>Pick a time for a complimentary 30-minute introductory conversation.</p><a class="btn" href="{BOOKING}" target="_blank" rel="noopener">Schedule a conversation</a></div>
    <div><h3>Send an email</h3><p>Write whenever it suits you. I&rsquo;ll reply personally.</p><a class="btn ghost" href="mailto:{EMAIL}">{EMAIL}</a></div>
    <div><h3>Call Neal</h3><p>If I can&rsquo;t pick up, leave a message and I&rsquo;ll call you back.</p><a class="btn ghost" href="tel:+19012300912">{PHONE}</a></div>
  </div>
</div></section>
{FORM_SECTION}'''


# ------------------------------------------------------------------ privacy
_form_priv = """<h2>If you use the contact form</h2>
  <p>The form asks for your name and email address. Company, phone, role, annual revenue and a short message are optional. When you send it, the information passes through this website&rsquo;s hosting service (Cloudflare) and is delivered to Neal by email through an email delivery service (Resend). The website does not keep its own database of submissions. Messages are kept in Neal&rsquo;s business email like any other correspondence.</p>
  <p>To screen out spam, the form uses Cloudflare Turnstile, which checks that a person, not an automated program, is sending the form. Cloudflare describes how Turnstile handles information in its own privacy policy.</p>""" if CONTACT_FORM else ''
privacy = f'''<section class="band stone"><div class="in">
  <h1>Privacy policy</h1>
  <p class="lede">How this website handles information about you. Last updated December 15, 2026.</p>
</div></section>
<section class="band"><div class="in prose">
  <p>McAtee CFO Advisory (&ldquo;I&rdquo;, &ldquo;me&rdquo;) operates mcateecfoadvisory.com. This site is designed to collect as little information as possible. It does not sell, rent or share personal information for marketing, and it does not use advertising or tracking cookies.</p>
  {_form_priv}
  <h2>If you schedule a conversation</h2>
  <p>The &ldquo;Schedule a conversation&rdquo; buttons open Neal&rsquo;s Google Calendar booking page. The information you enter there, such as your name and email address, is collected by Google and handled under Google&rsquo;s privacy policy. Neal receives it as a calendar booking.</p>
  <h2>If you email or call</h2>
  <p>Email and phone calls are handled like any other business correspondence and kept only as long as useful for that purpose.</p>
  <h2>Website analytics and cookies</h2>
  <p>The site may use Cloudflare Web Analytics to count visits and see which pages are read. It does not use cookies or identify individual visitors. Like any website, the hosting service also processes basic technical information, such as IP addresses, to deliver pages and protect the site from abuse.</p>
  <h2>Confidential information</h2>
  <p>Please do not send confidential financial information, account numbers or financial statements through the contact form or ordinary email. If we decide to work together, we can arrange a secure method for exchanging information.</p>
  <h2>Your choices and questions</h2>
  <p>You can ask what information I have from your contact with me, or ask me to delete it, by writing to <a href="mailto:{EMAIL}">{EMAIL}</a>. If this policy changes, the updated version will be posted on this page.</p>
</div></section>'''

# ------------------------------------------------------------------ for advisors
PARTNER_GROUPS = [
 ('CPAs and accounting firms', ['I don&rsquo;t prepare books or tax returns, so I&rsquo;m not competing for that work.', 'Clients who need accounting or tax work go to you or their existing advisors.', 'With the client&rsquo;s permission, I keep you in the loop, and I often make year-end easier by asking the right questions early.']),
 ('Fractional CFO firms and outsourced accounting providers', ['When a client or prospect needs a narrower scope of CFO work than your full engagement, I can help.', 'I respect your relationship and your scope of services.', 'Where it serves the client, we can work side by side.']),
 ('Commercial bankers', ['Owners who send clean monthly reporting, explain variances and defend a forecast are easier to lend to.', 'I understand the financial information lenders need, and I&rsquo;ve worked with lenders from both sides of the table, including through forbearance.', 'In the turnaround I worked on, the sale returned the senior lender&rsquo;s full principal. My job is honest numbers and a workable plan.']),
 ('Business attorneys', ['Partner buyouts, ownership transitions and transactions need sound numbers behind the documents.', 'I work alongside you on the financial side: valuation, financing, forecasts and closing.']),
 ('Wealth managers and financial advisors', ['Owners approaching a sale, buyout or succession need their numbers ready long before a buyer asks.', 'I bring an investor&rsquo;s eye from years as an analyst and portfolio manager.', 'For family offices: independent review of operating companies, deal review and board-level governance.']),
 ('Business brokers, investment bankers and transaction advisors', ['Clean, credible financials make a process smoother and diligence faster.', 'I can help a seller prepare, build the diligence files and stay on top of the numbers through closing.']),
]
partner_cards = ''.join(f'<div><h3>{t}</h3><ul>' + ''.join(f'<li>{i}</li>' for i in l) + '</ul></div>' for t, l in PARTNER_GROUPS)
COLLAB = [
 ('CPA or accounting firm', 'A client needs forecasting, financial planning or ongoing CFO-level guidance beyond the firm&rsquo;s existing engagement.'),
 ('Fractional CFO firm', 'A prospective client needs a narrower scope of CFO services rather than a comprehensive outsourced finance function.'),
 ('Outsourced accounting provider', 'A client has reliable accounting and reporting but needs strategic financial leadership.'),
 ('Commercial banker', 'A borrower needs improved financial reporting, forecasting or help evaluating financing alternatives.'),
 ('Business attorney', 'A client needs financial help with a partner buyout, ownership transition or transaction.'),
 ('Wealth advisor', 'A business owner needs help evaluating the financial implications of business decisions, growth or an eventual sale.'),
 ('Transaction advisor', 'A business needs help preparing for a sale, financial due diligence or transaction execution.'),
]
collab_rows = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in COLLAB)
partners = f'''<section class="band stone"><div class="in">
  <h1>For advisors</h1>
  <p class="lede">A senior CFO you can introduce to your clients with confidence. I work alongside your client&rsquo;s existing advisors, respect established relationships and keep you informed.</p>
  <div class="btns"><a class="btn" href="contact.html">Introduce a client</a><a class="btn ghost" href="#capability-statement">Share my capability statement</a></div>
</div></section>
<section class="band" id="capability-statement"><div class="in share">
  <div><h2>Introduce McAtee CFO Advisory to your clients</h2>
  <p class="mute">If you have a client who could benefit from experienced CFO-level guidance, please feel free to share my one-page capability statement. It provides an overview of my services, experience and approach to working alongside existing professional advisors.</p>
  <p class="fine">No sign-up needed. Download it, save it and forward it as you like.</p></div>
  <div class="doc-card">
    <svg class="pdf-ico" viewBox="0 0 48 60" aria-hidden="true"><path d="M4 2h28l14 14v40a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2z" fill="var(--bg)" stroke="var(--accent)" stroke-width="2.5"/><path d="M32 2v14h14" fill="none" stroke="var(--accent)" stroke-width="2.5"/><rect x="2" y="32" width="34" height="14" rx="2" fill="var(--accent)"/><text x="19" y="43" text-anchor="middle" font-size="10" font-weight="800" fill="#fff" font-family="sans-serif">PDF</text></svg>
    <div><b>McAtee CFO Advisory</b><span>One-page capability statement &middot; PDF</span>
    <div class="btns"><a class="btn" href="{CAPSTMT}" download="{CAPNAME}"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" style="margin-right:8px"><path d="M10 3v10m-4-4 4 4 4-4M4 16h12" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>Download</a><a class="btn ghost" href="{CAPSTMT}" target="_blank" rel="noopener">View</a></div></div>
  </div>
</div></section>
<section class="band"><div class="in">
  <div class="sec-head"><h2>Working together to serve your clients</h2><p>McAtee CFO Advisory welcomes opportunities to collaborate with CPA firms, fractional CFO practices, outsourced accounting providers and other professional advisors.</p></div>
  <div class="twocol">
    <p class="mute" style="font-size:18px">Some clients need a comprehensive outsourced finance function, while others need experienced CFO-level guidance alongside their existing accounting resources. We can work together to provide the level of support that best serves the client.</p>
    <p class="mute" style="font-size:18px">My objective is to complement existing professional relationships, respect established scopes of service and help make sure clients get the financial guidance they need. I can work independently or alongside you, whichever best serves the client, and a referral never asks you to give up or diminish your client relationship.</p>
  </div>
  <div class="cmp">
    <h3>Illustrative opportunities for collaboration</h3>
    <div class="scroll"><table><thead><tr><th>Referral partner</th><th>Potential opportunity</th></tr></thead><tbody>{collab_rows}</tbody></table></div>
    <p class="fine">These are illustrative examples, not commitments to specific referral arrangements.</p>
  </div>
</div></section>
<section class="band ground"><div class="in">
  <div class="sec-head"><h2>Who I work with</h2><p>Your clients get experienced CFO judgment, and your relationship with them stays where it is.</p></div>
  <div class="areas">{partner_cards}</div>
</div></section>
<section class="band"><div class="in">
  <div class="sec-head"><h2>How a referral works</h2></div>
  <div class="steps">
    <div><span class="n">01</span><h3>Introduce us</h3><p>An email or a call is enough. Use the form, or reach me directly at {PHONE}.</p></div>
    <div><span class="n">02</span><h3>I listen first</h3><p>A complimentary introductory conversation with the owner, at no cost to them or to you.</p></div>
    <div><span class="n">03</span><h3>You stay informed</h3><p>With the client&rsquo;s permission, I&rsquo;ll let you know whether and how we&rsquo;re working together, and share what you need.</p></div>
    <div><span class="n">04</span><h3>Scopes stay clear</h3><p>Bookkeeping, accounting, tax and legal work stay with you or the client&rsquo;s existing advisors.</p></div>
  </div>
</div></section>
{CTA}'''

# ------------------------------------------------------------------ detail pages
SVC_BY = {d['slug']: d for d in SERVICE_PAGES}
SIT_BY = {d['slug']: d for d in SITUATIONS}
SVC_FILES = {d['slug'] + '.html' for d in SERVICE_PAGES}
SIT_FILES = {d['slug'] + '.html' for d in SITUATIONS}
CASE_FILES = {c['slug'] + '.html' for c in CASE_STUDIES if c.get('detail')}

def case_callout(slug, extra=''):
    c = CASE_BY[slug]
    link = f'<a class="more" href="{c["slug"]}.html">Read the case study</a>' if c.get('detail') else f'<a class="more" href="case-studies.html#{c["slug"]}">See case studies</a>'
    status = f' <span class="status-tag">{c["status"]}</span>' if c.get('status') else ''
    ctx = f'<p class="ctx" style="margin-top:6px">{c["ctx"]}</p>' if c.get('ctx') else ''
    ex = f' {extra}' if extra else ''
    return f'<div class="callout"><b>{c["title"]}{status}</b><p>{c["summary"]}{ex}</p>{ctx}<p style="margin-top:10px">{link}</p></div>'

def sit_page(d):
    sv = SVC_BY[d['service']]
    others = ''.join(f'<a href="{o["slug"]}.html">{o["short"]}</a>' for o in SITUATIONS if o is not d)
    proof = case_callout(d['case'], d.get('extra', '')) if d.get('case') else f'<div class="callout"><b>{d["result"][0]}</b><p>{d["result"][1]}</p></div>'
    return f'''<section class="band stone"><div class="in">
  <p class="crumb"><a href="situations.html">Back to Situations</a></p>
  <h1>{d['q']}</h1>
  <p class="lede">{d['lede']}</p>
  <div class="btns"><a class="btn" href="contact.html">Let&rsquo;s talk</a></div>
</div></section>
<section class="band"><div class="in twocol">
  <div><h2>Sound familiar?</h2><ul class="big">{lis(d['signs'])}</ul></div>
  <div><h2>How I can help</h2><ul class="big">{lis(d['do'])}</ul></div>
</div>
<div class="in">{proof}
<p class="fine">Client names stay confidential.</p></div></section>
<section class="band ground"><div class="in twocol">
  <div><h2>Where to start</h2><p class="mute" style="margin:12px 0 18px">Owners in this situation often start with the <b style="color:var(--ink)">{sv['name']}</b>. {sv['tag']}</p><a class="btn ghost" href="{sv['slug']}.html">About the {sv['name']}</a></div>
  <div><h2>Other situations</h2><div class="chips">{others}</div></div>
</div></section>
{CTA}'''

def svc_page(d):
    steps = ''.join(f'<div><span class="n">0{i}</span><h3>{t}</h3><p>{x}</p></div>' for i, (t, x) in enumerate(d['steps'], 1))
    rel = ''.join(f'<a href="{r}.html">{SIT_BY[r]["short"]}</a>' for r in d['related'])
    lv = f'<section class="band"><div class="in"><div class="sec-head" style="margin-bottom:8px"><h2>Levels of involvement</h2></div>{levels_table(d["levels"])}</div></section>' if d.get('levels') else ''
    gn = f'<p class="mute" style="margin-top:8px">{d["get_note"]}</p>' if d.get('get_note') else ''
    return f'''<section class="band stone"><div class="in">
  <p class="crumb"><a href="services.html">Back to Services</a></p>
  <h1>{d['name']}</h1>
  <p class="lede"><b style="color:var(--accent)">{d['tag']}</b> {d['lede']}</p>
  <div class="btns"><a class="btn" href="contact.html">Let&rsquo;s talk</a></div>
</div></section>
{lv}
<section class="band{' ground' if lv else ''}"><div class="in twocol">
  <div><h2>{d['get_h']}</h2>{gn}<ul class="big">{lis(d['get'])}</ul></div>
  <div><h2>A good fit when</h2><ul class="big">{lis(d['fit'])}</ul><h3 style="margin-top:28px">How it&rsquo;s priced</h3><p class="mute" style="margin-top:6px">{d['price']}</p></div>
</div></section>
<section class="band{'' if lv else ' ground'}"><div class="in">
  <div class="sec-head"><h2>How it works</h2></div>
  <div class="steps">{steps}</div>
</div></section>
<section class="band{' ground' if lv else ''}"><div class="in">
  {case_callout(d['case']).replace('class="callout"', 'class="callout" style="margin-top:0"', 1)}
  <h2 style="margin-top:44px;font-size:26px">Related situations</h2><div class="chips" style="margin-top:14px">{rel}</div>
</div></section>
{CTA}'''

sit_cards = ''.join(f'<a class="card" href="{d["slug"]}.html"><h3>{d["q"]}</h3><p>{d["lede"]}</p><span class="more">Read more</span></a>' for d in SITUATIONS)
situations = f'''<section class="band stone"><div class="in">
  <h1>Situations I help with</h1>
  <p class="lede">Most owners don&rsquo;t call looking for a CFO. They call because a specific question or decision is in front of them: an opportunity to plan for, or a problem to solve. Here are the most common ones.</p>
</div></section>
<section class="band ground"><div class="in"><div class="cards">{sit_cards}</div></div></section>
{CTA}'''

PAGES = [
 ('index.html', 'Fractional CFO | Birmingham, AL and Nationwide | McAtee CFO Advisory', 'Experienced fractional CFO for owner-led businesses and family offices. Based in Birmingham, Alabama, serving clients locally and nationwide, alongside your accounting team and CPA.', home),
 ('services.html', 'Fractional CFO Services | McAtee CFO Advisory, Birmingham AL', 'Financial Clarity Diagnostic, Ongoing CFO Partner, and transactions and special situations, for owner-led businesses and family offices.', services),
 ('case-studies.html', 'Case Studies | Fractional CFO, Birmingham AL | McAtee CFO Advisory', 'Real examples of experienced financial leadership: growth and a sale, a profit diagnostic, an ownership transition, a turnaround and an orderly wind-down.', case_studies),
 ('approach.html', 'How we work | McAtee CFO Advisory', 'Every engagement starts by listening. How McAtee CFO Advisory works alongside your accounting team and CPA, with answers to common questions, including cost.', approach),
 ('about.html', 'Neal McAtee, CFA, Fractional CFO | McAtee CFO Advisory', 'Neal McAtee, CFA: 15 years as an operating CFO, four boards, and a background in investment management and capital markets.', about),
 ('partners.html', 'For Advisors: CPAs, Bankers and Fractional CFO Firms | McAtee CFO Advisory', 'A senior fractional CFO who collaborates with CPA firms, fractional CFO practices, bankers, attorneys and other advisors, and respects existing client relationships.', partners),
 ('situations.html', 'Situations | Fractional CFO, Birmingham AL | McAtee CFO Advisory', 'Growth, profit, cash, lenders, partner buyouts, selling, wind-downs and family offices: the situations a Birmingham fractional CFO helps owners through.', situations),
 *[(d['slug'] + '.html', d['title'], d['desc'], svc_page(d)) for d in SERVICE_PAGES],
 *[(d['slug'] + '.html', d['title'], d['desc'], sit_page(d)) for d in SITUATIONS],
 *[(c['slug'] + '.html', c['pagetitle'], c['desc'], case_page(c)) for c in CASE_STUDIES if c.get('detail')],
 ('privacy.html', 'Privacy Policy | McAtee CFO Advisory', 'How the McAtee CFO Advisory website handles information: the contact form, scheduling, email and analytics.', privacy),
 ('contact.html', 'Let’s Talk | McAtee CFO Advisory', 'Schedule a complimentary 30-minute introductory conversation with Neal McAtee, fractional CFO, or send an email or call.', contact),
]

# Old addresses that moved. Cloudflare reads this file and redirects; it is not served as a page.
REDIRECTS = '/monthly-cfo-partner /ongoing-cfo-partner 301\n/monthly-cfo-partner.html /ongoing-cfo-partner 301\n'

FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="4" fill="#0033a0"/><path d="M8 9v15h16" fill="none" stroke="#fff" stroke-width="3.2"/><path d="M11 20l5-5 3 3 5-6" fill="none" stroke="#fff" stroke-width="3.2" stroke-linejoin="round"/></svg>'

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for fn, t, d, b in PAGES:
        open(os.path.join(OUT, fn), 'w').write(page(fn, t, d, b))
    open(os.path.join(OUT, '404.html'), 'w').write(page('404.html', 'Page not found | McAtee CFO Advisory', 'Page not found.', '<section class="band stone"><div class="in"><h1>That page isn&rsquo;t here.</h1><p class="lede">Try the <a href="index.html">home page</a>, or <a href="contact.html">get in touch</a>.</p></div></section>'))
    open(os.path.join(OUT, 'favicon.svg'), 'w').write(FAVICON)
    open(os.path.join(OUT, '_redirects'), 'w').write(REDIRECTS)
    open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{DOMAIN}/{"" if fn == "index.html" else fn.replace(".html", "")}</loc></url>' for fn, *_ in PAGES) + '</urlset>\n')
    shutil.copytree(os.path.join(HERE, 'fonts'), os.path.join(OUT, 'fonts'), dirs_exist_ok=True)
    shutil.copy(os.path.join(HERE, '_headers'), os.path.join(OUT, '_headers'))
    for f in ('styles.css', 'site.js', 'neal-mcatee.jpg', 'neal-mcatee-sq.jpg', 'og-image.png', CAPSTMT):
        shutil.copy(os.path.join(HERE, f), os.path.join(OUT, f))
    stale = os.path.join(OUT, 'monthly-cfo-partner.html')
    if os.path.exists(stale): os.remove(stale)
    print('built', len(PAGES), 'pages', '(DRAFT notes on)' if DRAFT else '')
