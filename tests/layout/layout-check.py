"""Layout regression checks for the editorial case study.

Run against a running dev or preview server:
    python3 tests/layout/layout-check.py [--url http://localhost:4321/work/intermodal-tracking/]

Requires Python Playwright with the system Chrome channel. Exits non-zero if any check fails.
Rules these checks enforce are documented in DESIGN_SYSTEM.md.
"""
import argparse, asyncio, json, sys
from playwright.async_api import async_playwright

WIDTHS = [1920, 1440, 1280, 1024, 768, 390]
TOL = 1.5  # px tolerance for coordinate checks (rounding and sub-pixel layout)

MEASURE = r"""() => {
  const q = (s, r = document) => r.querySelector(s);
  const qa = (s, r = document) => [...r.querySelectorAll(s)];
  const R = (e) => { if (!e) return null; const b = e.getBoundingClientRect(); return { x: b.left, r: b.right, y: b.top + scrollY, w: b.width, h: b.height }; };
  const cs = (e) => getComputedStyle(e);
  const content = q('main.case-editorial .content');
  const cc = cs(content);
  const contentBox = R(content);
  const innerLeft = contentBox.x + parseFloat(cc.paddingLeft);
  const innerRight = contentBox.r - parseFloat(cc.paddingRight);
  const prose = q('main.case-editorial .prose');
  const out = {
    vw: document.documentElement.clientWidth,
    scrollW: document.documentElement.scrollWidth,
    innerLeft, innerRight,
    contentMarginL: parseFloat(cc.marginLeft), contentMarginR: parseFloat(cc.marginRight),
    header: R(q('.site-header .site-name, .site-header a')),
    hero: R(q('.hero-head h1')),
    footer: R(q('footer.site-footer .footer-card, footer.site-footer .footer-heading, footer.site-footer')),
    footerPadL: parseFloat(cs(q('footer.site-footer')).paddingLeft),
    h1Size: cs(q('.hero-head h1')).fontSize,
    h2Size: qa('.prose > h2').map(e => cs(e).fontSize),
    h3Size: qa('.prose > h3').map(e => cs(e).fontSize),
    proseChildren: qa('.prose > *').map(e => ({ tag: e.tagName.toLowerCase(), cls: e.className, rect: R(e), ml: cs(e).marginLeft, mr: cs(e).marginRight, mt: cs(e).marginTop, mb: cs(e).marginBottom, fs: cs(e).fontSize, maxW: cs(e).maxWidth })),
    details: qa('.detail').map(d => ({
      figure: R(d.querySelector(':scope > .figure')), text: R(d.querySelector(':scope > .detail-text')),
      img: R(d.querySelector('img')), natW: d.querySelector('img') ? d.querySelector('img').naturalWidth : 0,
      natH: d.querySelector('img') ? d.querySelector('img').naturalHeight : 0,
      marker: R(d.querySelector('.detail-marker')), h3: R(d.querySelector('.detail-text h3')),
      caption: R(d.querySelector('figcaption'))
    })),
    figures: qa('.prose > .figure').map(f => ({ fig: R(f), media: R(f.querySelector('.figure-media')), img: R(f.querySelector('img')), natW: f.querySelector('img') ? f.querySelector('img').naturalWidth : 0, natH: f.querySelector('img') ? f.querySelector('img').naturalHeight : 0, cap: R(f.querySelector('figcaption')), capMt: parseFloat(cs(f.querySelector('figcaption') || f).marginTop) })),
    compare: qa('.compare-pair').map(p => ({ items: qa(':scope > .compare-item', p).map(i => ({ rect: R(i), visual: R(i.querySelector('.compare-visual')), title: R(i.querySelector('.compare-title')), label: R(i.querySelector('.compare-label')), text: R(i.querySelector('.compare-text')) })) })),
    phaseLabels: qa('.prose > .phase-label').map(l => ({ label: R(l), next: R(l.nextElementSibling), mb: parseFloat(cs(l).marginBottom) })),
    headingsH2: qa('.prose > h2').map(h => ({ rect: R(h), mt: parseFloat(cs(h).marginTop) })),
    paraLeft: qa('.prose > p').map(p => R(p).x),
    paraWidths: qa('.prose > p').map(p => R(p).w),
    gaps: qa('.prose > *').slice(1).map((e, i) => { const prev = e.previousElementSibling; const a = R(prev), b = R(e); return { prev: prev.tagName.toLowerCase() + '.' + prev.className.split(' ')[0], next: e.tagName.toLowerCase() + '.' + e.className.split(' ')[0], nextTag: e.tagName.toLowerCase(), nextCls: e.className, prevTag: prev.tagName.toLowerCase(), prevCls: prev.className, gap: b.y - (a.y + a.h), x: b.x }; }),
    headingsLeft: qa('.prose > h2, .prose > h3').map(h => R(h).x)
  };
  // Text must not overlap visuals: each detail's text block stays inside the row.
  return out;
}"""


COMPONENT = r"""() => {
  const R = (e) => { if (!e) return null; const b = e.getBoundingClientRect(); return { x: b.left, r: b.right, y: b.top + scrollY, b: b.bottom + scrollY, w: b.width, h: b.height, cx: b.left + b.width / 2, cy: b.top + scrollY + b.height / 2 }; };
  const q = (s, r = document) => r.querySelector(s);
  const qa = (s, r = document) => [...r.querySelectorAll(s)];
  const cs = (e) => getComputedStyle(e);
  const header = q('.site-header');
  const back = q('main.case-editorial .content > .back');
  const hero = q('.hero-head');
  const label = q('.hero-label');
  const h1 = q('.hero-head h1');
  const lede = q('.hero-head .lede');
  const heroFig = q('.hero-figure');
  const meta = q('dl.meta');
  const rows = qa('dl.meta .row');
  const areas = q('.areas');
  const areaItems = qa('.areas > .area');
  const proposed = qa('.prose > h3').find(h => /proposed experience/i.test(h.textContent));
  const confidential = q('.prose > .confidential');
  const h2 = qa('.prose > h2');
  const journeys = qa('.journey').map(j => {
    const track = q('.journey-track', j);
    const stops = qa(':scope > .journey-stop', track).map(s => ({ node: R(q('.journey-node', s)), icon: R(q('.journey-icon', s)), label: R(q('.journey-label', s)), stop: R(s) }));
    const links = qa(':scope > .journey-link', track).map(R);
    return { title: R(q('.journey-title', j)), track: R(track), stops, links, mode: cs(track).flexDirection };
  });
  return {
    navBottom: header ? R(header).b : null,
    back: R(back), backText: back ? back.textContent.replace(/\s+/g, ' ').trim() : null,
    logoPresent: !!q('main.case-editorial .logo-chip'),
    label: R(label), labelText: label ? label.textContent.trim() : null,
    h1: R(h1), lede: R(lede), heroFig: R(heroFig),
    metaCols: meta ? cs(meta).gridTemplateColumns.split(' ').length : 0,
    metaRect: R(meta),
    rows: rows.map(r => ({ dt: R(r.querySelector('dt')), dd: R(r.querySelector('dd')) })),
    confidential: R(confidential), confidentialText: confidential ? confidential.textContent.trim() : null,
    confidentialFs: confidential ? cs(confidential).fontSize : null,
    areas: R(areas), areaCols: areas ? cs(areas).gridTemplateColumns.split(' ').length : 0,
    areaItems: areaItems.map(a => ({ box: R(a), h3: R(q('h3', a)), p: R(q('p', a)) })),
    proposed: R(proposed), proposedFs: proposed ? cs(proposed).fontSize : null, proposedP: proposed ? R(proposed.nextElementSibling) : null,
    h2Fs: h2.map(h => cs(h).fontSize), proposedTag: proposed ? proposed.tagName : null,
    journeys,
    overflowLabels: qa('.journey-label').filter(l => l.scrollWidth > l.clientWidth + 1).length
  };
}"""


def near(a, b, tol=TOL):
    return abs(a - b) <= tol


def run(data, w, res):
    def check(name, ok, detail=''):
        res.append({'width': w, 'check': name, 'ok': bool(ok), 'detail': detail})

    cl = data['innerLeft']; cr = data['innerRight']; cw = cr - cl
    check('no horizontal overflow', data['scrollW'] <= data['vw'] + 1, f"scrollWidth {data['scrollW']} viewport {data['vw']}")
    outer_l = cl; outer_r = data['vw'] - cr
    check('outer margins balanced', near(outer_l, outer_r, 1), f"left {outer_l:.1f} right {outer_r:.1f}")
    check('content width capped at 1200px', cw <= 1200 + TOL, f"content {cw:.1f}")
    check('header aligns to content', data['header'] is None or near(data['header']['x'], cl), f"header x {data['header'] and round(data['header']['x'],1)} content {cl:.1f}")
    check('hero title aligns to content', data['hero'] is None or near(data['hero']['x'], cl), f"hero x {data['hero'] and round(data['hero']['x'],1)}")
    if data['footer']:
        check('footer content aligns to content', near(data['footer']['x'] + data['footerPadL'], cl) or near(data['footer']['x'], cl), f"footer x {data['footer']['x']:.1f} pad {data['footerPadL']}")

    for c in data['proseChildren']:
        if c['tag'] in ('h2', 'h3', 'p', 'ul', 'ol', 'figure') and c['rect']:
            if c['tag'] in ('p', 'ul', 'ol'):
                check('prose text starts on column 1', near(c['rect']['x'], cl), f"{c['tag']} x {c['rect']['x']:.1f} content {cl:.1f} ({c['cls'][:30]})")
            if c['tag'] in ('p',):
                check('paragraph is not independently centred', near(float(c['ml'][:-2]), 0, 0.5) and near(float(c['mr'][:-2]), 0, 0.5), f"ml {c['ml']} mr {c['mr']}")
                check('paragraph within reading width', c['rect']['w'] <= 760 + TOL, f"width {c['rect']['w']:.1f}")
    for x in data['headingsLeft']:
        check('heading starts on column 1', near(x, cl), f"heading x {x:.1f} content {cl:.1f}")
    for g in data['gaps']:
        if g['nextTag'] == 'p' and g['prevTag'] == 'p' and 'phase-label' not in g['nextCls'] and 'phase-label' not in g['prevCls']:
            check('paragraph to paragraph is 16px', near(g['gap'], 16, 1.5), f"gap {g['gap']:.1f}")
        if 'phase-label' in g['nextCls']:
            pass  # chapter gap checked below
        if g['nextTag'] == 'h3' and g['prevTag'] == 'p':
            check('decision heading follows text by 64px', near(g['gap'], 64, 1.5), f"gap {g['gap']:.1f}")
        if g['nextTag'] == 'figure' and g['prevTag'] == 'p':
            check('text to visual is 24px', near(g['gap'], 24, 1.5), f"gap {g['gap']:.1f}")
        if 'phase-label' in g['nextCls'] and g['prevTag'] == 'p' and 'confidential' not in g['prevCls']:
            # The first chapter follows the confidentiality note, which has its own 32px gap (DESIGN_SYSTEM.md, section 8).
            check('chapter marker follows text by 96px', near(g['gap'], 96, 2), f"gap {g['gap']:.1f}")

    # Typography tokens by breakpoint.
    desk = w >= 1024
    want_h1 = 72 if w >= 1280 else (64 if w >= 1024 else (56 if w >= 600 else 40))
    check('hero title size token', near(float(data['h1Size'][:-2]), want_h1, 0.6), f"h1 {data['h1Size']} expected {want_h1}px")
    want_h2 = 40 if w >= 1024 else (34 if w >= 600 else 30)
    for s in data['h2Size']:
        check('chapter heading size token', near(float(s[:-2]), want_h2, 0.6), f"h2 {s} expected {want_h2}px")

    # Phase label to heading: 8px.
    for pl in data['phaseLabels']:
        if pl['label'] and pl['next']:
            gap = pl['next']['y'] - (pl['label']['y'] + pl['label']['h'])
            check('marker to heading is 8px', near(gap, 8, 1.5), f"gap {gap:.1f}")

    # Figures and captions.
    for f in data['figures']:
        if f['media'] and f['fig']:
            check('figure media aligns to content', near(f['media']['x'], cl), f"figure x {f['media']['x']:.1f}")
        if f['media'] and f['cap']:
            check('caption aligns with its image', near(f['cap']['x'], f['media']['x']), f"caption {f['cap']['x']:.1f} image {f['media']['x']:.1f}")
            check('caption gap to image is 8px', near(f['cap']['y'] - (f['media']['y'] + f['media']['h']), 8, 2), f"gap {f['cap']['y'] - (f['media']['y'] + f['media']['h']):.1f}")
        if f['img'] and f['natW']:
            ratio_r = f['img']['w'] / f['img']['h']; ratio_n = f['natW'] / f['natH']
            check('figure keeps intrinsic proportions', abs(ratio_r / ratio_n - 1) < 0.01, f"rendered {ratio_r:.3f} natural {ratio_n:.3f}")

    # Interaction details: 7 / 5 columns, top aligned, caption inside image column.
    gap = 24
    col = (cw - 11 * gap) / 12
    for d in data['details']:
        if d['figure'] and d['text']:
            if w >= 1024:
                check('detail image spans 7 columns', near(d['figure']['w'], 7 * col + 6 * gap, 2), f"figure w {d['figure']['w']:.1f} expected {7*col+6*gap:.1f}")
                check('detail text spans 5 columns', near(d['text']['w'], 5 * col + 4 * gap, 2), f"text w {d['text']['w']:.1f} expected {5*col+4*gap:.1f}")
                check('detail text starts on column 8', near(d['text']['x'], cl + 7 * (col + gap), 2), f"text x {d['text']['x']:.1f}")
                check('detail image and text are top-aligned', near(d['figure']['y'], d['text']['y'], 2), f"figure y {d['figure']['y']:.1f} text y {d['text']['y']:.1f}")
            if d['caption'] and d['img']:
                check('detail caption aligns with its image', near(d['caption']['x'], d['figure']['x']), f"caption x {d['caption']['x']:.1f}")
            if d['img'] and d['natW']:
                ratio_r = d['img']['w'] / d['img']['h']; ratio_n = d['natW'] / d['natH']
                check('detail image keeps proportions', abs(ratio_r / ratio_n - 1) < 0.01, f"rendered {ratio_r:.3f} natural {ratio_n:.3f}")
            if d['marker'] and d['h3']:
                check('detail marker to heading is 8px', near(d['h3']['y'] - (d['marker']['y'] + d['marker']['h']), 8, 1.5), f"gap {d['h3']['y'] - (d['marker']['y'] + d['marker']['h']):.1f}")

    # Equal comparison: two equal columns, top-aligned, equal visual heights.
    for p in data['compare']:
        items = p['items']
        if len(items) == 2 and w >= 1024:
            a, b = items
            check('comparison columns have equal width', near(a['rect']['w'], b['rect']['w'], 1), f"{a['rect']['w']:.1f} vs {b['rect']['w']:.1f}")
            check('comparison columns start on the same line', near(a['rect']['y'], b['rect']['y'], 1), f"{a['rect']['y']:.1f} vs {b['rect']['y']:.1f}")
            check('comparison visuals have equal height', near(a['visual']['h'], b['visual']['h'], 1), f"{a['visual']['h']:.1f} vs {b['visual']['h']:.1f}")
            check('comparison titles align', near(a['title']['y'], b['title']['y'], 1), f"{a['title']['y']:.1f} vs {b['title']['y']:.1f}")
    return res


def run_components(d, w, res):
    def check(name, ok, detail=''):
        res.append({'width': w, 'check': name, 'ok': bool(ok), 'detail': detail})
    # Hero: navigation, back link, project label, title, description, image as one sequence.
    check('hero: no standalone logo', not d['logoPresent'], '')
    check('hero: back link reads All projects', d['backText'] and 'All projects' in d['backText'], d['backText'])
    check('hero: project label text', d['labelText'] and d['labelText'].upper() == 'KNIGHT-SWIFT / ENTERPRISE PRODUCT DESIGN', d['labelText'])
    if d['navBottom'] is not None and d['back']:
        g = d['back']['y'] - d['navBottom']
        check('hero: navigation to back link is 48-64px', 48 - TOL <= g <= 64 + TOL, f"gap {g:.1f}")
    if d['back'] and d['label']:
        g = d['label']['y'] - d['back']['b']
        check('hero: back link to label is 32px', near(g, 32, 2), f"gap {g:.1f}")
    if d['label'] and d['h1']:
        g = d['h1']['y'] - d['label']['b']
        check('hero: label to title is 16px', near(g, 16, 2), f"gap {g:.1f}")
    if d['h1'] and d['lede']:
        g = d['lede']['y'] - d['h1']['b']
        check('hero: title to description is 24px', near(g, 24, 2), f"gap {g:.1f}")
    if d['lede'] and d['heroFig']:
        g = d['heroFig']['y'] - d['lede']['b']
        check('hero: description to image is 32px', near(g, 32, 2), f"gap {g:.1f}")
    # Metadata: three columns, two rows, 8px label to value, 24px between rows.
    want_cols = 3 if w >= 600 else 2
    check('metadata: columns follow the grid (3, or 2 on phones)', d['metaCols'] == want_cols, f"columns {d['metaCols']}")
    ncols = d['metaCols']
    check('metadata: six fields in two rows', len(d['rows']) == 6, f"fields {len(d['rows'])}")
    for i, r in enumerate(d['rows']):
        if r['dt'] and r['dd']:
            g = r['dd']['y'] - r['dt']['b']
            check('metadata: label to value is 8px', near(g, 8, 1.5), f"field {i} gap {g:.1f}")
    if len(d['rows']) == 6 and ncols:
        first_row_bottom = max(r['dd']['b'] for r in d['rows'][:ncols] if r['dd'])
        g = d['rows'][ncols]['dt']['y'] - first_row_bottom
        check('metadata: rows are 24-32px apart', 24 - TOL <= g <= 32 + TOL, f"row gap {g:.1f}")
    check('metadata: confidentiality is one sentence', d['confidentialText'] and d['confidentialText'].count('.') == 1, d['confidentialText'])
    check('metadata: confidentiality is supporting text', d['confidentialFs'] in ('14px',), d['confidentialFs'])
    # My role: shared heading row and description row across the three columns.
    if w >= 1024:
        check('role: three columns', d['areaCols'] == 3, f"columns {d['areaCols']}")
        tops_h = [i['h3']['y'] for i in d['areaItems'] if i['h3']]
        tops_p = [i['p']['y'] for i in d['areaItems'] if i['p']]
        check('role: headings start on one line', max(tops_h) - min(tops_h) <= 1.5, f"tops {tops_h}")
        check('role: descriptions start on one line', max(tops_p) - min(tops_p) <= 1.5, f"tops {tops_p}")
        bottoms = [i['box']['b'] for i in d['areaItems'] if i['box']]
        if d['proposed'] and bottoms:
            g = d['proposed']['y'] - max(bottoms)
            check('role: proposed experience follows the tallest column by 56px', near(g, 56, 2), f"gap {g:.1f}")
    if d['proposed'] and d['h2Fs']:
        check('hierarchy: subsection heading is smaller than chapter headings', float(d['proposedFs'][:-2]) < float(d['h2Fs'][0][:-2]), f"{d['proposedFs']} vs {d['h2Fs'][0]}")
        check('hierarchy: subsection heading is 24px', d['proposedFs'] == '24px', d['proposedFs'])
    if d['proposed'] and d['proposedP']:
        g = d['proposedP']['y'] - d['proposed']['b']
        check('role: subsection heading to paragraph is 16px', near(g, 16, 2), f"gap {g:.1f}")
    # Logistics journey: shared endpoints, equal icons, clear connectors, separate labels.
    js = d['journeys']
    if len(js) == 2:
        a, b = js
        for name, j in (('straightforward', a), ('multi-stage', b)):
            stops = j['stops']
            if not stops: continue
            vertical = j['mode'] == 'column'
            icons = [s['icon'] for s in stops]
            check(f'journey {name}: icons share one size', all(near(i['w'], 40, 0.6) and near(i['h'], 40, 0.6) for i in icons), str([(round(i['w']),round(i['h'])) for i in icons]))
            for s in stops:
                if s['icon'] and s['label'] and not vertical:
                    check(f'journey {name}: icon centred above its label', near(s['icon']['cx'], s['label']['cx'], 1.5), f"icon {s['icon']['cx']:.1f} label {s['label']['cx']:.1f}")
            for k, lk in enumerate(j['links']):
                left, right = stops[k]['icon'], stops[k + 1]['icon']
                if not vertical:
                    check(f'journey {name}: connector centred on icons', near(lk['cy'], left['cy'], 1.5), f"connector {lk['cy']:.1f} icon {left['cy']:.1f}")
                    check(f'journey {name}: connector clears the icon before it (8px+)', lk['x'] - left['r'] >= 8 - 0.5, f"{lk['x'] - left['r']:.1f}")
                    check(f'journey {name}: connector clears the icon after it (8px+)', right['x'] - lk['r'] >= 8 - 0.5, f"{right['x'] - lk['r']:.1f}")
                else:
                    check(f'journey {name}: connector centred on icons (vertical)', near(lk['cx'], left['cx'], 1.5), f"connector {lk['cx']:.1f} icon {left['cx']:.1f}")
                    check(f'journey {name}: connector clears the icon above (8px+)', lk['y'] - left['b'] >= 8 - 0.5, f"{lk['y'] - left['b']:.1f}")
                    check(f'journey {name}: connector clears the icon below (8px+)', right['y'] - lk['b'] >= 8 - 0.5, f"{right['y'] - lk['b']:.1f}")
            labels = [s['label'] for s in stops if s['label']]
            for x, y in zip(labels, labels[1:]):
                if not vertical:
                    check(f'journey {name}: labels do not touch', y['x'] - x['r'] >= 8 - 0.5, f"gap {y['x'] - x['r']:.1f}")
                else:
                    check(f'journey {name}: labels do not touch (vertical)', y['y'] - x['b'] >= 8 - 0.5, f"gap {y['y'] - x['b']:.1f}")
        if w >= 1120:
            check('journey: origin centres match', near(a['stops'][0]['icon']['cx'], b['stops'][0]['icon']['cx'], 1), f"{a['stops'][0]['icon']['cx']:.1f} vs {b['stops'][0]['icon']['cx']:.1f}")
            check('journey: destination centres match', near(a['stops'][-1]['icon']['cx'], b['stops'][-1]['icon']['cx'], 1), f"{a['stops'][-1]['icon']['cx']:.1f} vs {b['stops'][-1]['icon']['cx']:.1f}")
        else:
            check('journey: stacked below 1120px keeps origin on one edge', near(a['stops'][0]['icon']['x'], b['stops'][0]['icon']['x'], 1), '')
    check('journey: no label text overflows', d['overflowLabels'] == 0, f"overflowing {d['overflowLabels']}")
    return res


async def main(url, out_path):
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
            await page.wait_for_timeout(600)
            data = await page.evaluate(MEASURE)
            run(data, w, res)
            comp = await page.evaluate(COMPONENT)
            run_components(comp, w, res)
            await page.close()
        await browser.close()
    fails = [r for r in res if not r['ok']]
    print(f"{len(res)} checks, {len(fails)} failed")
    for r in fails:
        print(f"  FAIL [{r['width']}] {r['check']}: {r['detail']}")
    if out_path:
        json.dump(res, open(out_path, 'w'), indent=1)
    return 1 if fails else 0


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--url', default='http://localhost:4321/work/intermodal-tracking/')
    ap.add_argument('--report', default='')
    a = ap.parse_args()
    sys.exit(asyncio.run(main(a.url, a.report)))
