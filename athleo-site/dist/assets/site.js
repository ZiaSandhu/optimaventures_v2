(() => {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const META = {"home": {"t": "Athleo | Sports Academy Software for the UAE", "d": "Run your sports academy with Athleo: enrollment, fees, schedules, attendance and tournaments, with an AI Assistant that does the admin when you ask."}, "features": {"t": "Athleo Features | Fees, Attendance, Tournaments", "d": "Every part of Athleo in detail: fees, schedules and broadcasts, attendance, player progress, tournaments, court booking, promotions and branches."}, "contact": {"t": "Book a Demo of Athleo | Pricing in AED", "d": "Book a demo of Athleo with our team in Dubai and get a quote in AED for your academy. WhatsApp +971 50 875 0960."}, "privacy-policy": {"t": "Privacy Policy | Athleo", "d": "How Athleo collects, uses and protects information on this website and in the web console, the coach app and the parent app."}, "terms": {"t": "Terms and Conditions | Athleo", "d": "The terms for academies that use Athleo, for the coaches, parents and players they invite, and for this website."}, "delete-account": {"t": "Delete your Athleo account | Athleo", "d": "How to ask for your Athleo account, or your child’s information, to be deleted from the Ath-leo app, the coach and parent apps and the web console."}};
  const LEAD_URL = "/api/lead";  // empty in the preview, which never sends anything
  const WA = "971508750960";
  const hdr = $("#hdr"), views = $$("[data-view]"), spa = views.length > 1;

  /* ---------- pages (the one file preview shows one page at a time) ---------- */
  const current = () => views.find(v => !v.hidden) || views[0];
  const show = (key, anchor) => {
    views.forEach(v => { v.hidden = v.dataset.view !== key; });
    const m = META[key];
    if (m) { document.title = m.t; const d = $('meta[name="description"]'); if (d) d.setAttribute("content", m.d); }
    $$(".nav a, .mnav a").forEach(a => { if (a.getAttribute("href") === "#" + key) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current"); });
    if (anchor) requestAnimationFrame(() => anchor.scrollIntoView()); else scrollTo(0, 0);
    document.dispatchEvent(new Event("view"));
  };
  const route = () => {
    const h = decodeURIComponent(location.hash.slice(1));
    if (!spa) return;
    if (!h || h === "home") return show("home");
    if (views.some(v => v.dataset.view === h)) return show(h);
    const el = document.getElementById(h), v = el && el.closest("[data-view]");
    if (v) show(v.dataset.view, el);
  };
  if (spa) { addEventListener("hashchange", route); route(); }

  /* ---------- header: inside the photo at the top of a page, solid after ---------- */
  const over = () => {
    const first = $(":scope > section", current());
    hdr.classList.toggle("over", !!(first && first.hasAttribute("data-over")) && scrollY < 24 && !$("#mnav").classList.contains("open"));
  };
  addEventListener("scroll", over, { passive: true });
  document.addEventListener("view", over);
  const mb = $("#menuBtn"), mn = $("#mnav");
  // the menu fills the screen under the header and keeps the page behind it still
  const menu = o => {
    mn.classList.toggle("open", o); mb.setAttribute("aria-expanded", o); mb.setAttribute("aria-label", o ? "Close menu" : "Open menu");
    document.documentElement.classList.toggle("menu-open", o); over();
  };
  mb.addEventListener("click", () => menu(!mn.classList.contains("open")));
  $$("a", mn).forEach(a => a.addEventListener("click", () => menu(false)));
  document.addEventListener("keydown", e => { if (e.key === "Escape" && mn.classList.contains("open")) { menu(false); mb.focus(); } });
  addEventListener("resize", () => { if (mn.classList.contains("open") && mb.offsetParent === null) menu(false); });
  over();

  /* ---------- reveal on scroll ---------- */
  if ("IntersectionObserver" in window && !reduce) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { rootMargin: "0px 0px -8% 0px" });
    $$(".rv").forEach(el => io.observe(el));
  } else $$(".rv").forEach(el => el.classList.add("in"));

  /* ---------- hero: one sport at a time, each with one thing Athleo just did ----------
     The lime bar under the current sport times each photo: when its fill ends, the next sport comes in.
     Only the first photo loads with the page; each next one loads while the current one is showing. */
  $$("[data-reel]").forEach(hx => {
    const S = $$(".hx-s", hx), B = $$(".hx-rl ol button", hx), cards = $$("[data-cards] li", hx), pp = $(".hx-pp", hx), now = $(".hx-now", hx);
    const n = S.length; let cur = 0, steps = 0, timer = 0;
    const load = i => {
      const p = S[i], im = $("img", p);
      if (!p.dataset.ok) {
        p.dataset.ok = 1;
        $$("[data-srcset]", p).forEach(e => { e.srcset = e.dataset.srcset; e.removeAttribute("data-srcset"); });
        if (im.dataset.src) { im.src = im.dataset.src; im.removeAttribute("data-src"); }
      }
      return im.complete && im.naturalWidth ? Promise.resolve() : new Promise(r => { im.addEventListener("load", r, { once: true }); im.addEventListener("error", r, { once: true }); });
    };
    const preload = i => { if (document.readyState === "complete") load(i); else addEventListener("load", () => load(i), { once: true }); };
    const deal = () => {
      cards.forEach(c => c.classList.remove("on", "prev", "prev2"));
      cards[cur].classList.add("on");
      if (steps >= 1) cards[(cur - 1 + n) % n].classList.add("prev");
      if (steps >= 2) cards[(cur - 2 + n) % n].classList.add("prev2");
    };
    const mark = () => {
      B.forEach((b, j) => { b.classList.toggle("done", j < cur); if (j === cur) b.setAttribute("aria-current", "true"); else b.removeAttribute("aria-current"); });
      if (now) now.textContent = B[cur].textContent;
    };
    const go = i => {
      i = (i + n) % n;
      if (i === cur) return;
      load(i).then(() => {
        const was = cur; cur = i; steps++;
        S.forEach((s, j) => { s.classList.toggle("on", j === i); s.classList.toggle("out", j === was); });
        setTimeout(() => S[was].classList.remove("out"), 1600);
        mark(); deal(); preload((i + 1) % n); tick();
      });
    };
    // reduced motion: the bars do not animate, so a plain timer moves on, and only after the visitor presses play
    const tick = () => { clearTimeout(timer); if (reduce && !hx.classList.contains("paused")) timer = setTimeout(() => go(cur + 1), 7000); };
    hx.addEventListener("animationend", e => { if (e.animationName === "fill" && !hx.classList.contains("paused")) go(cur + 1); });
    B.forEach((b, j) => b.addEventListener("click", () => go(j)));
    pp.addEventListener("click", () => {
      const p = hx.classList.toggle("paused");
      pp.setAttribute("aria-label", p ? "Play the sports" : "Pause the sports");
      tick();
    });
    if (reduce) { hx.classList.add("paused"); pp.setAttribute("aria-label", "Play the sports"); }
    // rest while the hero is off screen or the tab is hidden
    let inView = true;
    const off = () => hx.classList.toggle("off", !inView || document.hidden);
    if ("IntersectionObserver" in window) new IntersectionObserver(es => { inView = es[0].isIntersecting; off(); }).observe(hx);
    document.addEventListener("visibilitychange", off);
    mark(); deal(); preload(1);
  });
  const hx = $(".hx");
  if (hx && !reduce) addEventListener("scroll", () => { if (hx.offsetParent !== null) hx.style.setProperty("--hp", Math.min(1, scrollY / innerHeight).toFixed(3)); }, { passive: true });

  /* ---------- sound familiar: drag to compare ---------- */
  $$("[data-fm]").forEach(box => {
    const r = $(".fm-range", box);
    const set = v => box.style.setProperty("--x", v + "%");
    r.addEventListener("input", () => set(r.value));
    set(r.value);
  });

  /* ---------- one month, hand to hand ---------- */
  $$("[data-month]").forEach(root => {
    const D = JSON.parse($(".mo-data", root).textContent);
    const btns = $$(".mo-l button", root), card = $(".mo-card", root), dots = $$(".mo-track span", root), bars = $$(".mo-track i", root);
    const pp = $(".mo-pp", root);
    let cur = 0, t = 0, playing = !reduce, seen = false;
    const go = i => {
      cur = (i + D.length) % D.length;
      const s = D[cur];
      btns.forEach((b, j) => { if (j === cur) b.setAttribute("aria-current", "step"); else b.removeAttribute("aria-current"); });
      dots.forEach((d, j) => d.classList.toggle("done", j <= cur));
      bars.forEach((b, j) => b.classList.toggle("done", j < cur));
      card.innerHTML = `<span class="ico" aria-hidden="true"><svg><use href="#i-${s[1]}"/></svg></span><small>${s[0]}</small><h3>${s[2]}</h3><p>${s[3]}</p>`;
      card.classList.remove("swap"); void card.offsetWidth; card.classList.add("swap");
    };
    const label = () => { pp.innerHTML = playing ? '<svg aria-hidden="true"><use href="#i-pause"/></svg>Pause' : '<svg aria-hidden="true"><use href="#i-play"/></svg>Play'; pp.setAttribute("aria-label", playing ? "Pause the month" : "Play the month"); };
    const tick = () => { clearInterval(t); if (playing) t = setInterval(() => { if (seen && root.offsetParent !== null && !document.hidden) go(cur + 1); }, 4200); };
    btns.forEach((b, i) => b.addEventListener("click", () => { playing = false; label(); tick(); go(i); }));
    pp.addEventListener("click", () => { playing = !playing; label(); tick(); });
    if ("IntersectionObserver" in window) new IntersectionObserver(es => es.forEach(e => { seen = e.isIntersecting; }), { threshold: .35 }).observe(root);
    else seen = true;
    go(0); label(); tick();
  });

  /* ---------- book a demo ---------- */
  $$("[data-dfw]").forEach(w => {
    const f = $("form", w), btn = $(".df-go", f);
    const val = n => (f.elements[n] ? String(f.elements[n].value || "").trim() : "");
    const mark = (n, bad) => { const el = f.elements[n]; const fl = el && el.closest(".field"); if (fl) fl.classList.toggle("err", bad); return bad; };
    const check = () => {
      let bad = false;
      bad = mark("company", !val("company")) || bad;
      bad = mark("name", !val("name")) || bad;
      bad = mark("email", !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(val("email"))) || bad;
      bad = mark("phone", val("phone").replace(/\D/g, "").length < 6) || bad;
      return !bad;
    };
    $$("input,select,textarea", f).forEach(el => el.addEventListener("input", () => { const fl = el.closest(".field"); if (fl && fl.classList.contains("err")) check(); }));
    const waText = () => "Hello, I would like a demo of Athleo" + (val("company") ? " for " + val("company") : "") + (val("module") ? " (" + val("module") + ")" : "") + ". " + (val("name") ? "My name is " + val("name") + "." : "");
    const state = s => { w.classList.remove("ok", "bad"); if (s) { w.classList.add(s); const box = $(".df-state." + s, w); box.focus(); } };
    f.addEventListener("submit", async e => {
      e.preventDefault();
      if (!check()) { const first = $(".field.err input,.field.err select", f); if (first) first.focus(); return; }
      const d = Object.fromEntries(new FormData(f).entries());
      if (d.team_size) d.team_size += " players";
      Object.assign(d, { form: "athleo-demo", interest: "Athleo", page: location.pathname + location.hash });
      $$("[data-wa]", w).forEach(a => { a.href = "https://wa.me/" + WA + "?text=" + encodeURIComponent(waText()); });
      if (!LEAD_URL) { $(".pv-note", w).hidden = false; state("ok"); return; }  // the preview never sends
      btn.disabled = true; btn.textContent = "Sending\u2026";
      try {
        const r = await fetch(LEAD_URL, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(d), signal: AbortSignal.timeout ? AbortSignal.timeout(20000) : undefined });
        const j = await r.json().catch(() => ({}));
        state(r.ok && j.ok ? "ok" : "bad");
      } catch (err) { state("bad"); }
      btn.disabled = false; btn.textContent = "Book my demo";
    });
    const again = $("[data-again]", w); if (again) again.addEventListener("click", () => { f.reset(); state(null); f.elements.company.focus(); });
    const retry = $("[data-retry]", w); if (retry) retry.addEventListener("click", () => { state(null); f.requestSubmit ? f.requestSubmit() : btn.click(); });
  });

  const tt = $("#toTop"); if (tt) tt.addEventListener("click", () => scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" }));
})();
