(() => {
  const NAV_ID = "security-intelligence-suite-nav";
  const SUITE_ITEMS = [
    {
        "key": "portal",
        "label": "SIP · Portal",
        "path": "/security-intelligence-portal/",
        "phase": "Overview",
        "name": "Security Intelligence Portal"
    },
    {
        "key": "library",
        "label": "SIL · Library",
        "path": "/security-intelligence-library/",
        "phase": "Observe / Interpret",
        "name": "Security Intelligence Library"
    },
    {
        "key": "investigate",
        "label": "TID · Investigation",
        "path": "/threat-investigation-dashboard/",
        "phase": "Investigate / Relate",
        "name": "Threat Investigation"
    },
    {
        "key": "vulnerability",
        "label": "VID · Vulnerability",
        "path": "/vulnerability-intelligence-dashboard/",
        "phase": "Prioritize",
        "name": "Vulnerability Intelligence"
    }
];

  function activeKey() {
    const path = window.location.pathname;
    if (path.includes("/threat-investigation-dashboard/")) return "investigate";
    if (path.includes("/vulnerability-intelligence-dashboard/")) return "vulnerability";
    return "library";
  }

  function currentPageTitle() {
    const heading = document.querySelector(".md-content h1, main h1, article h1");
    return (heading?.textContent || document.title || "").trim();
  }

  function suiteUrl(item) {
    const url = new URL(item.path, window.location.origin);

    if (activeKey() === "library" && item.key === "investigate") {
      url.searchParams.set("from", "security-intelligence-library");
      url.searchParams.set("context", window.location.pathname);

      const title = currentPageTitle();
      if (title) {
        url.searchParams.set("contextTitle", title);
      }
    }

    return url.toString();
  }

  function buildSuiteNav() {
    const existing = document.getElementById(NAV_ID);
    if (existing) existing.remove();

    const bar = document.createElement("div");
    bar.id = NAV_ID;
    bar.className = "sil-suite-bar suite-topbar";
    bar.setAttribute("role", "navigation");
    bar.setAttribute("aria-label", "Security Intelligence Suite");

    const inner = document.createElement("div");
    inner.className = "sil-suite-bar__inner suite-topbar-inner md-grid";

    const brand = document.createElement("span");
    brand.className = "sil-suite-bar__brand suite-topbar-brand";
    brand.textContent = "SECURITY INTELLIGENCE SUITE";
    inner.appendChild(brand);

    const links = document.createElement("div");
    links.className = "sil-suite-bar__links suite-topbar-links";
    const current = activeKey();

    SUITE_ITEMS.forEach((item) => {
      const link = document.createElement("a");
      link.className = "sil-suite-link";
      link.href = suiteUrl(item);
      link.dataset.suiteKey = item.key;
      link.setAttribute('aria-label', item.name);
      link.innerHTML = `<strong>${item.label}</strong><small>${item.phase}</small>`;
      if (item.key === current) {
        link.classList.add("is-active");
        link.setAttribute("aria-current", "page");
      }
      links.appendChild(link);
    });

    inner.appendChild(links);
    bar.appendChild(inner);

    const header = document.querySelector(".md-header");
    if (header?.parentNode) {
      header.parentNode.insertBefore(bar, header);
    } else {
      document.body.prepend(bar);
    }
  }

  function initialize() {
    if (!document.body) return;
    document.body.classList.add("suite-ui");
    // SIS overlay is limited to category list pages, including instant navigation.
    const categoryList = /\/(?:cybersecurity|identity-security|ai-security|regulation|risk-management)\/(?:index\.html)?$/.test(window.location.pathname)
      && !!document.querySelector(".md-content .sil-category-intro")
      && !!document.querySelector(".md-content .sil-cards");
    document.body.classList.toggle("sis-review", categoryList);
    document.body.classList.toggle("sis-sil", categoryList);
    buildSuiteNav();
  }

  if (typeof document$ !== "undefined" && document$?.subscribe) {
    document$.subscribe(initialize);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initialize, { once: true });
  } else {
    initialize();
  }
})();
