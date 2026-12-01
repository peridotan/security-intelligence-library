#!/usr/bin/env python3
"""Public four-site presentation regression, independent of consumer PR checks."""
from pathlib import Path
import json
import re
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright, expect

ORIGIN="https://peridotan.github.io"
SITES={
    "portal":"security-intelligence-portal",
    "library":"security-intelligence-library",
    "investigate":"threat-investigation-dashboard",
    "vulnerability":"vulnerability-intelligence-dashboard",
}
VIEWPORTS=[(1920,1080),(1366,768),(1280,720),(390,844),(360,780),(320,640)]
SIZES={"standard":1,"large":1.15,"xlarge":1.3}
FK="peridotan-security-suite-font-size-v1"
TK="peridotan-security-suite-theme-v1"
OUT=Path("qa-suite-live")
OUT.mkdir(exist_ok=True)
results=[]
failures=[]
def url(key):return f"{ORIGIN}/{SITES[key]}/"
def wait_ready(page,key):
    expect(page.locator(".suite-topbar-links [aria-current=page]")).to_have_attribute("data-suite-key",key,timeout=30000)
    expect(page.locator(".suite-topbar-tools button[data-font-size=standard]")).to_be_visible()
    if key=="portal":
        expect(page.locator(".prototype")).to_have_text(re.compile(r"^v\d+\.\d+\.\d+$"))
        expect(page.locator("#environment-settings-link")).to_be_visible()
    elif key=="investigate":expect(page.locator("#load-status")).to_contain_text("MITRE ATT&CK Enterprise data loaded",timeout=60000)
    elif key=="vulnerability":
        expect(page.locator("#load-status")).to_contain_text("Emerging loaded",timeout=60000)
        assert "not loaded" not in page.locator("#load-status").inner_text()
    else:expect(page.locator("#suite-theme")).to_be_visible()
def theme_button(page,key):return page.locator("#suite-theme" if key=="library" else "#theme")
def settings(page,key,size,theme):
    expect(page.locator("html")).to_have_attribute("data-font-size",size)
    expect(page.locator(f".suite-topbar-tools button[data-font-size={size}]")).to_have_attribute("aria-pressed","true")
    assert page.locator(".suite-topbar-tools button[data-font-size][aria-pressed=true]").count()==1
    expect(theme_button(page,key)).to_have_attribute("aria-pressed",str(theme=="dark").lower())
    assert page.locator("body").evaluate("e=>e.classList.contains('dark')")== (theme=="dark")
    assert float(page.locator("html").evaluate("e=>getComputedStyle(e).getPropertyValue('--suite-font-scale')"))==SIZES[size]
    assert page.evaluate("(k)=>localStorage.getItem(k)",FK)==size
    assert page.evaluate("(k)=>localStorage.getItem(k)",TK)==theme
def inspect(page,key,size,theme,w,h):
    m=page.evaluate("""() => {
      const bar=document.querySelector('.suite-topbar-inner'), body=document.body;
      const c=getComputedStyle(body), nav=[...document.querySelectorAll('.suite-topbar-links a')];
      const controls=[...document.querySelectorAll('.suite-topbar-tools button,.suite-topbar-tools a')];
      const bad=[...nav,...controls].filter(e=>{const r=e.getBoundingClientRect();return r.left< -1||r.right>innerWidth+1||e.scrollWidth>e.clientWidth+2}).map(e=>e.textContent);
      return {scrollWidth:document.documentElement.scrollWidth,clientWidth:document.documentElement.clientWidth,outerWidth:bar.closest(".suite-topbar").getBoundingClientRect().width,headerWidth:bar.getBoundingClientRect().width,headerHeight:bar.getBoundingClientRect().height,background:c.backgroundColor,token:c.getPropertyValue('--suite-bg').trim().toLowerCase(),navFont:parseFloat(getComputedStyle(nav[0].querySelector('strong')).fontSize),bad,links:nav.map(a=>a.dataset.suiteKey),title:document.title};
    }""")
    assert m["scrollWidth"]<=m["clientWidth"]+2,("page overflow",m)
    assert not m["bad"],("clipped nav/control",m)
    assert m["links"]==list(SITES),m
    assert m["token"]==("#111b28" if theme=="dark" else "#f4f6f9"),m
    assert m["background"]==("rgb(17, 27, 40)" if theme=="dark" else "rgb(244, 246, 249)"),m
    # Zensical reserves a scrollbar gutter outside its document flow. Measure
    # the actual full-width chrome container, not a viewport API that includes it.
    assert 0<=m["clientWidth"]-m["outerWidth"]<=20,("unexpected outer chrome width",m)
    expected=min(1500,m["outerWidth"]-(20 if w<=760 else 40))
    assert abs(m["headerWidth"]-expected)<=2,("header width",m,expected)
    assert abs(m["navFont"]-12*SIZES[size])<=0.3,("nav font",m)
    if key=="portal" and size=="standard" and w>=1280:
        assert page.locator("main").evaluate("e=>e.getBoundingClientRect().bottom")<=h+1,("SIP overview exceeds viewport",w,h)
    return m
with sync_playwright() as p:
    browser=p.chromium.launch()
    ctx=browser.new_context(viewport={"width":1366,"height":768},locale="ja-JP")
    page=ctx.new_page()
    errors=[]
    page.on("pageerror",lambda e:errors.append(str(e)))
    # Set through real controls, then follow real same-origin navigation.
    page.goto(url("portal"),wait_until="networkidle")
    wait_ready(page,"portal")
    for theme in ("light","dark"):
        for size in SIZES:
            page.goto(url("portal"),wait_until="networkidle")
            wait_ready(page,"portal")
            page.locator(f".suite-topbar-tools button[data-font-size={size}]").click()
            if (theme_button(page,"portal").get_attribute("aria-pressed")=="true")!=(theme=="dark"):
                theme_button(page,"portal").click()
            # A fresh browser can have no persisted default theme yet. Set it via
            # two real control operations, not by injecting fake storage state.
            if page.evaluate("(k)=>localStorage.getItem(k)",TK) is None:
                theme_button(page,"portal").click()
                theme_button(page,"portal").click()
            for key in SITES:
                if key!="portal":
                    page.locator(f".suite-topbar-links [data-suite-key={key}]").click()
                    page.wait_for_url(f"**/{SITES[key]}/**")
                try:
                    wait_ready(page,key)
                    settings(page,key,size,theme)
                    print("PASS shared settings via real navigation",key,theme,size,flush=True)
                    for w,h in VIEWPORTS:
                        try:
                            page.set_viewport_size({"width":w,"height":h})
                            page.evaluate("window.scrollTo(0,0)")
                            page.mouse.move(1,1)
                            m=inspect(page,key,size,theme,w,h)
                            results.append(dict(site=key,theme=theme,size=size,width=w,height=h,**m))
                            if size=="standard" and w in (1366,390):
                                page.screenshot(path=str(OUT/f"{key}-{theme}-{w}.png"))
                            print("PASS",key,theme,size,w,h,flush=True)
                        except Exception as exc:
                            failures.append([key,theme,size,w,h,str(exc)])
                            page.screenshot(path=str(OUT/f"FAIL-{key}-{theme}-{size}-{w}.png"))
                            print("FAIL",failures[-1],flush=True)
                except Exception as exc:
                    failures.append([key,theme,size,"navigation/settings",str(exc)])
                    print("FAIL",failures[-1],flush=True)
                finally:
                    page.set_viewport_size({"width":1366,"height":768})
            # Return to SIP and verify persisted state following a full reload.
            page.locator(".suite-topbar-links [data-suite-key=portal]").click()
            page.wait_for_url(f"**/{SITES['portal']}/**")
            page.reload(wait_until="networkidle")
            settings(page,"portal",size,theme)
    # Real native Library search remains available (interaction, not content claim).
    page.goto(url("library"),wait_until="networkidle")
    wait_ready(page,"library")
    try:
        # Zensical uses a dialog-based search, not Material's legacy selector.
        # Capture real DOM metadata to make any version-specific failure diagnosable.
        page.set_viewport_size({"width":1366,"height":768})
        print("Search controls",page.evaluate("""() => [...document.querySelectorAll('button,input,label,[role=button],dialog')].filter(e=>/search|検索/i.test([e.getAttribute('aria-label'),e.getAttribute('title'),e.getAttribute('placeholder'),e.className,e.id,e.textContent.slice(0,80)].join(' '))).map(e=>({tag:e.tagName,id:e.id,cls:String(e.className),label:e.getAttribute('aria-label'),placeholder:e.getAttribute('placeholder'),title:e.getAttribute('title'),text:e.textContent.slice(0,80),visible:!!e.getClientRects().length})).slice(0,35)"""),flush=True)
        search=page.locator('input[type=search]:visible,input[role=searchbox]:visible,input[placeholder*="search" i]:visible,input[aria-label*="search" i]:visible,input.md-search__input:visible')
        if not search.count():
            trigger=page.get_by_role("button",name=re.compile("search|検索",re.I))
            if not trigger.count():
                trigger=page.locator('button[aria-label*="search" i]:visible,button[title*="search" i]:visible,label[for*="search" i]:visible,[data-md-component="search"] button:visible')
            assert trigger.count()>0,"Search trigger not found"
            trigger.first.click()
            search=page.locator('input[type=search]:visible,input[role=searchbox]:visible,input[placeholder*="search" i]:visible,input[aria-label*="search" i]:visible,input.md-search__input:visible,dialog[open] input:visible,[role=dialog] input:visible')
        expect(search.first).to_be_visible(timeout=10000)
        search.first.fill("Passkey")
        expect(search.first).to_have_value("Passkey")
        page.screenshot(path=str(OUT/"library-search.png"))
        print("PASS native search interaction",flush=True)
    except Exception as exc:
        failures.append(["library","native search interaction",str(exc)])
    if errors:failures.append(["javascript",errors])
    browser.close()
(OUT/"results.json").write_text(json.dumps({"passed":results,"failures":failures},ensure_ascii=False,indent=2))
print(f"Completed {len(results)}/144 viewport checks; failures={len(failures)}")
assert len(results)==144 and not failures,failures
