import functools,http.server,threading
from playwright.sync_api import sync_playwright,expect
server=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(http.server.SimpleHTTPRequestHandler,directory="site"))
threading.Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as p:
    browser=p.chromium.launch()
    for w,h in [(1920,940),(1366,768),(1024,768),(390,844),(320,640)]:
        for size in ["standard","large","xlarge"]:
            page=browser.new_page(viewport={"width":w,"height":h})
            page.add_init_script(f"localStorage.setItem('peridotan-security-suite-font-size-v1','{size}')")
            page.goto(f"http://127.0.0.1:{server.server_port}/",wait_until="networkidle")
            links=page.locator("#security-intelligence-suite-nav [data-suite-key]")
            expect(links).to_have_count(4)
            assert links.evaluate_all("xs=>xs.map(a=>a.dataset.suiteKey)")==["portal","library","investigate","vulnerability"]
            expect(page.locator("#security-intelligence-suite-nav [aria-current=page]")).to_have_attribute("data-suite-key","library")
            for i,path in [(0,"security-intelligence-portal/"),(2,"threat-investigation-dashboard/"),(3,"vulnerability-intelligence-dashboard/")]:
                assert "/"+path in links.nth(i).get_attribute("href")
            for link in links.all():
                rect=link.bounding_box()
                assert rect and rect["x"]>=-1 and rect["x"]+rect["width"]<=w+1,(w,size,rect)
                assert link.evaluate("e=>e.scrollWidth<=e.clientWidth+2"),(w,size)
            print(f"PASS {w}x{h} {size}")
            page.close()
    browser.close()
print("PASS 15 navigation viewport/font combinations")
