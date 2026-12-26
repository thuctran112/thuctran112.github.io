"""Keyboard and focus checks for the enlarged image view.

    python3 tests/layout/enlarge-check.py [--url URL]

For every image trigger: Enter opens its dialog, Escape closes it, and focus returns to the trigger.
"""
import argparse, asyncio, sys
from playwright.async_api import async_playwright

async def main(url):
    fails, total = [], 0
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome", headless=True)
        pg = await b.new_page(viewport={"width": 1440, "height": 900})
        await pg.goto(url, wait_until="networkidle")
        triggers = await pg.evaluate("[...document.querySelectorAll('[data-enlarge]')].map((e,i)=> (e.setAttribute('data-qa', String(i)), e.dataset.enlarge))")
        for i, dlg_id in enumerate(triggers):
            total += 1
            sel = f'[data-qa="{i}"]'
            await pg.focus(sel)
            await pg.keyboard.press('Enter')
            opened = await pg.evaluate(f"document.getElementById('{dlg_id}').open")
            await pg.keyboard.press('Escape')
            closed = not await pg.evaluate(f"document.getElementById('{dlg_id}').open")
            restored = await pg.evaluate(f"document.activeElement && document.activeElement.getAttribute('data-qa') === '{i}'")
            if not (opened and closed and restored):
                fails.append(f"{dlg_id}: opened={opened} closed={closed} focus-restored={restored}")
        await b.close()
    print(f"{total} enlarge triggers checked, {len(fails)} failed")
    for f in fails: print('  FAIL', f)
    return 1 if fails else 0

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--url', default='http://localhost:4321/work/intermodal-tracking/')
    sys.exit(asyncio.run(main(ap.parse_args().url)))
