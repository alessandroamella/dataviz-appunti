// Runs the chart code that Claude writes and turns it into a picture.
// The code runs in a Web Worker made for this one chart: it can't touch the page or the student's data, and it is stopped after 12 seconds.
// Inside, it has d3 and chart(spec) for Vega-Lite. It returns an SVG string, which the page only ever shows as an <img>.
window.sketch = (() => {
  const LIMIT = 400000, SECONDS = 12;
  let libs = null;
  const load = () => libs ||= fetch('draw-libs.js').then(r => { if (!r.ok) throw 0; return r.text(); }).catch(() => { libs = null; throw Error('The drawing library did not load.'); });

  const SETUP = `
for (const n of ['fetch', 'XMLHttpRequest', 'WebSocket', 'EventSource', 'importScripts', 'indexedDB', 'caches', 'Worker', 'BroadcastChannel']) try { Object.defineProperty(self, n, {value: undefined}); } catch {}
const FONT = 'system-ui, -apple-system, "Segoe UI", Roboto, sans-serif', INK = '#10222c', SOFT = '#506570', COLORS = ['#0a80ad', '#d9540b', '#8a63c7', '#6b7a1f', '#c23b7a', '#7d8e96'];
const STYLE = {font: FONT, background: '#ffffff', padding: 12, view: {stroke: null, continuousWidth: 420, continuousHeight: 260, discreteWidth: {step: 44}}, range: {category: COLORS},
  mark: {color: COLORS[0]}, title: {anchor: 'start', color: INK, fontSize: 15, fontWeight: 700, offset: 10, subtitleColor: SOFT, subtitleFontSize: 12.5},
  axis: {labelColor: SOFT, titleColor: SOFT, labelFontSize: 12, titleFontSize: 12.5, titleFontWeight: 500, gridColor: '#e6ecee', domainColor: SOFT, tickColor: SOFT, labelLimit: 200}, axisX: {labelAngle: 0},
  legend: {labelColor: INK, titleColor: SOFT, labelFontSize: 12, titleFontSize: 12.5, titleFontWeight: 500}, header: {labelColor: INK, titleColor: SOFT, labelFontSize: 13, labelFontWeight: 600}, text: {color: INK, fontSize: 12.5}, line: {strokeWidth: 2.5}, point: {filled: true, size: 55}, bar: {}};
async function chart(spec) {
  const mix = (a, b) => { const o = {...a}; for (const k in b) o[k] = b[k] && typeof b[k] === 'object' && !Array.isArray(b[k]) && a[k] && typeof a[k] === 'object' ? mix(a[k], b[k]) : b[k]; return o; };
  const quiet = {level() { return this; }, error(...x) { throw Error(x.join(' ')); }, warn() { return this; }, info() { return this; }, debug() { return this; }};
  const vg = vegaLite.compile({...spec, config: mix(STYLE, spec.config || {})}, {logger: quiet}).spec;
  return new vega.View(vega.parse(vg, null, {ast: true}), {renderer: 'none', expr: vega.expressionInterpreter, logger: vega.logger(vega.Error)}).toSVG();
}
`;
  const run = async (code, signal) => {
    const url = URL.createObjectURL(new Blob([await load(), SETUP, `(async () => {\n${code}\n})().then(async r => { r = await r; if (r && typeof r.node === 'function') r = ''; self.postMessage({svg: String(r ?? '')}); }, e => self.postMessage({error: String(e && e.message || e)}));`], {type: 'text/javascript'}));
    let w, t;
    try {
      return await new Promise((ok, no) => {
        w = new Worker(url);
        w.onmessage = e => e.data.error ? no(Error(e.data.error)) : ok(e.data.svg);
        w.onerror = e => { e.preventDefault(); no(Error(e.message || 'The code could not be started.')); };
        t = setTimeout(() => no(Error(`The code took longer than ${SECONDS} seconds. Use less data.`)), SECONDS * 1000);
        signal?.addEventListener('abort', () => no(Error('Stopped.')));
      });
    } finally { clearTimeout(t); w?.terminate(); URL.revokeObjectURL(url); }
  };

  // Labels that collide or stick out are the usual flaw of generated charts, so Claude is told about them.
  const purify = () => window.DOMPurify || new Promise(ok => { const s = document.createElement('script'); s.src = 'https://cdn.jsdelivr.net/npm/dompurify@3.5.0/dist/purify.min.js'; s.onload = () => ok(window.DOMPurify); s.onerror = () => ok(null); document.head.append(s); });
  async function flaws(svg, w, h) {
    const P = await purify(); if (!P) return [];
    const box = document.createElement('div'); box.style.cssText = 'position:fixed;left:0;top:0;width:0;height:0;overflow:hidden;visibility:hidden;contain:strict';
    const sh = box.attachShadow({mode: 'closed'}); sh.innerHTML = P.sanitize(svg, {USE_PROFILES: {svg: true, svgFilters: true}}); document.body.append(box);
    try {
      const root = sh.querySelector('svg'); if (!root) return [];
      root.setAttribute('width', w); root.setAttribute('height', h);
      const o = root.getBoundingClientRect(), out = [], hit = [];
      const T = [...root.querySelectorAll('text')].filter(t => t.textContent.trim() && getComputedStyle(t).opacity !== '0').slice(0, 300).map(t => ({s: t.textContent.trim().slice(0, 30), r: t.getBoundingClientRect(), a: /rotate/.test(t.getAttribute('transform') || '')}));
      for (const t of T) if (t.r.left < o.left - 2 || t.r.top < o.top - 2 || t.r.right > o.right + 2 || t.r.bottom > o.bottom + 2) out.push(t.s);
      T.forEach((a, i) => T.slice(i + 1).forEach(b => { if (a.a || b.a) return; const x = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left), y = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top); if (x > 3 && y > 4) hit.push(`"${a.s}" and "${b.s}"`); }));
      return [...(out.length ? [`Text is cut off at the edge: ${out.slice(0, 5).map(s => `"${s}"`).join(', ')}.`] : []), ...(hit.length ? [`Text overlaps: ${hit.slice(0, 5).join('; ')}.`] : [])];
    } finally { box.remove(); }
  }

  return async (code, signal) => {
    let svg = (await run(code, signal)).trim();
    svg = svg.slice(Math.max(0, svg.indexOf('<svg')));
    if (!svg.startsWith('<svg')) throw Error('The code did not return an SVG string. End it with: return chart({...}) or return `<svg …>…</svg>`.');
    if (svg.length > LIMIT) throw Error('The picture is too big. Use fewer marks, at most about 1500.');
    if (!/^<svg[^>]*\sxmlns=/.test(svg)) svg = svg.replace('<svg', '<svg xmlns="http://www.w3.org/2000/svg"');
    const doc = new DOMParser().parseFromString(svg, 'image/svg+xml'), bad = doc.querySelector('parsererror');
    if (bad) throw Error('The SVG is not valid XML: ' + bad.textContent.replace(/\s+/g, ' ').slice(0, 200));
    if (!doc.querySelector('path,rect,circle,ellipse,line,polyline,polygon')) throw Error('The picture is empty. Check the data and the scales.');
    if (/\b(NaN|undefined|Infinity)\b/.test(svg.replace(/>[^<]*</g, '><'))) throw Error('Some coordinates are NaN or undefined. Check the data and the scales.');
    const e = doc.documentElement, vb = (e.getAttribute('viewBox') || '').trim().split(/[\s,]+/).map(Number);
    const w = parseFloat(e.getAttribute('width')) || vb[2], h = parseFloat(e.getAttribute('height')) || vb[3];
    if (!(w > 40 && h > 40)) throw Error('Give the svg a width, a height and a viewBox.');
    if (vb.length !== 4) e.setAttribute('viewBox', `0 0 ${w} ${h}`);
    e.setAttribute('width', w); e.setAttribute('height', h);
    svg = new XMLSerializer().serializeToString(e);
    return {svg, size: [Math.round(w), Math.round(h)], flaws: await flaws(svg, w, h).catch(() => [])};
  };
})();
