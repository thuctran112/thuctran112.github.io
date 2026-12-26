"""Full-page layout captures at each width, with and without a temporary 12-column guide overlay.

    python3 tests/layout/qa-screenshots.py [--out DIR] [--url URL]

The guide is injected into the live page for the capture only and is removed afterwards.
Nothing is written to the source files.
"""
import argparse, asyncio, os
from playwright.async_api import async_playwright

WIDTHS = [1920, 1440, 1280, 1024, 768, 390]

GUIDE_ON = r"""() => {
  const c = document.querySelector('main.case-editorial .content');
  c.style.position = 'relative';
  const cs = getComputedStyle(c);
  const g = document.createElement('div');
  g.id = 'qa-grid';
  g.style.cssText = `position:absolute;top:0;bottom:0;left:${cs.paddingLeft};right:${cs.paddingRight};display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:24px;pointer-events:none;z-index:9999;`;
  for (let i = 0; i < 12; i++) { const d = document.createElement('div'); d.style.cssText = 'background:rgba(220,40,40,.10);border-left:1px solid rgba(220,40,40,.35);border-right:1px solid rgba(220,40,40,.35);'; g.appendChild(d); }
  c.appendChild(g);
}"""
GUIDE_OFF = r"""() => { const g = document.getElementById('qa-grid'); if (g) g.remove(); const c = document.querySelector('main.case-editorial .content'); c.style.position = ''; }"""

async def main(url, out):
    os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome", headless=True)
        for w in WIDTHS:
            page = await b.new_page(viewport={"width": w, "height": 900}, device_scale_factor=2 if w <= 768 else 1)
            await page.goto(url, wait_until="networkidle")
            await page.evaluate("document.querySelectorAll('img').forEach(i => i.loading = 'eager')")
            h = await page.evaluate("document.documentElement.scrollHeight")
            for y in range(0, h, 600):
                await page.evaluate(f"window.scrollTo(0,{y})"); await page.wait_for_timeout(40)
            await page.wait_for_timeout(600)
            await page.evaluate("window.scrollTo(0,0)"); await page.wait_for_timeout(300)
            await page.screenshot(path=f"{out}/{w}-plain.png", full_page=True)
            await page.evaluate(GUIDE_ON); await page.wait_for_timeout(200)
            await page.screenshot(path=f"{out}/{w}-grid.png", full_page=True)
            await page.evaluate(GUIDE_OFF)
            print('captured', w)
            await page.close()
        await b.close()

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default=os.path.expanduser('~/Desktop/swift-layout-qa'))
    ap.add_argument('--url', default='http://localhost:4321/work/intermodal-tracking/')
    a = ap.parse_args()
    asyncio.run(main(a.url, a.out))
