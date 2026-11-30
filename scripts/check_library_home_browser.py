"""Discovery home browser regression, including navigation and responsive typography."""
import functools
import http.server
import json
from pathlib import Path
import threading
from playwright.sync_api import sync_playwright, expect

handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory="site")
server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{server.server_port}/"
out = Path("qa-home")
out.mkdir(exist_ok=True)
sizes = [(1920,940),(1686,764),(1600,760),(1366,630),(1280,580),(1024,700),(768,800),(390,844),(320,640)]
results = []
with sync_playwright() as p:
    browser = p.chromium.launch()
    for w,h in sizes:
        for size in ("standard","large","xlarge"):
            page = browser.new_page(viewport={"width":w,"height":h}, device_scale_factor=1)
            page.add_init_script(f"localStorage.setItem('peridotan-security-suite-font-size-v1', '{size}')")
            errors=[]
            page.on("pageerror",lambda e:errors.append(str(e)))
            page.goto(url,wait_until="networkidle")
            page.locator("#security-intelligence-suite-font-size").wait_for()
            page.evaluate("document.fonts.ready")
            expect(page.locator(".sil-category-cards > .sil-card")).to_have_count(5)
            expect(page.locator(".sil-archive-cards > .sil-card")).to_have_count(2)
            expect(page.locator("#featured-topics + .sil-topics .sil-topic")).to_have_count(8)
            expect(page.locator(".sil-portal-entry a")).to_have_attribute("href","https://peridotan.github.io/security-intelligence-portal/")
            expect(page.locator(".sil-hero h1")).to_have_text("Security Intelligence Library")
            assert page.locator(".md-typeset .sil-card").count()==7, "duplicate portal article cards"
            info=page.evaluate("""() => {
              const cards=[...document.querySelectorAll('.sil-category-cards .sil-card,.sil-archive-cards .sil-card')];
              const topics=document.querySelector('#featured-topics + .sil-topics');
              const archive=document.querySelector('.sil-archive-cards');
              return {horizontalOverflow:document.documentElement.scrollWidth>innerWidth+2,
                overflow:cards.some(c=>c.scrollWidth>c.clientWidth+2||c.scrollHeight>c.clientHeight+2),
                topicsOverflow:topics.scrollWidth>topics.clientWidth+2,
                archiveBottom:archive.getBoundingClientRect().bottom,
                font:document.documentElement.dataset.fontSize};
            }""")
            row={"width":w,"height":h,"size":size,**info}
            results.append(row)
            print(json.dumps(row),flush=True)
            assert not info["horizontalOverflow"] and not info["overflow"] and not info["topicsOverflow"],row
            assert info["font"]==size,row
            assert not errors,errors
            if size=="standard" and w in (1686,1366,390):
                page.screenshot(path=str(out/f"home-{w}-{h}.png"))
                page.screenshot(path=str(out/f"home-full-{w}-{h}.png"),full_page=True)
            if size=="standard" and w in (1686,390):
                links=page.locator(".sil-category-cards a,.sil-archive-cards a,#featured-topics + .sil-topics a").evaluate_all("xs=>xs.map(a=>a.href)")
                for link in links:
                    response=page.request.get(link.split("#")[0])
                    assert response.ok,link
                    response.dispose()
                # Click actual archive and category links, preserving native navigation.
                for selector, target in [("#monthly-intelligence","monthly/"),("#quarterly-review","quarterly/"),(".sil-category-cards a","cybersecurity/")]:
                    page.goto(url,wait_until="networkidle")
                    page.locator(selector).first.click()
                    page.wait_for_url(f"**/{target}")
                    assert page.locator(".md-content").is_visible()
            page.close()
    browser.close()
(out/"results.json").write_text(json.dumps(results,indent=2))
print(f"PASS {len(results)} viewport/font combinations, category/topic/archive links and archive/category navigation")
