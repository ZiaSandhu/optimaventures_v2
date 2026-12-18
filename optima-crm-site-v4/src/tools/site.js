{
  /* demo requests go to our own server (LEAD_URL), which adds the Optima CRM user and source and sends the lead to Optima CRM.
     The CRM details never reach the browser. In the one file preview LEAD_URL is empty, so nothing is sent */
  const LEAD_URL = "{{LEAD_URL}}";
  const post = async (url, body) => {
    try {
      const r = await fetch(url, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
      if (!r.ok) return "failed";
      const j = await r.json().catch(() => null);
      return j && j.ok === false ? "failed" : "sent";
    } catch (e) { return "failed"; }
  };
  const sendLead = async d => {
    if (!LEAD_URL || LEAD_URL.startsWith("{{")) { console.warn("Lead address not set in this copy: request not sent"); return "preview"; }
    return post(LEAD_URL, Object.assign({}, d, { page: location.pathname + location.hash }));
  };
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const pick = (list, n) => { const a = list.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a.slice(0, n); };

  /* clocks */
  const tick = () => $$("time[data-tz]").forEach(t => { try { t.textContent = new Intl.DateTimeFormat("en-GB", { hour: "2-digit", minute: "2-digit", timeZone: t.dataset.tz }).format(new Date()); } catch (e) {} });
  tick(); setInterval(tick, 30000);

  /* header and menu */
  const hdr = $("#hdr"), mb = $("#menuBtn"), mn = $("#mnav");
  // the menu fills the screen under the header and keeps the page behind it still
  const closeMenu = () => { mn.classList.remove("open"); mb.setAttribute("aria-expanded", "false"); mb.setAttribute("aria-label", "Open menu"); document.documentElement.classList.remove("menu-open"); };
  mb.addEventListener("click", () => { const o = !mn.classList.contains("open"); mn.classList.toggle("open", o); mb.setAttribute("aria-expanded", String(o)); mb.setAttribute("aria-label", o ? "Close menu" : "Open menu"); document.documentElement.classList.toggle("menu-open", o); });
  document.addEventListener("keydown", e => { if (e.key === "Escape" && mn.classList.contains("open")) { closeMenu(); mb.focus(); } });
  addEventListener("resize", () => { if (mn.classList.contains("open") && mb.offsetParent === null) closeMenu(); });
  $$("a", mn).forEach(a => a.addEventListener("click", closeMenu));

  /* things come into view as you scroll */
  let io = null;
  const watch = () => {
    const els = $$(".rv:not(.in)").filter(el => el.offsetParent !== null);
    if (reduce || !("IntersectionObserver" in window)) { els.forEach(el => el.classList.add("in")); return; }
    if (!io) io = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } }), { rootMargin: "0px 0px -10% 0px" });
    els.forEach(el => io.observe(el));
  };

  /* the city: windows light up as things happen, and a message rises from the building it is about */
  const heroes = $$("[data-hero]").map(h => {
    const city = $(".city", h), btns = $$(".who button", h), lines = $$(".who-l", h), pins = $$(".pin", h);
    const groups = $$(".bld[data-g]", city), all = $$(".w, .wm", city);
    const st = { p: city.dataset.p, k: 0, timer: 0, amb: 0, on: false };
    const light = (g, share) => { const ws = $$(".w", g); pick(ws, Math.round(ws.length * share)).forEach((w, i) => setTimeout(() => w.classList.add("on"), reduce ? 0 : i * 18)); };
    const ambient = () => {
      const lit = all.filter(w => w.classList.contains("on"));
      pick(lit, Math.ceil(lit.length * 0.08)).forEach(w => w.classList.remove("on"));
      pick(all, Math.ceil(all.length * 0.03)).forEach(w => w.classList.add("on"));
    };
    const show = () => {
      const list = pins.filter(x => x.dataset.p === st.p);
      pins.forEach(x => x.classList.remove("on"));
      const pin = list[st.k % list.length]; st.k++;
      if (pin) pin.classList.add("on");
      const g = groups.find(x => x.dataset.g === st.p); if (g) light(g, 0.08);
    };
    const set = p => {
      st.p = p; st.k = 0; city.dataset.p = p;
      btns.forEach(b => b.setAttribute("aria-pressed", String(b.dataset.p === p)));
      lines.forEach(l => { l.hidden = l.dataset.p !== p; });
      groups.forEach(g => g.classList.toggle("hl", g.dataset.g === p || g.dataset.g === "lead"));
      const g = groups.find(x => x.dataset.g === p); if (g) light(g, 0.35);
      show(); restart();
    };
    const stop = () => { clearInterval(st.timer); clearInterval(st.amb); st.timer = st.amb = 0; };
    const restart = () => { stop(); if (reduce || !st.on) return; st.timer = setInterval(show, 3600); st.amb = setInterval(ambient, 900); };
    btns.forEach(b => b.addEventListener("click", () => set(b.dataset.p)));
    pick(all, Math.round(all.length * 0.22)).forEach(w => w.classList.add("on"));
    groups.forEach(g => g.classList.toggle("hl", g.dataset.g === st.p || g.dataset.g === "lead"));
    if ("IntersectionObserver" in window) new IntersectionObserver(es => { st.on = es[0].isIntersecting && !document.hidden; restart(); }).observe(city);
    document.addEventListener("visibilitychange", () => { st.on = !document.hidden && city.offsetParent !== null; restart(); });
    show();
    return { h, set };
  });

  /* one building, four floors: the lift goes to the floor you are reading */
  const LIFT_Y = { "developer-platform": 108, "property-management": 258, "brokerage-platform": 408, "lead-management": 558 };
  $$(".tw").forEach(sec => {
    const panels = $$(".tw-p", sec), car = $(".car", sec), lift = $("[data-lift]", sec), labels = $$(".tw-lb li", sec), fls = $$(".fl-g", sec);
    if (!car) return;
    const set = p => {
      const key = p.dataset.floor;
      car.style.transform = "translateY(" + LIFT_Y[key] + "px)";
      lift.textContent = p.dataset.n;
      labels.forEach(l => l.classList.toggle("on", l.dataset.floor === key));
      fls.forEach(f => f.classList.toggle("on", f.dataset.floor === key));
    };
    set(panels[0]);
    if ("IntersectionObserver" in window) {
      const o = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) set(en.target); }), { rootMargin: "-45% 0px -50% 0px" });
      panels.forEach(p => o.observe(p));
    }
  });

  /*{{PAGE_JS}}*/

  /* pages: the one file preview shows one page at a time; the live site has one address per page */
  const VIEWS = $$("[data-view]").map(v => v.dataset.view);
  const SPA = VIEWS.length > 1, HOME = document.body.dataset.page || VIEWS[0];
  const META = {{META}};
  const metaD = $('meta[name="description"]');
  const views = Object.fromEntries(VIEWS.map(v => [v, $(`[data-view="${v}"]`)]));
  let page = null;
  const route = () => {
    const h = decodeURIComponent(location.hash.slice(1));
    let target = VIEWS.includes(h) ? h : null, anchor = null;
    if (!target && h) { const el = document.getElementById(h), v = el && el.closest("[data-view]"); if (v) { target = v.dataset.view; anchor = el; } }
    if (!target) target = HOME;
    const changed = target !== page;
    if (changed) {
      page = target;
      VIEWS.forEach(v => { views[v].hidden = v !== target; });
      document.body.dataset.page = target;
      if (SPA) {
        if (META[target]) { document.title = META[target].t; if (metaD) metaD.content = META[target].d; }
        $$(".nav a, .mnav a:not(.btn)").forEach(a => { if (a.getAttribute("href") === "#" + target) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current"); });
      }
      watch();
      document.dispatchEvent(new CustomEvent("view", { detail: target }));
    }
    if (anchor) requestAnimationFrame(() => anchor.scrollIntoView({ behavior: changed || reduce ? "auto" : "smooth" }));
    else if (SPA && changed) window.scrollTo(0, 0);
    closeMenu();
  };
  window.addEventListener("hashchange", route);

/*{{FORM_JS}}*/
  /* the header gets a line once you scroll, and the WhatsApp button appears after the first screen */
  const fwa = $("#fwa");
  const onScroll = () => {
    hdr.classList.toggle("scrolled", scrollY > 4);
    const end = $$(".close").some(e => e.offsetParent !== null && e.getBoundingClientRect().top < innerHeight - 40);
    fwa.classList.toggle("on", scrollY > innerHeight * 0.7 && page !== "contact" && !end);
  };
  addEventListener("scroll", onScroll, { passive: true });
  $("#toTop").addEventListener("click", () => { window.scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" }); $(".logo").focus({ preventScroll: true }); });

  route();
  onScroll();
}
