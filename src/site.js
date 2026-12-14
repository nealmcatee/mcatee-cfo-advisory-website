/* McAtee CFO Advisory site script: hero chart and review-request form. */
{
// ---- Settings to fill in before launch ----
const TURNSTILE_SITE_KEY = '0x4AAAAAAGvkZtInxpwWAbOj';   // from Cloudflare > Turnstile (public key)
const BOOKING_URL = 'https://calendar.app.google/Nnd1B5ncs6eAFMmw8';          // Google Calendar appointment schedule link
// -------------------------------------------

// Hero chart: revenue rising while profit slips
const s = document.getElementById('chart');
if (s) {
  const draw = () => {
    const W = s.clientWidth, H = s.clientHeight; if (!W || !H) return;
    const narrow = W < 460;
    const L = 24, R = narrow ? 24 : 120, T = 34, B = 30, w = W - L - R, h = H - T - B, n = 14;
    const rev = [...Array(n)].map((_, i) => 0.26 + 0.6 * (i / (n - 1)) ** 1.1);
    const pro = [...Array(n)].map((_, i) => 0.22 + 0.06 * Math.sin(i / 2) - 0.15 * Math.max(0, (i - 5) / (n - 6)));
    const x = i => L + w * i / (n - 1), y = v => T + h * (1 - v);
    const path = a => a.map((v, i) => (i ? 'L' : 'M') + x(i).toFixed(1) + ' ' + y(v).toFixed(1)).join(' ');
    const area = rev.map((v, i) => (i ? 'L' : 'M') + x(i) + ' ' + y(v)).join(' ') + ' ' +
      pro.map((_, i) => 'L' + x(n - 1 - i) + ' ' + y(pro[n - 1 - i])).join(' ') + 'Z';
    const lx = x(n - 1), gap = (y(rev[n - 1]) + y(pro[n - 1])) / 2;
    const grid = [0.25, 0.5, 0.75].map(v => `<line x1="${L}" x2="${L + w}" y1="${y(v)}" y2="${y(v)}" stroke="var(--rule)" stroke-dasharray="2 6"/>`).join('');
    s.innerHTML = `${grid}
      <line x1="${L}" x2="${L + w}" y1="${T + h}" y2="${T + h}" stroke="var(--rule)" stroke-width="1.5"/>
      <path d="${area}" fill="var(--brick)" opacity=".12"/>
      <path d="${path(rev)}" fill="none" stroke="var(--ink)" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="${path(pro)}" fill="none" stroke="var(--brick)" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="${lx}" cy="${y(rev[n - 1])}" r="5" fill="var(--ink)"/>
      <circle cx="${lx}" cy="${y(pro[n - 1])}" r="5" fill="var(--brick)"/>
      ${narrow ? `<text x="${L}" y="${T - 12}" fill="var(--ink)">Revenue</text><text x="${L + 80}" y="${T - 12}" fill="var(--brick)">Profit</text>` :
      `<text x="${lx + 12}" y="${y(rev[n - 1]) + 5}" fill="var(--ink)" class="cap">Revenue</text>
       <text x="${lx + 12}" y="${y(pro[n - 1]) + 5}" fill="var(--brick)" class="cap">Profit</text>
       <text x="${lx + 12}" y="${gap + 9}" fill="var(--ink)" style="font-weight:800;font-size:26px">Why?</text>`}`;
  };
  const chartObs = new ResizeObserver(draw); chartObs.observe(s);
}

// Review-request form
const f = document.getElementById('review');
if (f) {
  const st = document.getElementById('status'), done = document.getElementById('done');
  const live = location.protocol === 'https:' && /mcateecfoadvisory\.com$/i.test(location.hostname);
  if (live && TURNSTILE_SITE_KEY) {
    const box = document.getElementById('ts');
    box.className = 'cf-turnstile full'; box.dataset.sitekey = TURNSTILE_SITE_KEY;
    const sc = document.createElement('script');
    sc.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js'; sc.async = true; sc.defer = true;
    document.head.appendChild(sc);
  }
  const showDone = () => {
    f.style.display = 'none'; done.style.display = 'block';
    const b = document.getElementById('book');
    if (BOOKING_URL) b.href = BOOKING_URL;
    else { b.href = 'mailto:neal@McAteeCFOAdvisory.com?subject=Initial%20review'; b.textContent = 'Email Neal to pick a time'; b.removeAttribute('target'); }
    done.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
  };
  f.addEventListener('submit', async e => {
    e.preventDefault();
    st.className = 'status'; st.textContent = '';
    if (!f.reportValidity()) return;
    const data = Object.fromEntries(new FormData(f));
    if (!live) { showDone(); return; }   // preview: no server to send to
    if (TURNSTILE_SITE_KEY && !data['cf-turnstile-response']) {
      st.className = 'status err'; st.textContent = 'Please complete the security check above.'; return;
    }
    const btn = f.querySelector('button[type=submit]');
    btn.disabled = true; st.textContent = 'Sending...';
    try {
      const r = await fetch('/api/request', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(data) });
      const j = await r.json().catch(() => ({}));
      if (!r.ok || !j.ok) throw new Error(j.error || (r.ok ? 'failed' : 'HTTP ' + r.status));
      showDone();
    } catch (err) {
      st.className = 'status err';
      st.textContent = 'That did not go through. Please try again, or email neal@McAteeCFOAdvisory.com.' + (err && err.message && err.message !== 'failed' ? ' (' + err.message + ')' : '');
      if (window.turnstile) window.turnstile.reset();
    } finally { btn.disabled = false; }
  });
}
}
