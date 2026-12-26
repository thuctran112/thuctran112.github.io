"""Captures of the four component sections the component review covers, at one viewport width.

    python3 tests/layout/component-captures.py --out DIR [--width 1440] [--url URL]

Sections: hero, project metadata, my role and the proposed experience, logistics journey (the journey panel).
Each section is clipped from a full-page capture between its live element boxes.
"""
import argparse, asyncio, os
from playwright.async_api import async_playwright

BOUNDS = r"""() => {
  const top = (s) => { const e = document.querySelector(s); return e ? e.getBoundingClientRect().top + scrollY : null; };
  const bot = (s) => { const e = document.querySelector(s); return e ? e.getBoundingClientRect().bottom + scrollY : null; };
  const role = [...document.querySelectorAll('.prose > h2')].find(h => h.textContent.trim() === 'My role');
  const proposed = [...document.querySelectorAll('.prose > h2, .prose > h3')].find(h => /proposed/i.test(h.textContent));
  const roleTop = role.getBoundingClientRect().top + scrollY;
  const phase = role.previousElementSibling.getBoundingClientRect().top + scrollY;
  return {
    hero: [top('.back'), top('.hero-figure')],
    meta: [top('dl.meta') ?? top('.meta'), (() => { const c = document.querySelector('.prose > .confidential'); return c ? c.getBoundingClientRect().bottom + scrollY + 40 : roleTop; })()],
    role: [phase - 8, proposed ? proposed.getBoundingClientRect().bottom + scrollY + 24 : bot('.areas')],
    logistics: [top('.journey-panel') - 60, bot('.journey-panel') + 24],
  };
}"""

SECTIONS = ['hero', 'meta', 'role', 'logistics']

async def main(url, out, width):
    os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome", headless=True)
        pg = await b.new_page(viewport={"width": width, "height": 900})
        await pg.goto(url, wait_until="networkidle")
        await pg.evaluate("document.querySelectorAll('img').forEach(i => i.loading = 'eager')")
        h = await pg.evaluate("document.documentElement.scrollHeight")
        for y in range(0, h, 500):
            await pg.evaluate(f"window.scrollTo(0,{y})"); await pg.wait_for_timeout(40)
        await pg.wait_for_function("[...document.images].every(i => i.complete)", timeout=60000)
        await pg.wait_for_timeout(400)
        bounds = await pg.evaluate(BOUNDS)
        await pg.evaluate("window.scrollTo(0,0)"); await pg.wait_for_timeout(200)
        for name in SECTIONS:
            y0, y1 = bounds[name]
            await pg.screenshot(path=f"{out}/{name}-{width}.png", full_page=True,
                                clip={"x": 0, "y": max(0, y0), "width": width, "height": max(10, y1 - y0)})
            print('captured', name, round(y0), round(y1))
        await b.close()

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--width', type=int, default=1440)
    ap.add_argument('--url', default='http://localhost:4321/work/intermodal-tracking/')
    a = ap.parse_args()
    asyncio.run(main(a.url, a.out, a.width))
