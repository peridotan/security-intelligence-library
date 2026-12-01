"""SIL Suite UI regression, including real archive navigation and theme state."""
import functools,http.server,threading
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
server=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(http.server.SimpleHTTPRequestHandler,directory="site"))
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f"http://127.0.0.1:{server.server_port}/"
out=Path("qa-suite-ui");out.mkdir(exist_ok=True)
with sync_playwright() as p:
    browser=p.chromium.launch()
    for theme in ("light","dark"):
        for size,scale in (("standard",1),("large",1.15),("xlarge",1.3)):
            page=browser.new_page(viewport={"width":1366,"height":768})
            errors=[]
            page.on("pageerror",lambda e:errors.append(str(e)))
            page.add_init_script(f"""localStorage.setItem('peridotan-security-suite-font-size-v1','{size}');localStorage.setItem('peridotan-security-suite-theme-v1','{theme}');""")
            page.goto(url,wait_until="networkidle")
            expect(page.locator("#suite-theme")).to_be_visible()
            assert page.locator("html").get_attribute("data-font-size")==size
            assert float(page.locator("html").evaluate("e=>getComputedStyle(e).getPropertyValue('--suite-font-scale')"))==scale
            assert page.locator("body").get_attribute("data-md-color-scheme")==("slate" if theme=="dark" else "default")
            assert page.locator("body").evaluate("e=>e.classList.contains('dark')")== (theme=="dark")
            expect(page.locator("#security-intelligence-suite-nav [aria-current=page]")).to_have_attribute("data-suite-key","library")
            expect(page.locator(".sil-category-cards .sil-card")).to_have_count(5)
            expect(page.locator(".sil-archive-cards .sil-card")).to_have_count(2)
            expect(page.locator("#featured-topics + .sil-topics .sil-topic")).to_have_count(8)
            if theme=="dark":
                topic=page.locator(".sil-topic").first
                assert topic.evaluate("e=>getComputedStyle(e).color")=="rgb(168, 209, 245)"
                assert topic.evaluate("e=>getComputedStyle(e).backgroundColor")=="rgb(27, 42, 57)"
                assert topic.locator(".sil-topic-count").evaluate("e=>getComputedStyle(e).color")=="rgb(180, 195, 212)"
            for w,h in [(1920,1080),(1366,768),(1280,720),(390,844),(360,780),(320,640)]:
                page.set_viewport_size({"width":w,"height":h})
                assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+2"),(theme,size,w,"overflow")
                for sel in [".suite-topbar-links a",".suite-topbar-tools button",".sil-category-cards .sil-card",".sil-archive-cards .sil-card"]:
                    for loc in page.locator(sel).all():
                        rect=loc.bounding_box()
                        assert rect and rect["x"]>=-1 and rect["x"]+rect["width"]<=w+1,(theme,size,w,sel,rect)
                        assert loc.evaluate("e=>e.scrollWidth<=e.clientWidth+2"),(theme,size,w,sel,"inner overflow")
                if size=="standard" and w in (1366,390):page.screenshot(path=str(out/f"{theme}-{w}.png"))
                print("PASS UI",theme,size,w,h,flush=True)
            page.set_viewport_size({"width":1366,"height":768})
            for selector,target in [("#monthly-intelligence","monthly/"),("#quarterly-review","quarterly/"),(".sil-category-cards a","cybersecurity/")]:
                page.goto(url,wait_until="networkidle")
                page.locator(selector).first.click()
                page.wait_for_url(f"**/{target}")
                expect(page.locator("#suite-theme")).to_be_visible()
                assert page.locator("body").get_attribute("data-md-color-scheme")==("slate" if theme=="dark" else "default")
                assert page.locator("html").get_attribute("data-font-size")==size
                expect(page.locator(".md-content")).to_be_visible()
            assert not errors,errors
            print("PASS archive/category navigation",theme,size,flush=True)
            page.close()
    page=browser.new_page(viewport={"width":1366,"height":768})
    page.goto(url,wait_until="networkidle")
    page.locator("#security-intelligence-suite-font-size button[data-font-size=xlarge]").click()
    page.locator("#suite-theme").click()
    page.reload(wait_until="networkidle")
    expect(page.locator("#suite-theme")).to_have_attribute("aria-pressed","true")
    assert page.locator("html").get_attribute("data-font-size")=="xlarge"
    assert page.locator("body").get_attribute("data-md-color-scheme")=="slate"
    print("PASS presentation preferences",flush=True)
    browser.close()
print("PASS 36 viewport/font/theme configurations and archive/category navigation")
