"""Layout regression checks for the homepage.

    python3 tests/layout/homepage-check.py [--url http://localhost:4321/] [--report FILE]

Requires a running dev or preview server. Exits non-zero when a check fails.
Rules these checks enforce are in DESIGN_SYSTEM.md, section 14.
"""
import argparse, asyncio, json, sys
from playwright.async_api import async_playwright

WIDTHS = [1920, 1440, 1280, 1024, 768, 390]
TOL = 1.5

MEASURE = r"""() => {
  const q = (s, r = document) => r.querySelector(s);
  const qa = (s, r = document) => [...r.querySelectorAll(s)];
  const R = (e) => { if (!e) return null; const b = e.getBoundingClientRect(); return { x: b.left, r: b.right, y: b.top + scrollY, b: b.bottom + scrollY, w: b.width, h: b.height }; };
  const cs = (e) => getComputedStyle(e);
  const main = q('main');
  const mc = cs(main);
  const contentL = R(main).x + parseFloat(mc.paddingLeft);
  const contentR = R(main).r - parseFloat(mc.paddingRight);
  const works = qa('.works > .work').map(w => ({
    featured: w.classList.contains('work-featured'),
    box: R(w), image: R(q('.work-image img', w)), head: R(q('.work-head', w)), title: R(q('.work-title', w)),
    desc: R(q('.work-desc', w)), cta: R(q('.work-cta', w)), aspect: (() => { const i = q('.work-image img', w); return i && i.naturalWidth ? i.naturalWidth / i.naturalHeight : 0; })(),
    renderedAspect: (() => { const i = q('.work-image img', w); const b = i.getBoundingClientRect(); return b.width / b.height; })()
  }));
  const footerCard = q('.footer-card');
  return {
    vw: document.documentElement.clientWidth, scrollW: document.documentElement.scrollWidth,
    contentL, contentR, mainPadL: parseFloat(mc.paddingLeft),
    name: R(q('.site-name')), nameH: q('.site-name') ? q('.site-name').getBoundingClientRect().height : null, nav: R(q('.header-nav')),
    taglines: qa('.site-tagline').length,
    h1Count: qa('h1').length,
    headline: R(q('.headline')), headlineFs: q('.headline') ? cs(q('.headline')).fontSize : null,
    headlineLines: (() => { const h = q('.headline'); if (!h) return null; const r = document.createRange(); r.selectNodeContents(h); return new Set([...r.getClientRects()].map(x => Math.round(x.top))).size; })(),
    intro: R(q('.intro')), introFs: q('.intro p') ? cs(q('.intro p')).fontSize : null,
    location: R(q('.intro .location')), locationFs: q('.intro .location') ? cs(q('.intro .location')).fontSize : null,
    locationColor: q('.intro .location') ? cs(q('.intro .location')).color : null,
    footerHeading: R(q('.footer-heading')), footerCard: R(footerCard),
    works, worksBox: R(q('.works'))
  };
}"""

def near(a, b, tol=TOL):
    return abs(a - b) <= tol

def run(d, w, res):
    def check(name, ok, detail=''):
        res.append({'width': w, 'check': name, 'ok': bool(ok), 'detail': detail})
    L, Rr = d['contentL'], d['contentR']; cw = Rr - L
    check('no horizontal overflow', d['scrollW'] <= d['vw'] + 1, f"scrollWidth {d['scrollW']} viewport {d['vw']}")
    check('header name stays on one line', d['nameH'] is not None and d['nameH'] < 40, f"name height {d['nameH']}")
    for i, x in enumerate(d['works']):
        if x['box']:
            check('project card stays inside the content edge', x['box']['r'] <= Rr + 1 and x['box']['x'] >= L - 1, f"card {i} {x['box']['x']:.1f}-{x['box']['r']:.1f} content {L:.1f}-{Rr:.1f}")
    check('outer margins balanced', near(L, d['vw'] - Rr, 1), f"left {L:.1f} right {d['vw'] - Rr:.1f}")
    check('content width capped at 1200px', cw <= 1200 + TOL, f"content {cw:.1f}")
    check('no tagline in the header', d['taglines'] == 0, f"taglines {d['taglines']}")
    check('one h1 on the page', d['h1Count'] == 1, f"h1 count {d['h1Count']}")
    check('header name aligns to content', near(d['name']['x'], L), f"name {d['name']['x']:.1f} content {L:.1f}")
    check('header nav aligns to content right edge', near(d['nav']['r'], Rr), f"nav right {d['nav']['r']:.1f} content {Rr:.1f}")
    check('footer heading aligns to content', near(d['footerHeading']['x'], L), f"footer {d['footerHeading']['x']:.1f}")
    check('headline aligns to content', near(d['headline']['x'], L), f"headline {d['headline']['x']:.1f}")
    if w >= 901:
        check('hero: headline takes the majority of the width', d['headline']['w'] >= 0.55 * cw - 1, f"headline {d['headline']['w']:.0f} of {cw:.0f}")
        check('hero: headline sets in two lines', d['headlineLines'] == 2, f"{d['headlineLines']} lines")
        check('hero: intro sits in the right-hand columns', d['intro']['x'] > d['headline']['r'], f"intro x {d['intro']['x']:.1f} headline right {d['headline']['r']:.1f}")
    check('hero: location is subordinate to the intro', float(d['locationFs'][:-2]) < float(d['introFs'][:-2]), f"{d['locationFs']} vs {d['introFs']}")
    check('hero: location is set in muted text', d['locationColor'] != d['introFs'] and d['locationColor'] is not None, d['locationColor'])
    works = d['works']
    feat = [x for x in works if x['featured']]
    if feat and w >= 701:
        check('featured project spans the full content width', near(feat[0]['box']['w'], cw, 1), f"{feat[0]['box']['w']:.1f} of {cw:.1f}")
    rows = {}
    if w >= 701:
        for x in works:
            if x['featured']: continue
            rows.setdefault(round(x['box']['y']), []).append(x)
        for top, row in rows.items():
            if len(row) == 2:
                a, b = row
                check('paired cards: gap is 32px', near(b['box']['x'] - a['box']['r'], 32, 1.5), f"gap {b['box']['x'] - a['box']['r']:.1f}")
                check('paired cards: image tops align', near(a['image']['y'], b['image']['y'], 1), f"{a['image']['y']:.1f} vs {b['image']['y']:.1f}")
                check('paired cards: image heights match', near(a['image']['h'], b['image']['h'], 1), f"{a['image']['h']:.1f} vs {b['image']['h']:.1f}")
                check('paired cards: descriptions start on one line', near(a['desc']['y'], b['desc']['y'], 1), f"{a['desc']['y']:.1f} vs {b['desc']['y']:.1f}")
                check('paired cards: titles start on one line', near(a['title']['y'], b['title']['y'], 1), f"{a['title']['y']:.1f} vs {b['title']['y']:.1f}")
    for x in works:
        if not x['image']: continue
        check('image to company line is 24px', near(x['head']['y'] - x['image']['b'], 24, 1.5), f"gap {x['head']['y'] - x['image']['b']:.1f}")
        check('title to description is 8px', near(x['desc']['y'] - x['title']['b'], 8, 1.5), f"gap {x['desc']['y'] - x['title']['b']:.1f}")
        if x['featured']:
            check('featured image keeps its own proportions', x['aspect'] and abs(x['renderedAspect'] / x['aspect'] - 1) < 0.01, f"rendered {x['renderedAspect']:.3f} natural {x['aspect']:.3f}")
        elif w >= 701:
            check('cover shows in the 16:10 frame', abs(x['image']['w'] / x['image']['h'] - 1.6) < 0.01, f"ratio {x['image']['w'] / x['image']['h']:.3f}")
    if w >= 701 and len(rows) >= 2:
        row_keys = sorted(rows)
        first_bottom = max(x['cta']['b'] for x in rows[row_keys[0]])
        second_top = min(x['image']['y'] for x in rows[row_keys[1]])
        check('64px between project rows', near(second_top - first_bottom, 64, 3), f"gap {second_top - first_bottom:.1f}")
    return res

async def main(url, report):
    res = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="chrome", headless=True)
        for w in WIDTHS:
            page = await browser.new_page(viewport={"width": w, "height": 900})
            await page.goto(url, wait_until="networkidle")
            await page.evaluate("document.querySelectorAll('img').forEach(i => i.loading = 'eager')")
            h = await page.evaluate("document.documentElement.scrollHeight")
            for y in range(0, h, 600):
                await page.evaluate(f"window.scrollTo(0,{y})"); await page.wait_for_timeout(40)
            await page.wait_for_function("[...document.images].every(i => i.complete)", timeout=60000)
            await page.wait_for_timeout(300)
            data = await page.evaluate(MEASURE)
            run(data, w, res)
            await page.close()
        await browser.close()
    fails = [r for r in res if not r['ok']]
    print(f"{len(res)} checks, {len(fails)} failed")
    for r in fails:
        print(f"  FAIL [{r['width']}] {r['check']}: {r['detail']}")
    if report:
        json.dump(res, open(report, 'w'), indent=1)
    return 1 if fails else 0

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--url', default='http://localhost:4321/')
    ap.add_argument('--report', default='')
    a = ap.parse_args()
    sys.exit(asyncio.run(main(a.url, a.report)))
