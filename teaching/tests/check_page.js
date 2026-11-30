// Headless checks for teaching/index.html. Run: node teaching/tests/check_page.js
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
  const errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(__dirname, '..', 'index.html'));
  await page.waitForTimeout(500);
  const r = await page.evaluate(() => {
    const D = window.DomainLab; D.setRunning(false);
    const out = {};
    // 1. Energy change rules vs brute force, both modes, several temperatures.
    function checkMode(mode) {
      D.setMode(mode); D.sim.L = 16; D.quench(12345); D.setTemperature(0.7);
      const s = D.sim.spins, L = 16; let bad = 0, checked = 0;
      for (let trial = 0; trial < 4000; trial++) {
        const i = (D.rand() * L * L) | 0;
        const before = D.totalEnergy(s, L);
        if (mode === 'magnet') {
          const pred = 2 * s[i] * (s[D.sim.up[i]] + s[D.sim.dn[i]] + s[D.sim.lf[i]] + s[D.sim.rt[i]]);
          s[i] = -s[i]; const after = D.totalEnergy(s, L); s[i] = -s[i];
          if (after - before !== pred) bad++; checked++;
        } else {
          const nb = [D.sim.up[i], D.sim.dn[i], D.sim.lf[i], D.sim.rt[i]];
          const j = nb[(D.rand() * 4) | 0];
          if (s[i] === s[j]) continue;
          const hi = s[D.sim.up[i]] + s[D.sim.dn[i]] + s[D.sim.lf[i]] + s[D.sim.rt[i]];
          const hj = s[D.sim.up[j]] + s[D.sim.dn[j]] + s[D.sim.lf[j]] + s[D.sim.rt[j]];
          const pred = 2 * (s[i] * hi + s[j] * hj) + 4;
          let t = s[i]; s[i] = s[j]; s[j] = t;
          const after = D.totalEnergy(s, L);
          t = s[i]; s[i] = s[j]; s[j] = t;
          if (after - before !== pred) bad++; checked++;
        }
        D.sweep(); // move to new configurations
      }
      return { bad, checked };
    }
    out.magnetDE = checkMode('magnet');
    out.alloyDE = checkMode('alloy');
    // 2. Alloy conserves atom count exactly; bath entropy equals -dE/T.
    D.setMode('alloy'); D.sim.c = 0.3; D.sim.L = 64; D.quench(7); D.setTemperature(0.6);
    const sum = a => a.reduce((x, y) => x + y, 0);
    const m0 = sum(D.sim.spins), E0 = D.totalEnergy(D.sim.spins, 64);
    for (let n = 0; n < 300; n++) D.sweep();
    const E1 = D.totalEnergy(D.sim.spins, 64);
    out.conserved = sum(D.sim.spins) === m0;
    out.expectedUp = Math.round(0.3 * 4096); out.actualUp = (m0 + 4096) / 2;
    out.bathErr = Math.abs(D.sim.bath - (-(E1 - E0) / (0.6 * D.TC) / 4096));
    // 3. Energy-from-wall-count identity.
    const B = D.countBroken(D.sim.spins, 64);
    out.wallIdentity = (-2 * 4096 + 2 * B) === E1;
    // 4. Boltzmann factor: measured vs predicted acceptance for dE=4 in the magnet.
    D.setMode('magnet'); D.sim.L = 64; D.quench(99); D.setTemperature(0.8);
    for (let n = 0; n < 400; n++) D.sweep();
    const T = 0.8 * D.TC;
    out.acc4 = { measured: D.sim.oks[28] / D.sim.tries[28], predicted: Math.exp(-4 / T), tries: D.sim.tries[28] };
    // 5. Coarsening a uniform block and a stripe.
    const L = 16, a = new Int8Array(L * L);
    for (let y = 0; y < L; y++) for (let x = 0; x < L; x++) a[y * L + x] = x < 8 ? 1 : -1;
    const mean = new Float32Array(16), bin = new Int8Array(16);
    D.coarsen(a, L, 4, mean, bin);
    out.coarsenStripe = Array.from(bin).join(',');
    // 6. Slope of a pure power law.
    const ts = [], ls = []; for (let t = 1; t < 5000; t = Math.ceil(t * 1.06) + 0) { ts.push(t); ls.push(3 * Math.pow(t, 0.5)); }
    out.slope = D.slope(ts, ls);
    return out;
  });
  console.log(JSON.stringify(r, null, 1));
  // Live run: magnet growth exponent and alloy exponent from the real UI loop.
  await page.evaluate(() => { const D = window.DomainLab; D.setMode('magnet'); D.sim.L = 96; D.sim.ratio = 0.6; D.setRunning(true); D.restart(); });
  await page.waitForTimeout(4000);
  const live = await page.evaluate(() => { const D = window.DomainLab; const h = D.history(); return { t: D.sim.t, n: D.slope(h.t, h.lTrue, D.sim.L/6), tiles: document.getElementById('oN').textContent, px: document.getElementById('oPx').textContent }; });
  console.log('magnet live', JSON.stringify(live));
  await page.screenshot({ path: process.argv[2] || '/tmp/teach_magnet.png', fullPage: false });
  await page.evaluate(() => document.querySelector('button[data-setup="alloy,0.6,0.5,1"]').click());
  await page.waitForTimeout(40000);
  const liveA = await page.evaluate(() => { const D = window.DomainLab; const h = D.history(); return { t: D.sim.t, n: D.slope(h.t, h.lTrue, D.sim.L/6), l: h.lTrue[h.lTrue.length-1], ncam4: D.slope(h.t, h.cam[4], D.sim.L/6) }; });
  console.log('alloy live', JSON.stringify(liveA));
  await page.screenshot({ path: (process.argv[3] || '/tmp/teach_alloy.png'), fullPage: true });
  const mob = await browser.newPage({ viewport: { width: 390, height: 844 } });
  await mob.goto('file://' + path.resolve(__dirname, '..', 'index.html'));
  await mob.waitForTimeout(1500);
  const overflow = await mob.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  console.log('mobile horizontal overflow px', overflow);
  await mob.screenshot({ path: process.argv[4] || '/tmp/teach_mobile.png', fullPage: true });
  console.log('errors', JSON.stringify(errors));
  await browser.close();
})();
