#!/usr/bin/env python3
"""Builds the McAtee CFO Advisory static site into ../site from the page content below.
Run: python3 build.py   (then upload the ../site folder to Cloudflare Pages)."""
import os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import SERVICE_PAGES, SITUATIONS
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'site')
DOMAIN = 'https://mcateecfoadvisory.com'
EMAIL = 'neal@McAteeCFOAdvisory.com'
PHONE = '901-230-0912'

import json as _json
_ORG = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": "McAtee CFO Advisory",
  "description": "Fractional CFO, interim CFO and financial advisory services for founder-led companies and family offices.",
  "url": "https://mcateecfoadvisory.com", "email": "neal@McAteeCFOAdvisory.com", "telephone": "+1-901-230-0912",
  "address": {"@type": "PostalAddress", "addressLocality": "Birmingham", "addressRegion": "AL", "addressCountry": "US"},
  "areaServed": [{"@type": "GeoCircle", "geoMidpoint": {"@type": "GeoCoordinates", "latitude": 33.5186, "longitude": -86.8104}, "geoRadius": "100000"}, {"@type": "City", "name": "Birmingham"}, {"@type": "State", "name": "Alabama"}, {"@type": "Country", "name": "United States"}],
  "founder": {"@type": "Person", "name": "Neal McAtee", "jobTitle": "Founder and Fractional CFO"},
  "knowsAbout": ["Fractional CFO", "Cash flow forecasting", "13-week cash flow", "Three-statement financial forecasting", "Partner buyouts", "Sale preparation", "Bank refinancing", "Business wind-downs"]}
_PERSON = {"@context": "https://schema.org", "@type": "Person", "name": "Neal McAtee", "honorificSuffix": "CFA",
  "jobTitle": "Founder and Fractional CFO", "worksFor": {"@type": "ProfessionalService", "name": "McAtee CFO Advisory"},
  "address": {"@type": "PostalAddress", "addressLocality": "Birmingham", "addressRegion": "AL", "addressCountry": "US"},
  "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Vanderbilt University, Owen Graduate School of Management"}, {"@type": "CollegeOrUniversity", "name": "Rhodes College"}],
  "hasCredential": "CFA charterholder", "image": "https://mcateecfoadvisory.com/neal-mcatee.jpg", "sameAs": ["https://www.linkedin.com/in/nealmcatee"]}
_ld = lambda o: '<script type="application/ld+json">' + _json.dumps(o).replace('</', '<\\/') + '</script>\n'
JSONLD = {'index.html': _ld(_ORG), 'about.html': _ld(_PERSON)}

NAV = [('index.html', 'Home'), ('services.html', 'Services'), ('situations.html', 'Situations'), ('approach.html', 'How we work'), ('about.html', 'About')]

def page(fname, title, desc, body):
    sec = 'services.html' if fname in SVC_FILES else 'situations.html' if fname in SIT_FILES else fname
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
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
{JSONLD.get(fname, "")}</head>
<body>
<header><div class="in">
  <a class="logo" href="index.html"><i aria-hidden="true"></i>McAtee CFO Advisory</a>
  <nav aria-label="Main">{nav}<a class="cta" href="contact.html"{cur}>Request an initial review</a></nav>
</div></header>
<main>
{body}
</main>
<footer class="band"><div class="in">
  <div><p class="q">Every business owner deserves the truth about their numbers.</p><p>Fractional CFO, interim CFO and advisory services for founder-led companies and family offices. Based in Birmingham, Alabama: in person within about an hour&rsquo;s drive, and by video anywhere.</p></div>
  <div><h3>Pages</h3>{''.join(f'<a href="{h}">{t}</a>' for h, t in NAV)}<a href="partners.html">For CPAs, bankers and advisors</a><a href="contact.html">Request an initial review</a></div>
  <div><h3>Contact</h3><p>Neal McAtee, CFA</p><a href="mailto:{EMAIL}">{EMAIL}</a><a href="tel:+19012300912">{PHONE}</a><a href="https://www.linkedin.com/in/nealmcatee">LinkedIn</a></div>
</div>
<div class="legal"><span>&copy; 2026 McAtee CFO Advisory</span><span>Works alongside your bookkeeper and CPA. Does not provide audit, tax preparation or legal services.</span></div>
</footer>
<script src="site.js"></script>
</body>
</html>
'''

CTA = '''<section class="band dark"><div class="in cta-band">
  <h2>If something in your numbers doesn&rsquo;t add up, let&rsquo;s talk.</h2>
  <div class="btns"><a class="btn" href="contact.html">Request an initial review</a></div>
</div></section>'''

CMP = [
 ('Your bookkeeper and CPA', 'Look to provide the entire suite themselves: bookkeeping, accounting, tax and CFO', 'Stay in place. I work alongside them'),
 ('Need the full stack?', 'One firm provides all of it', 'I help you build and manage it: bookkeepers, CPA, PEO, attorneys and other advisors, chosen for you'),
 ('Who you work with', 'A team, often led day to day by staff accountants', 'A senior CFO, personally, every time'),
 ('Where the time goes', 'Transactions, the monthly close and compliance', 'Cash, profit, lenders and the big decisions'),
 ('Best for', 'Owners who want one firm to run the whole finance function', 'Owners who like their accountants and want a senior CFO at the table'),
]
CMP_ROWS = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in CMP)

RESULTS = [
 ('Found the profit leak', 'Revenue rose more than $800K while profit fell. We traced it to about $40K a month of operating expense growth and laid out what to fix.'),
 ('Turned the cash around', 'Took a company from about $500K a month of cash burn to positive cash flow, negotiated lender forbearances and supported a sale that returned the senior lender&rsquo;s full principal.'),
 ('Partner buyout and growth plan', 'Guiding an owner through buying out a partner, from deal, valuation and financing review to closing, then building the forecast, 13-week cash plan and monthly review behind a plan to more than double revenue.'),
 ('Wound down a C corporation', 'After an asset sale, managed corporate approvals, final tax returns and account closures across 23 sales-tax jurisdictions.'),
]
results_html = ''.join(f'<div><b>{t}</b><p>{d}</p></div>' for t, d in RESULTS)

CREDS = [('15 years', 'as a CFO'), ('4 boards', 'two audit committees, one audit chair'), ('CFA', 'charterholder'), ('$750M+', 'assets co-managed'), ('5&times; WSJ', 'All-Star analyst'), ('Vanderbilt', 'MBA, finance &amp; accounting')]
creds_html = ''.join(f'<div><b>{a}</b>{b}</div>' for a, b in CREDS)

STEPS = [('Listen', 'I start with you, your business and your goals, and talk with your bookkeeper and CPA.'),
         ('Understand', 'We normalize the numbers and find what is really driving profit and cash.'),
         ('Advise', 'You get a short, practical plan with the honest answer, even when it isn&rsquo;t the easy one.'),
         ('Carry it out', 'We stay at the table to put the plan to work, month after month.')]
steps_html = ''.join(f'<div><span class="n">0{i}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(STEPS, 1))

SERVICES = [
 ('Financial Clarity Diagnostic', 'A fixed-fee review over two to three weeks.', 'financial-clarity-diagnostic',
  'We normalize your financials, find what is really driving profit and cash, and walk through a short, practical plan.'),
 ('Monthly CFO Partner', 'CFO judgment without a CFO salary.', 'monthly-cfo-partner',
  'A standing monthly review: results against plan, a 13-week cash forecast, a 12-month three-statement forecast, the KPIs that matter and a decision meeting with you.'),
 ('Transactions and Special Situations', 'For the decisions that only come once.', 'transactions-and-special-situations',
  'Partner buyouts, acquisitions, sale preparation and diligence, bank refinancing, lender negotiations, turnarounds and orderly wind-downs.'),
]
svc_cards = ''.join(f'<div class="card"><p class="k">{k}</p><h3>{t}</h3><p>{d}</p><a class="more" href="{a}.html">More about this</a></div>' for t, k, a, d in SERVICES)

home = f'''<section class="band stone"><div class="in hero">
  <div>
    <h1>Helping business owners get more out of their numbers.</h1>
    <p class="sub">Your CPA tells you what happened. <b>I help you decide what to do next.</b></p>
    <p class="who"><b style="color:var(--ink)">Fractional CFO</b> for founder-led companies with $2 million to $50 million in revenue, and for family offices. Based in Birmingham, in person across central Alabama and by video anywhere.</p>
    <div class="btns"><a class="btn" href="contact.html">Request an initial review</a><a class="btn ghost" href="services.html">See how I help</a></div>
  </div>
  <div class="fig" role="img" aria-label="Illustration: revenue climbing while profit falls, with the widening gap marked as the question owners bring"><svg id="chart"></svg></div>
</div></section>

<section class="band"><div class="in">
  <div class="sec-head"><h2>Owners usually call when&hellip;</h2></div>
  <ul class="calls">
    <li><a href="cash-is-tight.html">Cash is tight and you can&rsquo;t see why</a></li>
    <li><a href="profit-not-growing.html">Revenue is growing but profit isn&rsquo;t</a></li>
    <li><a href="bank-and-lenders.html">The bank wants better reporting</a></li>
    <li><a href="partner-buyouts.html">A partner buyout, acquisition or sale is on the horizon</a></li>
    <li><a href="growth-planning.html">You&rsquo;re growing and not sure you can afford the next hire, truck or location</a></li>
    <li><a href="monthly-cfo-partner.html">You want a sounding board who will challenge your thinking</a></li>
  </ul>
  <p class="fine" style="margin-top:8px"><a class="more" href="situations.html">See all the situations I help with</a></p>
</div></section>

<section class="band ground"><div class="in">
  <div class="sec-head"><h2>Three ways to work together</h2><p>From a one-time look under the hood to a standing seat at your table.</p></div>
  <div class="cards">{svc_cards}</div>
</div></section>

<section class="band"><div class="in not">
  <div><h2>I work alongside your bookkeeper and CPA.</h2><p class="mute" style="margin-top:18px">You have a good bookkeeper and a good CPA, but no one at the table to help you decide what the numbers mean and what to do next. <b style="color:var(--ink)">That&rsquo;s the seat I fill.</b></p></div>
  <div class="split">
    <div><h3>They prepare the numbers</h3><ul><li>Bookkeeping</li><li>Monthly close</li><li>Tax returns</li><li>Compliance</li></ul></div>
    <div><h3>I help you use them</h3><ul><li>Cash forecasts</li><li>Profit diagnostics</li><li>KPIs</li><li>Lender relationships</li><li>The big decisions</li></ul></div>
  </div>
</div>
<div class="in cmp">
  <h3>CFO advice, not bookkeeping</h3>
  <div class="scroll"><table>
    <thead><tr><th></th><th>Full-service fractional CFO firms</th><th>McAtee CFO Advisory</th></tr></thead>
    <tbody>{CMP_ROWS}</tbody>
  </table></div>
  <p class="fine">CPA, banker or wealth advisor? <a href="partners.html">See how I work with referral partners.</a></p>
</div></section>

<section class="band stone"><div class="in">
  <div class="sec-head"><h2>Representative results</h2><p>Client names stay confidential. These are real engagements, described with the owners&rsquo; numbers rounded.</p></div>
  <div class="results two">{results_html}</div>
</div></section>

<section class="band"><div class="in">
  <div class="sec-head"><div class="who-row"><img class="face" src="neal-mcatee-sq.jpg" alt="Neal McAtee, CFA" width="120" height="120"><h2>A CFO who has sat on every side of the table</h2></div><p>CFO and board audit chair, portfolio manager and hedge fund founder, and Wall Street research analyst. That mix lets me see your business the way an owner, a lender and a buyer each will.</p></div>
  <div class="creds">{creds_html}</div>
  <div class="callout"><b>Most recently, CFO of WorthPoint</b><p>Supported 4x growth in recurring revenue in just over three years, cut the monthly close from 30+ days to under 5, and led diligence through its January 2026 sale.</p></div>
  <div class="btns"><a class="btn ghost" href="about.html">About Neal</a></div>
</div></section>

<section class="band ground"><div class="in">
  <div class="sec-head"><h2>Every engagement starts by listening</h2><p>Then the numbers. The goal is better decisions, not more reports.</p></div>
  <div class="steps">{steps_html}</div>
</div></section>
{CTA}'''

AREAS = [
 ('Grow', ['Strategic CFO leadership', 'Cash flow planning', 'Capital and banking', 'Forecasting', 'Board reporting']),
 ('Understand', ['Financial diagnostics', 'Profitability analysis', 'KPI development', 'Process improvement', 'AI in finance']),
 ('Navigate', ['Liquidity management', 'Turnarounds', 'Wind-downs and dissolutions', 'Interim CFO']),
 ('Build', ['Choosing bookkeepers and CPA firms', 'PEO and payroll providers', 'Finding the right attorneys', 'Insurance and banking relationships', 'Finance and HR policies']),
 ('Sell', ['Sale preparation', 'Diligence files and data rooms', 'Banker and buyer coordination', 'Deal negotiation', 'Support through closing']),
]
areas_html = ''.join(f'<div><h3>{t}</h3><ul>' + ''.join(f'<li>{i}</li>' for i in l) + '</ul></div>' for t, l in AREAS)

def svc(aid, title, tag, what, get, fit, shape, link=''):
    return f'''<div class="svc" id="{aid}">
  <div><h2>{title}</h2><p class="tag">{tag}</p><p style="margin-top:16px"><a class="more" href="{link}.html">Full details</a></p></div>
  <div><p style="font-size:19px;color:var(--ink);margin-bottom:24px">{what}</p>
  <div class="cols"><div><h4>What you get</h4><ul class="mute">{''.join(f'<li>{g}</li>' for g in get)}</ul></div>
  <div><h4>A good fit when</h4><p>{fit}</p><h4 style="margin-top:18px">How it works</h4><p>{shape}</p></div></div></div>
</div>'''

services = f'''<section class="band stone"><div class="in">
  <h1>Services</h1>
  <p class="lede">Three ways to work together. Each one starts with listening, and each one works alongside your bookkeeper and CPA.</p>
</div></section>
<section class="band"><div class="in">
{svc('diagnostic', 'Financial Clarity Diagnostic', 'A fixed-fee review over two to three weeks.',
     'A focused look at your financials to find out what is really driving profit and cash, and what to do about it.',
     ['Normalized financials you can compare period to period', 'The real drivers of margin, expense growth and cash', 'A short written plan with priorities', 'A working session to walk through it with you'],
     'Something in the numbers doesn&rsquo;t add up, or you want an independent baseline before a bigger decision.',
     'Fixed fee, agreed up front. Many clients continue into the Monthly CFO Partner.', 'financial-clarity-diagnostic')}
{svc('monthly', 'Monthly CFO Partner', 'CFO judgment without a CFO salary.',
     'A standing monthly rhythm that turns your reports into decisions, with a CFO who knows your business.',
     ['Results against plan, explained', 'A rolling 13-week cash forecast', 'A 12-month, three-statement forecast, so you can see how the P&amp;L and balance sheet drive cash', 'The handful of KPIs that matter for your business', 'A monthly decision meeting with you', 'Support with your bank and lenders'],
     'You&rsquo;re growing, borrowing or planning, and you want someone at the table every month.',
     'Monthly retainer, scoped to the hours and meetings you need.', 'monthly-cfo-partner')}
{svc('transactions', 'Transactions and Special Situations', 'For the decisions that only come once.',
     'Hands-on help through the moments that shape a business and its owner.',
     ['Partner buyouts and acquisitions', 'Sale preparation, diligence and data rooms', 'Bank refinancing and lender negotiations', 'Turnarounds and forbearance', 'Orderly wind-downs and dissolutions', 'Interim CFO coverage'],
     'A transaction, a lender conversation or a hard turn is coming, and the stakes are high.',
     'Project fee or interim engagement, scoped to the situation.', 'transactions-and-special-situations')}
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

TL = [
 ('2026 &ndash; now', 'McAtee CFO Advisory, Founder &amp; Fractional CFO', 'Fractional CFO, interim CFO and advisory services for founder-led companies and family offices.'),
 ('2011 &ndash; 2026', 'WorthPoint Corporation, CFO and Board Member', 'CFO and audit committee member of a subscription information company through its January 2026 sale. 4x recurring revenue growth, a close cut from 30+ days to under 5, three refinancings, acquisitions and dispositions, and finance, HR and payroll built as headcount tripled. Director since 2009.'),
 ('2009 &ndash; 2018', 'Reliant Investment Management, Portfolio Manager', 'Co-managed a $150M core equity portfolio and served on the strategy team for a $600M fixed income portfolio.'),
 ('2004 &ndash; 2016', 'Red Rock Partners, Co-Founder &amp; Managing Member', 'Founded and ran a long/short equity hedge fund, overseeing investments, fund administration, compliance and annual audits.'),
 ('1996 &ndash; 2004', 'Morgan Keegan &amp; Co., Managing Director, Equity Research', 'Oil services and distributed power analyst and co-research director. Five-time Wall Street Journal All-Star and Forbes Top Analyst.'),
]
tl_html = ''.join(f'<div><span class="yr">{y}</span><h3>{t}</h3><p>{d}</p></div>' for y, t, d in TL)
BOARDS = [('WorthPoint Corporation', 'Director and audit committee'), ('Boomerang Tube', 'Outside director and audit committee'), ('Alden Resources', 'Outside director'), ('St. Mary&rsquo;s Episcopal School', 'Trustee and audit committee chair')]
boards_html = ''.join(f'<div><b>{a}</b>{b}</div>' for a, b in BOARDS)

about = f'''<section class="band stone"><div class="in bio">
  <div class="photo"><img src="neal-mcatee.jpg" alt="Neal McAtee, CFA" width="800" height="1000"></div>
  <div>
    <h1>Neal McAtee, CFA</h1>
    <p class="lede" style="color:var(--accent);font-weight:700">Founder, McAtee CFO Advisory</p>
    <p style="margin-top:20px">I started McAtee CFO Advisory after 15 years as a CFO and board member. Most owners of $2 million to $50 million companies have a good bookkeeper and a good CPA, but no one at the table to help them decide what the numbers mean and what to do next. That&rsquo;s the seat I fill.</p>
    <p>My background lets me see a business from every side of the table. As CFO of WorthPoint I built the finance function, raised capital, refinanced debt and led the company through its 2026 sale. Before that I managed money as a portfolio manager and hedge fund founder, and spent eight years as a Wall Street research analyst. I&rsquo;ve served on four boards, including two audit committees and one audit chair.</p>
    <p>I&rsquo;m a CFA charterholder with an MBA from Vanderbilt&rsquo;s Owen School (concentrations in both finance and accounting) and a degree in mathematics and economics from Rhodes College. I live in Birmingham, Alabama.</p>
  </div>
</div></section>
<section class="band"><div class="in">
  <blockquote>&ldquo;Every business owner deserves the truth.&rdquo;</blockquote>
  <p class="mute">My job is to listen first, understand the business, and give honest, practical financial advice, even when the answer isn&rsquo;t the easy one. As an analyst I learned that the story behind the numbers matters as much as the numbers. As a CFO I learned that owners need practical answers, not more reports.</p>
</div></section>
<section class="band ground"><div class="in">
  <div class="sec-head"><h2>Career</h2><p>Three decades across operating companies, investment management and research.</p></div>
  <div class="tl">{tl_html}</div>
</div></section>
<section class="band"><div class="in">
  <div class="sec-head"><h2>Board service</h2><p>Board and audit-committee work means I know what directors, lenders and buyers look for.</p></div>
  <div class="creds">{boards_html}</div>
</div></section>
{CTA}'''

FAQ = [
 ('Will you replace my bookkeeper or CPA?', 'No. I work alongside them. They prepare the financial information and handle tax and compliance. I help you use that information to make better decisions, and I often make their work easier by asking the right questions early.'),
 ('What if I need the whole finance team?', 'I can help you build and manage it, the way an in-house CFO would: choosing a bookkeeper or CPA firm, a PEO or payroll provider, attorneys, insurance and banking relationships, then keeping them coordinated. You get the full stack without being locked into one firm for all of it.'),
 ('What size companies do you work with?', 'Mostly founder-led companies with $2 million to $50 million in revenue, across industries. Service businesses with real assets, such as equipment, vehicles or locations, are a particularly good fit. I also work with family offices and the companies they own.'),
 ('How is this different from hiring a full-time CFO?', 'You get the same judgment and experience for a fraction of the cost, scaled to what your business needs today. Many companies under $50 million don&rsquo;t need a full-time CFO, but they do need CFO-level thinking.'),
 ('What happens in the initial review?', 'It&rsquo;s a 30-minute conversation, at no cost. You tell me what&rsquo;s on your mind, I ask questions, and we decide together whether a diagnostic, a monthly engagement or something else makes sense. If I&rsquo;m not the right fit, I&rsquo;ll say so.'),
 ('Do you work in person or remotely?', 'Both. I&rsquo;m based in Birmingham and meet in person with owners within about an hour&rsquo;s drive, including Hoover, Tuscaloosa, Cullman, Gadsden, Anniston and Talladega. I work by video with owners anywhere.'),
 ('How do you handle confidentiality?', 'Everything you share stays confidential, and I&rsquo;m glad to sign a non-disclosure agreement before we look at your numbers. Client names are never used without permission.'),
]
faq_html = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)

approach = f'''<section class="band stone"><div class="in">
  <h1>How we work</h1>
  <p class="lede">Every engagement starts by listening: to you, your team, your bookkeeper and your CPA. Then the numbers.</p>
</div></section>
<section class="band"><div class="in">
  <div class="steps">{steps_html}</div>
</div></section>
<section class="band ground"><div class="in not">
  <div><h2>Your CPA tells you what happened. I help you decide what to do next.</h2></div>
  <div class="split">
    <div><h3>Your bookkeeper and CPA</h3><ul><li>Record transactions and close the month</li><li>Prepare financial statements</li><li>File tax returns and keep you compliant</li></ul></div>
    <div><h3>McAtee CFO Advisory</h3><ul><li>Explain what the numbers mean</li><li>Forecast cash and plan ahead</li><li>Negotiate with lenders, guide deals and help you make the big decisions</li></ul></div>
  </div>
</div></section>
<section class="band"><div class="in">
  <div class="sec-head"><h2>Common questions</h2><p>If yours isn&rsquo;t here, ask it in your review request.</p></div>
  <div>{faq_html}</div>
</div></section>
{CTA}'''

REV = ['Under $2 million', '$2 million to $10 million', '$10 million to $25 million', '$25 million to $50 million', 'Over $50 million', 'Family office']
contact = f'''<section class="band stone"><div class="in contact">
  <div>
    <h1>Request an initial review</h1>
    <p class="lede">A 30-minute conversation about your business and what&rsquo;s on your mind. Tell me a little first, then pick a time that suits you.</p>
    <form id="review" novalidate style="margin-top:28px">
      <label>Your name<input id="name" name="name" autocomplete="name" required></label>
      <label>Company<input id="company" name="company" autocomplete="organization"></label>
      <label>Email<input id="email" name="email" type="email" autocomplete="email" required></label>
      <label>Phone <span>(optional)</span><input id="phone" name="phone" type="tel" autocomplete="tel"></label>
      <label>Your role<select id="role" name="role"><option value="">Choose one</option><option>Owner or CEO</option><option>Family office</option><option>CPA, banker or advisor making a referral</option><option>Other</option></select></label>
      <label>Annual revenue<select id="revenue" name="revenue"><option value="">Choose one</option>{''.join(f'<option>{r}</option>' for r in REV)}</select></label>
      <label class="full">What&rsquo;s on your mind?<textarea id="message" name="message" placeholder="For example: cash is tight even though sales are up, or we're thinking about buying out a partner."></textarea></label>
      <div class="hp" aria-hidden="true"><label>Website<input id="website" name="website" tabindex="-1" autocomplete="off"></label></div>
      <div id="ts" class="full"></div>
      <div class="full"><button class="btn" type="submit">Continue to scheduling</button></div>
      <p id="status" class="status" role="status"></p>
    </form>
    <div id="done" class="done" style="margin-top:28px" tabindex="-1">
      <h2>Thank you. Now pick a time.</h2>
      <p class="mute">Your note is on its way to Neal. Choose a 30-minute slot below, and you&rsquo;ll get a calendar confirmation by email.</p>
      <div class="btns"><a class="btn" id="book" href="#" target="_blank" rel="noopener">Choose a time</a></div>
      <p class="fine">Prefer email? Write to {EMAIL}.</p>
    </div>
  </div>
  <aside class="side">
    <div><h3>What to expect</h3><p>A conversation, not a sales pitch. We&rsquo;ll talk about your business and decide together whether working together makes sense.</p></div>
    <div><h3>Email</h3><a href="mailto:{EMAIL}">{EMAIL}</a></div>
    <div><h3>Phone</h3><a href="tel:+19012300912">{PHONE}</a></div>
    <div><h3>Referring a client?</h3><p>CPAs, bankers and wealth advisors are welcome to use this form or call directly. I&rsquo;ll keep you in the loop.</p></div>
  </aside>
</div></section>'''

PARTNER_GROUPS = [
 ('CPAs and bookkeepers', ['I never prepare books or tax returns, so your client stays your client.', 'Clients who need bookkeeping, accounting or tax work get referred back to you.', 'I keep you in the loop, with the client&rsquo;s permission, and make year-end easier by asking the right questions early.']),
 ('Bankers and lenders', ['Owners who send clean monthly reporting, explain variances and defend a forecast are easier to lend to.', 'I&rsquo;ve negotiated with lenders from both sides of the table, including through forbearance.', 'In the turnaround I led, the sale returned the senior lender&rsquo;s full principal. My job is honest numbers and a workable plan, not a discount.']),
 ('Wealth advisors and family offices', ['Owners approaching a sale, buyout or succession need their numbers ready long before a buyer asks.', 'I bring an investor&rsquo;s eye from years as an analyst and portfolio manager.', 'For family offices: independent review of operating companies, deal review and board-level governance.']),
]
partner_cards = ''.join(f'<div><h3>{t}</h3><ul>' + ''.join(f'<li>{i}</li>' for i in l) + '</ul></div>' for t, l in PARTNER_GROUPS)
partners = f'''<section class="band stone"><div class="in">
  <h1>For CPAs, bankers and advisors</h1>
  <p class="lede">A senior CFO you can refer with confidence: I work alongside your client&rsquo;s accountants, never instead of them, and I keep you in the loop.</p>
  <div class="btns"><a class="btn" href="contact.html">Refer a client</a><a class="btn ghost" href="mailto:{EMAIL}">Let&rsquo;s get coffee</a></div>
</div></section>
<section class="band"><div class="in">
  <div class="sec-head"><h2>Why refer to McAtee CFO Advisory</h2><p>Your clients get CFO-level judgment without a CFO salary, and your relationship with them stays exactly where it is.</p></div>
  <div class="areas">{partner_cards}</div>
</div></section>
<section class="band ground"><div class="in">
  <div class="sec-head"><h2>How a referral works</h2></div>
  <div class="steps">
    <div><span class="n">01</span><h3>Introduce us</h3><p>An email or a call is enough. Use the form, or reach me directly at {PHONE}.</p></div>
    <div><span class="n">02</span><h3>I listen first</h3><p>A 30-minute initial review with the owner, at no cost to them or to you.</p></div>
    <div><span class="n">03</span><h3>You stay informed</h3><p>With the client&rsquo;s permission, I&rsquo;ll tell you whether and how we&rsquo;re working together.</p></div>
    <div><span class="n">04</span><h3>Work comes back to you</h3><p>Anything that needs bookkeeping, accounting, tax or legal work goes to you or the client&rsquo;s existing advisors.</p></div>
  </div>
</div></section>
{CTA}'''

SVC_BY = {d['slug']: d for d in SERVICE_PAGES}
SIT_BY = {d['slug']: d for d in SITUATIONS}
SVC_FILES = {d['slug'] + '.html' for d in SERVICE_PAGES}
SIT_FILES = {d['slug'] + '.html' for d in SITUATIONS}
lis = lambda l: ''.join(f'<li>{i}</li>' for i in l)

def sit_page(d):
    sv = SVC_BY[d['service']]
    others = ''.join(f'<a href="{o["slug"]}.html">{o["short"]}</a>' for o in SITUATIONS if o is not d)
    return f'''<section class="band stone"><div class="in">
  <p class="crumb"><a href="situations.html">Back to Situations</a></p>
  <h1>{d['q']}</h1>
  <p class="lede">{d['lede']}</p>
  <div class="btns"><a class="btn" href="contact.html">Request an initial review</a></div>
</div></section>
<section class="band"><div class="in twocol">
  <div><h2>Sound familiar?</h2><ul class="big">{lis(d['signs'])}</ul></div>
  <div><h2>What I do</h2><ul class="big">{lis(d['do'])}</ul></div>
</div>
<div class="in"><div class="callout"><b>{d['result'][0]}</b><p>{d['result'][1]}</p></div>
<p class="fine">Client names stay confidential.</p></div></section>
<section class="band ground"><div class="in twocol">
  <div><h2>Where to start</h2><p class="mute" style="margin:12px 0 18px">Most owners in this situation start with the <b style="color:var(--ink)">{sv['name']}</b>. {sv['tag']}</p><a class="btn ghost" href="{sv['slug']}.html">About the {sv['name']}</a></div>
  <div><h2>Other situations</h2><div class="chips">{others}</div></div>
</div></section>
{CTA}'''

def svc_page(d):
    steps = ''.join(f'<div><span class="n">0{i}</span><h3>{t}</h3><p>{x}</p></div>' for i, (t, x) in enumerate(d['steps'], 1))
    rel = ''.join(f'<a href="{r}.html">{SIT_BY[r]["short"]}</a>' for r in d['related'])
    return f'''<section class="band stone"><div class="in">
  <p class="crumb"><a href="services.html">Back to Services</a></p>
  <h1>{d['name']}</h1>
  <p class="lede"><b style="color:var(--accent)">{d['tag']}</b> {d['lede']}</p>
  <div class="btns"><a class="btn" href="contact.html">Request an initial review</a></div>
</div></section>
<section class="band"><div class="in twocol">
  <div><h2>What you get</h2><ul class="big">{lis(d['get'])}</ul></div>
  <div><h2>A good fit when</h2><ul class="big">{lis(d['fit'])}</ul><h3 style="margin-top:28px">How it&rsquo;s priced</h3><p class="mute" style="margin-top:6px">{d['price']}</p></div>
</div></section>
<section class="band ground"><div class="in">
  <div class="sec-head"><h2>How it works</h2></div>
  <div class="steps">{steps}</div>
</div></section>
<section class="band"><div class="in">
  <div class="callout" style="margin-top:0"><b>{d['result'][0]}</b><p>{d['result'][1]}</p></div>
  <h2 style="margin-top:44px;font-size:26px">Related situations</h2><div class="chips" style="margin-top:14px">{rel}</div>
</div></section>
{CTA}'''

sit_cards = ''.join(f'<a class="card" href="{d["slug"]}.html"><h3>{d["q"]}</h3><p>{d["lede"]}</p><span class="more">Read more</span></a>' for d in SITUATIONS)
situations = f'''<section class="band stone"><div class="in">
  <h1>Situations I help with</h1>
  <p class="lede">Most owners don&rsquo;t call looking for a CFO. They call because something specific is keeping them up at night. Here are the most common ones.</p>
</div></section>
<section class="band ground"><div class="in"><div class="cards">{sit_cards}</div></div></section>
{CTA}'''

PAGES = [
 ('index.html', 'Fractional CFO | Birmingham, AL and Remote | McAtee CFO Advisory', 'Fractional CFO for founder-led companies and family offices, based in Birmingham, Alabama and working by video anywhere. Senior CFO advice that works alongside your bookkeeper and CPA.', home),
 ('services.html', 'Fractional CFO Services | McAtee CFO Advisory, Birmingham AL', 'Financial Clarity Diagnostic, Monthly CFO Partner, and transactions and special situations, for founder-led companies and family offices.', services),
 ('approach.html', 'How we work | McAtee CFO Advisory', 'Every engagement starts by listening. How McAtee CFO Advisory works alongside your bookkeeper and CPA, with answers to common questions.', approach),
 ('about.html', 'Neal McAtee, CFA, Fractional CFO | McAtee CFO Advisory', 'Neal McAtee, CFA: former CFO, board audit chair, portfolio manager and five-time Wall Street Journal All-Star analyst.', about),
 ('partners.html', 'For CPAs, Bankers and Advisors | McAtee CFO Advisory', 'Refer clients to a senior fractional CFO who works alongside their bookkeeper and CPA, never instead of them. Birmingham, Alabama.', partners),
 ('situations.html', 'Situations | Fractional CFO, Birmingham AL | McAtee CFO Advisory', 'Cash flow, profit, lenders, partner buyouts, selling, growth, wind-downs and family offices: the situations a Birmingham fractional CFO helps owners through.', situations),
 *[(d['slug'] + '.html', d['title'], d['desc'], svc_page(d)) for d in SERVICE_PAGES],
 *[(d['slug'] + '.html', d['title'], d['desc'], sit_page(d)) for d in SITUATIONS],
 ('contact.html', 'Request an initial review | McAtee CFO Advisory', 'Request a 30-minute initial review with Neal McAtee, fractional CFO.', contact),
]

FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="4" fill="#0033a0"/><path d="M8 9v15h16" fill="none" stroke="#fff" stroke-width="3.2"/><path d="M11 20l5-5 3 3 5-6" fill="none" stroke="#fff" stroke-width="3.2" stroke-linejoin="round"/></svg>'

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for fn, t, d, b in PAGES:
        open(os.path.join(OUT, fn), 'w').write(page(fn, t, d, b))
    open(os.path.join(OUT, '404.html'), 'w').write(page('404.html', 'Page not found | McAtee CFO Advisory', 'Page not found.', '<section class="band stone"><div class="in"><h1>That page isn&rsquo;t here.</h1><p class="lede">Try the <a href="index.html">home page</a>, or <a href="contact.html">request an initial review</a>.</p></div></section>'))
    open(os.path.join(OUT, 'favicon.svg'), 'w').write(FAVICON)
    open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{DOMAIN}/{"" if fn == "index.html" else fn.replace(".html", "")}</loc></url>' for fn, *_ in PAGES) + '</urlset>\n')
    for f in ('styles.css', 'site.js', 'neal-mcatee.jpg', 'neal-mcatee-sq.jpg', 'og-image.png'):
        shutil.copy(os.path.join(HERE, f), os.path.join(OUT, f))
    print('built', sorted(os.listdir(OUT)))
