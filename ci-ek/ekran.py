"""Live 1.0.1 code (eski/index.html): first adoption, cat step, 1179 px wide."""
import sys, pathlib
from playwright.sync_api import sync_playwright
out=pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome')
    for name,url in (('1.0.1','eski/index.html'),('1.1','index.html')):
        c=b.new_context(viewport={'width':393,'height':852},device_scale_factor=3,is_mobile=True,has_touch=True,locale='tr-TR'); g=c.new_page(); g.goto(pathlib.Path(url).resolve().as_uri()); g.wait_for_timeout(500)
        g.click('#bStart'); g.wait_for_timeout(600)
        for _ in range(80):
            if g.evaluate("()=>document.getElementById('mAdopt').classList.contains('open')"): break
            if g.evaluate("()=>document.getElementById('choices').children.length>0"): g.click('#choices button')
            else: g.evaluate("()=>document.getElementById('talk').click()")
            g.wait_for_timeout(200)
        g.wait_for_timeout(500); g.screenshot(path=str(out/f'barinak-tur-secimi-{name}.png'))
        g.click('#adBody [data-kind="cat"]'); g.wait_for_timeout(600); g.screenshot(path=str(out/f'barinak-kedi-{name}.png'))
        g.click('#adBody [data-ad="back"]'); g.wait_for_timeout(300); g.click('#adBody [data-kind="dog"]'); g.wait_for_timeout(600); g.screenshot(path=str(out/f'barinak-kopek-{name}.png')); c.close()
    b.close()
