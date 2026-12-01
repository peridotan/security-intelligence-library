#!/usr/bin/env python3
"""Independent live acceptance of the deployed Suite. No route overrides.
All storage is disposable browser-local synthetic data."""
import json
from pathlib import Path
from collections import Counter
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright, expect

BASE="https://peridotan.github.io/"
SIP=BASE+"security-intelligence-portal/"
TID=BASE+"threat-investigation-dashboard/"
VID=BASE+"vulnerability-intelligence-dashboard/"
KEY="peridotan-security-environment-v2"
OLD_T="peridotan-security-environment-v1"
OLD_V="vulnerability-intelligence-watchlist-v0.9"
BACKUP=KEY+"-migration-backup"
MARKER="SuiteLiveQA-local-only-63d1"
OUT=Path("qa-suite-live")
OUT.mkdir(exist_ok=True)
def read(page,key):
    return page.evaluate("(key)=>localStorage.getItem(key)",key)
def put(page,key,value):
    page.evaluate("([key,value])=>localStorage.setItem(key,JSON.stringify(value))",[key,value])
def ready_vid(page):
    expect(page.locator("#load-status")).to_contain_text("Emerging loaded",timeout=60000)
    assert "not loaded" not in page.locator("#load-status").inner_text()
def ready_tid(page):
    expect(page.locator("#load-status")).to_contain_text("MITRE ATT&CK Enterprise data loaded",timeout=60000)
    expect(page.locator("#environment-product-add")).to_be_visible()
def totals(page,values):
    for kind,count in zip(("kev","em"),values):
        expect(page.locator("#cmb-"+kind+"-total")).to_have_text(f"{count:,}",timeout=30000)
def norm(x):return str(x).strip().lower()
def matching(catalog,kind,products):
    out=set()
    for item in catalog["vulnerabilities"]:
        pairs=[{"vendor":item.get("vendorProject") or "Unknown","product":item.get("product") or "Unknown"}] if kind=="exploited" else item.get("affectedProducts") or []
        if any(norm(p["vendor"])==norm(r["vendor"]) and (not r["product"] or norm(p["product"])==norm(r["product"])) for p in pairs for r in products):
            out.add(item["cveID"])
    return out

with sync_playwright() as p:
    browser=p.chromium.launch()
    ctx=browser.new_context(viewport={"width":1366,"height":768},locale="ja-JP")
    errors=[]; requests=[]
    ctx.on("request",lambda req:requests.append((req.method,req.url,req.post_data)))
    t=ctx.new_page();v=ctx.new_page()
    for page in (t,v):page.on("pageerror",lambda e:errors.append(str(e)))
    catalogs={}
    for kind in ("exploited","emerging"):
        response=ctx.request.get(VID+"data/"+kind+".json",timeout=60000)
        assert response.ok,(kind,response.status)
        catalogs[kind]=response.json()
        assert catalogs[kind]["vulnerabilities"]
    # Choose a vendor with several distinct products to ensure the test
    # exercises a real increase, not merely equal before/after totals.
    kevs=catalogs["exploited"]["vulnerabilities"]
    products_by_vendor={}
    for row in kevs:
        vendor,product=row.get("vendorProject"),row.get("product")
        if vendor and product:products_by_vendor.setdefault(vendor,set()).add(product)
    vendor=max(products_by_vendor,key=lambda x:len(products_by_vendor[x]))
    assert len(products_by_vendor[vendor])>=2
    product=sorted(products_by_vendor[vendor])[0]
    old=[{"vendor":norm(vendor),"product":norm(product)}]
    new=[{"vendor":vendor,"product":""},{"vendor":MARKER,"product":"Synthetic"}]
    legacy_tid={"schema_version":"1.0","platforms":["Windows"],"products":new,"technologies":["PowerShell"]}
    expected_before=[len(matching(catalogs[k],k,old)) for k in catalogs]
    expected_after=[len(matching(catalogs[k],k,new+old)) for k in catalogs]
    assert expected_after[0]>expected_before[0],(expected_before,expected_after)
    t.goto(SIP,wait_until="networkidle")
    expect(t.locator("#environment-settings-link")).to_be_visible()
    t.locator("#environment-settings-link").click()
    t.wait_for_url(TID+"#my-environment")
    ready_tid(t)
    expect(t.locator("#shared-env-state")).to_have_attribute("data-mode","legacy")
    assert read(t,KEY) is None
    put(t,OLD_T,legacy_tid);put(t,OLD_V,old)
    t.reload(wait_until="networkidle");ready_tid(t)
    old_t,old_v=read(t,OLD_T),read(t,OLD_V)
    v.goto(VID+"?scope=my",wait_until="networkidle");ready_vid(v)
    expect(v.locator("#watchlist-panel")).to_have_attribute("data-profile-mode","legacy")
    totals(v,expected_before)
    t.locator("#shared-env-start").click()
    t.locator("#shared-env-choice").select_option("union")
    expect(t.locator("#shared-env-confirm")).to_be_enabled(timeout=60000)
    rows=t.locator(".shared-env-impact-row")
    expect(rows).to_have_count(2)
    for i,kind in enumerate(catalogs):
        loc=rows.filter(has=t.locator("strong",has_text="Exploited / KEV" if kind=="exploited" else "Emerging / Loaded sample"))
        expect(loc).to_have_attribute("data-before",str(expected_before[i]))
        expect(loc).to_have_attribute("data-after",str(expected_after[i]))
    # Actual migration panel, both themes and representative screen widths.
    for theme in ("light","dark"):
        if (t.locator("#theme").get_attribute("aria-pressed")=="true")!=(theme=="dark"):t.locator("#theme").click()
        for w,h in [(1366,768),(390,844),(320,640)]:
            t.set_viewport_size({"width":w,"height":h})
            assert t.evaluate("document.documentElement.scrollWidth<=innerWidth+2"),(theme,w)
            t.locator("#shared-env-panel").screenshot(path=str(OUT/f"migration-{theme}-{w}.png"))
    t.set_viewport_size({"width":1366,"height":768})
    t.once("dialog",lambda d:d.dismiss());t.locator("#shared-env-confirm").click()
    assert read(t,KEY) is None and read(t,BACKUP) is None
    assert read(t,OLD_T)==old_t and read(t,OLD_V)==old_v
    t.once("dialog",lambda d:d.accept());t.locator("#shared-env-confirm").click()
    expect(t.locator("#shared-env-state")).to_have_attribute("data-mode","shared")
    expect(v.locator("#watchlist-panel")).to_have_attribute("data-profile-mode","shared")
    totals(v,expected_after)
    profile=json.loads(read(t,KEY))
    assert profile["platforms"]==legacy_tid["platforms"] and profile["technologies"]==legacy_tid["technologies"]
    assert json.loads(read(t,BACKUP))["sources"][OLD_T]==old_t
    assert json.loads(read(t,BACKUP))["sources"][OLD_V]==old_v
    print("PASS actual live migration with nonzero increase",expected_before,expected_after,flush=True)
    v.locator("#open-watchlist").click()
    expect(v.locator("#watchlist-legacy-controls")).to_be_hidden()
    expect(v.locator("#watchlist-items")).to_contain_text(MARKER.lower())
    v.locator("#watchlist-panel").screenshot(path=str(OUT/"vid-shared-profile.png"))
    t.locator("#environment-vendor-input").fill("SuiteQA-other")
    t.locator("#environment-product-input").fill("Synthetic")
    t.locator("#environment-product-add").click()
    expect(v.locator("#watchlist-items")).to_contain_text("suiteqa-other")
    t.locator("[data-remove-environment-product]").last.click()
    expect(v.locator("#watchlist-items")).not_to_contain_text("suiteqa-other")
    # Context intersection and All must remain independent.
    selected=next(iter(matching(catalogs["exploited"],"exploited",new+old)))
    v.goto(VID+"?scope=my&from=security-intelligence-library&cve="+selected,wait_until="networkidle")
    ready_vid(v)
    totals(v,(1,0))
    expect(v.locator("#scope-context")).to_contain_text("ARTICLE CONTEXT")
    v.goto(VID+"?scope=my",wait_until="networkidle");ready_vid(v)
    totals(v,expected_after)
    t.once("dialog",lambda d:d.accept());t.locator("#environment-clear").click()
    totals(v,(0,0))
    v.reload(wait_until="networkidle");ready_vid(v)
    expect(v.locator("#watchlist-panel")).to_have_attribute("data-profile-mode","shared")
    expect(v.locator("#watchlist-status")).to_have_text("0 entries")
    v.locator("#scope-all").click()
    totals(v,[len(catalogs[k]["vulnerabilities"]) for k in catalogs])
    assert read(t,OLD_T)==old_t and read(t,OLD_V)==old_v
    assert json.loads(read(t,KEY))["products"]==[]
    assert not any(MARKER.lower() in (url+" "+(body or "")).lower() for method,url,body in requests)
    assert not errors,errors
    print("PASS live add/delete/clear, context intersection, All, preserved legacy and network marker boundary",flush=True)
    (OUT/"environment-results.json").write_text(json.dumps({"before":expected_before,"after":expected_after,"checks":"PASS","scope":"disposable browser, published sites only"},indent=2))
    ctx.close();browser.close()
