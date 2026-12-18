{
  /* demo requests go to our own server (LEAD_URL), which adds the Optima CRM user and source and sends the lead to Optima CRM.
     The CRM details never reach the browser. In the one file preview LEAD_URL is empty, so nothing is sent */
  const LEAD_URL = "/api/lead";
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

    /* ---------- V3: real photos and scroll animation ---------- */
  const desk = matchMedia("(min-width: 900px)");
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const hdH = () => hdr.offsetHeight;
  const scrollers = [];

  /* hero: the photo drifts closer as you scroll, and messages arrive for the audience you pick */
  $$("[data-hx]").forEach(h => {
    const btns = $$(".who [data-p]", h), lines = $$(".who-l", h), list = $(".lcs", h), cards = $$(".lc", h);
    const st = { p: list.dataset.p, k: 0, t: 0, held: false };
    const show = () => {
      const own = cards.filter(c => c.dataset.p === st.p), n = own.length;
      cards.forEach(c => c.classList.remove("on", "prev", "prev2"));
      if (!n) return;
      if (st.k >= 2) own[(st.k - 2) % n].classList.add("prev2");
      if (st.k >= 1) own[(st.k - 1) % n].classList.add("prev");
      own[st.k % n].classList.add("on");
      st.k++;
    };
    /* V4: each audience is a link to its page; pointing at one shows its messages, and the audiences take turns on their own */
    const order = btns.map(b => b.dataset.p);
    const restart = () => { clearInterval(st.t); if (!reduce) st.t = setInterval(() => {
      if (h.offsetParent === null || document.hidden) return;
      const own = cards.filter(c => c.dataset.p === st.p).length;
      if (!st.held && own && st.k >= own && order.length > 1) set(order[(order.indexOf(st.p) + 1) % order.length], true); else show();
    }, 3200); };
    const set = (p, auto) => {
      st.p = p; st.k = 0; list.dataset.p = p;
      btns.forEach(b => b.classList.toggle("on", b.dataset.p === p));
      lines.forEach(l => { l.hidden = l.dataset.p !== p; });
      show(); if (!auto) restart();
    };
    btns.forEach(b => {
      b.addEventListener("mouseenter", () => { st.held = true; if (st.p !== b.dataset.p) set(b.dataset.p); });
      b.addEventListener("focus", () => { st.held = true; if (st.p !== b.dataset.p) set(b.dataset.p); });
      b.addEventListener("mouseleave", () => { st.held = false; });
    });
    show(); restart();
    scrollers.push(() => {
      if (h.offsetParent === null || reduce) return;
      const r = h.getBoundingClientRect();
      h.style.setProperty("--hp", clamp(-r.top / r.height).toFixed(3));
    });
  });

  /* one deal, scene by scene: the stage stays on screen and each scroll step moves the deal on */
  $$("[data-story]").forEach(sec => {
    const bgs = JSON.parse(sec.dataset.bgs), n = bgs.length;
    const stage = $(".st-stage", sec), txt = $$(".stx", sec), steps = $$(".st-r li", sec), cards = $$(".sc3", sec), layers = $$(".sb", sec);
    let cur = -1;
    const set = i => {
      if (i === cur) return;
      cur = i; sec.dataset.i = i;
      txt.forEach((t, k) => { t.classList.toggle("on", k === i); t.classList.toggle("past", k < i); });
      steps.forEach((s, k) => { s.classList.toggle("on", k === i); s.classList.toggle("done", k < i); });
      cards.forEach((c, k) => { c.classList.toggle("on", k === i); c.classList.toggle("past", k === i - 1); c.classList.toggle("past2", k < i - 1); });
      layers.forEach(l => l.classList.toggle("on", l.dataset.bg === bgs[i]));
    };
    set(0);
    scrollers.push(() => {
      if (sec.offsetParent === null) return;
      const r = sec.getBoundingClientRect(), total = r.height - stage.offsetHeight;
      const p = clamp((hdH() - r.top) / total);
      sec.style.setProperty("--sp", p.toFixed(3));
      set(Math.min(n - 1, Math.floor(p * n * 0.9999)));
    });
  });

  /* inside Optima CRM: scrolling down slides the screens sideways, and each one turns to face you as it reaches the middle */
  $$("[data-gx]").forEach(sec => {
    const track = $(".gx-track", sec), stage = $(".gx-stage", sec), shots = $$(".gx-s", sec);
    const size = () => { sec._w = Math.max(0, track.scrollWidth - innerWidth); sec.style.setProperty("--gw", sec._w + "px"); };
    size(); addEventListener("resize", size); document.addEventListener("view", () => requestAnimationFrame(size));
    scrollers.push(() => {
      if (sec.offsetParent === null) return;
      if (!desk.matches) { shots.forEach(s => { s.style.removeProperty("--ry"); s.style.removeProperty("--sc"); }); return; }
      if (!sec._w) size();
      const r = sec.getBoundingClientRect(), p = clamp((hdH() - r.top) / (r.height - stage.offsetHeight));
      sec.style.setProperty("--gp", (p * sec._w).toFixed(1));
      sec.style.setProperty("--gq", p.toFixed(3));
      shots.forEach(s => {
        const b = s.getBoundingClientRect(), c = clamp((b.left + b.width / 2) / innerWidth - 0.5, -1, 1);
        s.style.setProperty("--ry", (reduce ? 0 : c * -30).toFixed(2) + "deg");
        s.style.setProperty("--sc", (1 - Math.min(0.12, Math.abs(c) * 0.2)).toFixed(3));
      });
    });
  });

  /* photo cards lean toward the pointer */
  if (!reduce) $$("[data-tilt]").forEach(el => {
    el.addEventListener("pointermove", e => {
      const r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
      el.style.setProperty("--tx", (x * 8).toFixed(2) + "deg"); el.style.setProperty("--ty", (-y * 8).toFixed(2) + "deg");
    });
    el.addEventListener("pointerleave", () => { el.style.setProperty("--tx", "0deg"); el.style.setProperty("--ty", "0deg"); });
  });

  /* the app phones float at different speeds */
  $$("[data-float]").forEach(el => scrollers.push(() => {
    if (el.offsetParent === null || reduce) return;
    const r = el.getBoundingClientRect();
    el.style.setProperty("--fy", clamp((r.top + r.height / 2) / innerHeight - 0.5, -1, 1).toFixed(3));
  }));

  let raf3 = 0;
  const req3 = () => { if (!raf3) raf3 = requestAnimationFrame(() => { raf3 = 0; scrollers.forEach(f => f()); }); };
  addEventListener("scroll", req3, { passive: true });
  addEventListener("resize", req3);
  document.addEventListener("view", () => requestAnimationFrame(req3));
  req3();

  /* ---------- inner pages ---------- */
  /* the message on each page's photo changes every few seconds */
  $$("[data-cycle]").forEach(ul => {
    const li = $$("li", ul); let k = 0;
    if (reduce || li.length < 2) return;
    setInterval(() => { if (ul.offsetParent === null || document.hidden) return; li[k].classList.remove("on"); k = (k + 1) % li.length; li[k].classList.add("on"); }, 3200);
  });

  /* one listing, three portals: each portal's status moves on, as it does in the CRM */
  const PST = [["draft", "Draft"], ["live", "Live"], ["ending", "Ending soon"], ["refused", "Refused, reason shown"]];
  $$("[data-portals]").forEach(ul => {
    const rows = $$("li", ul);
    const paint = (r, i) => { const s = $(".pst", r), [k, t] = PST[i % PST.length]; s.dataset.s = k; s.textContent = t; };
    rows.forEach((r, i) => { r._i = [1, 0, 3][i] || 0; paint(r, r._i); });
    if (reduce) return;
    let n = 0;
    setInterval(() => { if (ul.offsetParent === null || document.hidden) return; const r = rows[n % rows.length]; r._i++; paint(r, r._i); n++; }, 1800);
  });

  /* a year of a tenancy: the marker walks through the months; each cheque shows its state once its month has passed */
  $$("[data-tenancy]").forEach(g => {
    const cs = $$(".tn-c", g);
    const set = t => {
      g.style.setProperty("--t", t.toFixed(3));
      cs.forEach(c => c.classList.toggle("lit", parseFloat(c.style.getPropertyValue("--m")) / 12 <= t + 0.001));
    };
    if (reduce) { set(1); return; }
    let t = 0;
    setInterval(() => { if (g.offsetParent === null || document.hidden) return; t = t >= 1 ? 0 : Math.min(1, t + 1 / 48); set(t); }, 120);
    set(0);
  });

  /* every unit, floor by floor: units are reserved, sold, or freed again when a hold expires */
  $$("[data-facade]").forEach(b => {
    const us = $$("i[data-u]", b);
    us.forEach(u => { const r = Math.random(); u.dataset.s = r < 0.42 ? "s" : r < 0.6 ? "r" : "a"; });
    if (reduce) return;
    setInterval(() => {
      if (b.offsetParent === null || document.hidden) return;
      const u = us[Math.floor(Math.random() * us.length)], s = u.dataset.s;
      u.dataset.s = s === "a" ? "r" : s === "r" ? (Math.random() < 0.7 ? "s" : "a") : s;
      u.classList.add("ch"); setTimeout(() => u.classList.remove("ch"), 400);
    }, 700);
  });

  /* ================= V4 ================= */
  const v4tg = (el, c, v) => { if (el) el.classList.toggle(c, !!v); };

  /* hand to hand: people pass the work along, five steps, played when the picture is on screen */
  $$("[data-scene]").forEach(root => {
    const box = $(".hh-sc", root), D = JSON.parse($(".hh-data", root).textContent);
    let S = $(".scn", root);
    const init = S.innerHTML;
    const btns = $$(".hh-steps button", root), pp = $(".hh-pp", root), list = $(".hh-steps", root);
    const n = D.steps.length;
    let T = [], A = [], cur = 0, paused = false, seen = false, on = false;
    const q = k => S.querySelector(`[data-k="${k}"]`);
    const at = (ms, f) => T.push(setTimeout(f, ms));
    const place = (k, x) => { const g = q(k + "-g"); if (g) g.style.transform = `translate(${x}px,470px)`; };
    const tr = (x, y, s) => `translate(${x}px,${y}px) scale(${s})`;
    const OPS = {
      cls: (k, c, v) => v4tg(q(k), c, v),
      scene: (c, v) => v4tg(S, c, v),
      show: (k, v) => v4tg(q(k), "show", v),
      arc: (k, v) => v4tg(q(k), "on", v),
      chip: (k, s, t) => { const g = q(k); if (g) { g.dataset.s = s; $("text", g).textContent = t; } },
      tile: (k, s, t) => { const g = q(k); if (g) { g.dataset.s = s; $(".st", g).textContent = t; } },
      unit: (k, s) => { const u = q(k); if (u) { u.classList.remove("av", "res", "sold"); u.classList.add(s); } },
      tap: k => { const p = q(k); if (!p) return; p.classList.remove("tap"); void p.getBoundingClientRect(); p.classList.add("tap"); },
      place,
      walk: (k, a, b, d) => {
        const p = q(k), g = q(k + "-g"); if (!g) return;
        p.classList.add("walk");
        const an = g.animate([{ transform: `translate(${a}px,470px)` }, { transform: `translate(${b}px,470px)` }], { duration: d, easing: "ease-in-out", fill: "forwards" });
        A.push(an); an.onfinish = () => { place(k, b); p.classList.remove("walk"); };
      },
      fly: (k, ax, ay, bx, by, d = 1500) => {
        const el = q(k); if (!el) return;
        const mx = (ax + bx) / 2, my = Math.min(ay, by) - 60;
        A.push(el.animate([
          { transform: tr(ax, ay, .4), opacity: 0 }, { transform: tr(ax, ay, 1), opacity: 1, offset: .15 },
          { transform: tr(mx, my, 1), opacity: 1, offset: .55 }, { transform: tr(bx, by, .8), opacity: 1, offset: .88 },
          { transform: tr(bx, by, .3), opacity: 0 }], { duration: d, easing: "ease-in-out", fill: "forwards" }));
      }
    };
    const run = op => { const f = OPS[op[0]]; if (f) f(...op.slice(1)); };
    const reset = () => { T.forEach(clearTimeout); T = []; A.forEach(a => a.cancel()); A = []; S.innerHTML = init; D.reset.forEach(run); };
    btns.forEach((b, i) => b.style.setProperty("--d", D.steps[i].dur + "ms"));
    const mark = k => btns.forEach((b, i) => {
      b.classList.toggle("on", i === k); b.classList.toggle("done", i < k);
      const bar = $("i", b); bar.style.animation = "none"; void bar.offsetWidth; bar.style.animation = "";
    });
    const focusRoom = k => {
      if (box.scrollWidth <= box.clientWidth + 4) return;
      box.scrollTo({ left: Math.max(0, D.steps[k].room * box.scrollWidth / 1200 - box.clientWidth / 2), behavior: reduce ? "auto" : "smooth" });
    };
    const go = k => {
      reset();
      for (let i = 0; i < k; i++) D.steps[i].e.forEach(run);
      cur = k; mark(k); if (on) focusRoom(k);
      if (paused || reduce || !on) { D.steps[k].e.forEach(run); return; }
      D.steps[k].a.forEach(([ms, ...op]) => at(ms, () => run(op)));
      at(D.steps[k].dur, () => go((k + 1) % n));
    };
    btns.forEach((b, i) => b.addEventListener("click", () => { seen = true; go(i); }));
    pp.addEventListener("click", () => {
      paused = !paused; pp.textContent = paused ? "Play" : "Pause"; pp.setAttribute("aria-pressed", String(paused));
      list.classList.toggle("paused", paused); go(cur);
    });
    if (reduce) { paused = true; pp.hidden = true; list.classList.add("paused"); go(n - 1); }
    if ("IntersectionObserver" in window) new IntersectionObserver(es => es.forEach(e => {
      const v = e.isIntersecting;
      if (v === on) return;
      on = v;
      if (on && !seen) { seen = true; go(reduce ? n - 1 : 0); } else go(cur);
    }), { threshold: .3 }).observe(box);
  });

  /* sound familiar: drag the handle from today's desk to Optima CRM */
  $$("[data-ba]").forEach(ba => {
    const r = $("input", ba);
    const set = v => ba.style.setProperty("--p", v + "%");
    r.addEventListener("input", () => { ba.classList.add("used"); set(r.value); });
    if (reduce || !("IntersectionObserver" in window)) return;
    const io2 = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting || ba.classList.contains("used")) return;
      io2.unobserve(ba);
      const t0 = performance.now(), keys = [[0, 50], [900, 82], [2300, 18], [3400, 50]];
      const step = now => {
        if (ba.classList.contains("used")) return;
        const t = now - t0; let v = 50;
        for (let i = 1; i < keys.length; i++) if (t <= keys[i][0]) { const [a, va] = keys[i - 1], [b, vb] = keys[i]; const x = (t - a) / (b - a); v = va + (vb - va) * (x * x * (3 - 2 * x)); break; }
        set(v); r.value = Math.round(v);
        if (t < keys[keys.length - 1][0]) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    }), { threshold: .5 });
    io2.observe(ba);
  });

  /* four doors: one part open at a time; they take turns until you point at one */
  $$("[data-doors]").forEach(ul => {
    const items = $$(":scope > li", ul);
    let cur = 0, t = 0, held = false, seen = false;
    const open = (i, auto) => {
      cur = i;
      items.forEach((li, j) => { li.classList.toggle("on", j === i); $(".dr-tab", li).setAttribute("aria-expanded", String(j === i)); const b = $(".dr-bar", li); b.style.animation = "none"; void b.offsetWidth; b.style.animation = ""; });
      if (!auto) { held = true; ul.classList.remove("auto"); clearInterval(t); }
    };
    items.forEach((li, i) => {
      $(".dr-tab", li).addEventListener("click", () => open(i));
      li.addEventListener("mouseenter", () => { if (matchMedia("(min-width: 900px)").matches) open(i); });
    });
    const run = () => { if (reduce || held) return; ul.classList.add("auto"); clearInterval(t); t = setInterval(() => { if (ul.offsetParent !== null && !document.hidden && !held) open((cur + 1) % items.length, true); }, 7000); };
    if ("IntersectionObserver" in window) new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting && !seen) { seen = true; run(); } }), { threshold: .4 }).observe(ul);
  });

  /* the building: scroll to climb from the lobby to the top floor; the camera frames one floor at a time */
  $$("[data-bx]").forEach(bx => {
    const svgEl = $(".bx-svg", bx), F = JSON.parse(bx.dataset.frames), panels = $$(".bx-p", bx), floors = $$(".bx-f", bx), lift = $$(".bx-lift button", bx);
    const n = F.length - 1;
    let last = -1, raf = 0;
    const ease = x => x * x * (3 - 2 * x);
    /* fit a floor into the part of the screen the words leave free: right of the words on a wide screen,
       above them on a phone, and always below the header */
    const Fm = bx.dataset.framesM ? JSON.parse(bx.dataset.framesM) : F;
    const fit = ([x, y, w, h]) => {
      const r = svgEl.getBoundingClientRect(), wide = r.width >= 900, top = $("#hdr").offsetHeight || 72;
      const lf = wide ? .4 : 0, rw = r.width * (1 - lf), rh = Math.max(1, (wide ? r.height : r.height * .54) - top);
      const a = rw / rh;
      if (w / h < a) { const nw = h * a; x -= (nw - w) / 2; w = nw; } else { const nh = w / a; y -= (nh - h) / 2; h = nh; }
      const s = w / rw;
      return [x - r.width * lf * s, y - top * s, r.width * s, r.height * s];
    };
    const frame = () => {
      raf = 0;
      if (bx.offsetParent === null) return;
      const r = bx.getBoundingClientRect(), span = Math.max(1, r.height - innerHeight);
      const p = Math.min(1, Math.max(0, -r.top / span)) * n;
      const i = Math.min(n - 1, Math.floor(p)), f = reduce ? Math.round(p - i) : ease(Math.min(1, Math.max(0, (p - i - .2) / .6)));
      const FF = svgEl.getBoundingClientRect().width >= 900 ? F : Fm;
      const A = fit(FF[i]), B = fit(FF[i + 1]);
      svgEl.setAttribute("viewBox", A.map((v, j) => (v + (B[j] - v) * f).toFixed(1)).join(" "));
      const k = Math.round(p);
      if (k !== last) {
        last = k;
        panels.forEach((el, j) => el.classList.toggle("on", j === k));
        floors.forEach(el => el.classList.toggle("on", +el.dataset.i === k || k === 0));
        lift.forEach(b => b.setAttribute("aria-current", String(+b.dataset.i === k)));
        bx.dataset.k = k;
      }
    };
    const ask = () => { if (!raf) raf = requestAnimationFrame(frame); };
    addEventListener("scroll", ask, { passive: true });
    addEventListener("resize", ask);
    document.addEventListener("view", () => { last = -1; ask(); });
    lift.forEach(b => b.addEventListener("click", () => {
      const r = bx.getBoundingClientRect(), span = r.height - innerHeight;
      window.scrollTo({ top: scrollY + r.top + span * (+b.dataset.i) / n + 2, behavior: reduce ? "auto" : "smooth" });
    }));
    ask();
  });

  /* Project Inventory: the same plan seen four ways. The views take turns while on screen, until you pick one */
  $$("[data-lens]").forEach(sec => {
    const tabs = $$('[role="tab"]', sec), ims = $$(".lx-im img", sec), panel = $('[role="tabpanel"]', sec);
    let cur = 0, held = false, on = false, t = 0;
    const pick = (i, auto) => {
      cur = (i + tabs.length) % tabs.length;
      tabs.forEach((b, j) => { b.setAttribute("aria-selected", j === cur ? "true" : "false"); b.tabIndex = j === cur ? 0 : -1; });
      ims.forEach((im, j) => { if (j === cur) im.loading = "eager"; im.classList.toggle("on", j === cur); });
      panel.setAttribute("aria-labelledby", tabs[cur].id);
      /* on phones the views sit in a row you swipe: keep the chosen one in sight, without moving the page */
      const tl = tabs[0].parentElement;
      if (tl.scrollWidth > tl.clientWidth) tl.scrollTo({ left: tabs[cur].offsetLeft - tl.offsetLeft - 4, behavior: reduce ? "auto" : "smooth" });
      sec.classList.toggle("auto", !!auto && !held && !reduce);
    };
    const run = () => { clearInterval(t); if (reduce || held || !on) { sec.classList.remove("auto"); return; } sec.classList.add("auto"); t = setInterval(() => { if (!document.hidden && on && !held) pick(cur + 1, true); }, 6000); };
    const hold = () => { held = true; clearInterval(t); sec.classList.remove("auto"); };
    tabs.forEach((b, i) => {
      b.addEventListener("click", () => { hold(); pick(i); });
      b.addEventListener("keydown", e => {
        const d = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
        if (!d) return; e.preventDefault(); hold(); pick(cur + d); tabs[cur].focus();
      });
    });
    if ("IntersectionObserver" in window) new IntersectionObserver(es => es.forEach(e => { on = e.isIntersecting; run(); }), { threshold: .35 }).observe(sec);
    pick(0);
  });

  /* the header sits inside a photo hero until you scroll */
  const v4hdr = $("#hdr");
  const v4over = () => {
    const v = document.querySelector('[data-view]:not([hidden])') || document.body;
    const first = v.querySelector(":scope > section");
    const photo = !!(first && first.hasAttribute("data-over"));
    v4hdr.classList.toggle("over", photo && scrollY < 24 && !$("#mnav").classList.contains("open"));
  };
  addEventListener("scroll", v4over, { passive: true });
  document.addEventListener("view", () => requestAnimationFrame(v4over));
  $("#menuBtn").addEventListener("click", () => requestAnimationFrame(v4over));
  v4over();



  /* pages: the one file preview shows one page at a time; the live site has one address per page */
  const VIEWS = $$("[data-view]").map(v => v.dataset.view);
  const SPA = VIEWS.length > 1, HOME = document.body.dataset.page || VIEWS[0];
  const META = {"home": {"t": "Optima CRM | Real Estate CRM for the UAE and the GCC", "d": "Real estate CRM with an AI assistant built in. Just ask, and Optima CRM does the work. Built for brokers, property managers and developers in the UAE."}, "lead-management": {"t": "Real Estate Lead Management in the UAE | Optima CRM", "d": "Leads from Bayut, Property Finder, Dubizzle, Facebook and Instagram ads, WhatsApp and your website, assigned to an agent the moment they arrive."}, "brokerage-platform": {"t": "CRM for Real Estate Brokerages in the UAE | Optima CRM", "d": "List once, publish to Bayut, Property Finder and Dubizzle, send sales offers and follow every deal through to commission."}, "property-management": {"t": "Property Management Software in the UAE | Optima CRM", "d": "Tenancy contracts, Ejari, post dated cheques, rent collection, renewals and maintenance for every unit, with apps for owners and tenants."}, "developer-platform": {"t": "Off Plan Sales Software for UAE Developers | Optima CRM", "d": "Live unit inventory, sales offers, reservations, SPA and Oqood, payment plans and broker commissions, so your team and your brokers see the same picture."}, "mobile-apps": {"t": "Optima CRM Apps for Agents, Owners and Tenants", "d": "The Optima CRM app for agents on iPhone and Android, an owner app for payouts and statements, and a tenant app for cheques, payments and repairs."}, "contact": {"t": "Book a Demo of Optima CRM | Pricing in AED", "d": "Book a demo of Optima CRM with our team in Dubai Silicon Oasis and get a quote in AED for the parts you use. WhatsApp +971 50 875 0960."}, "privacy-policy": {"t": "Privacy Policy | Optima CRM", "d": "How Optima CRM collects, uses and protects information on this website, in the web app and in the apps for agents, owners and tenants."}, "terms": {"t": "Terms and Conditions | Optima CRM", "d": "The terms for using Optima CRM, the real estate CRM from OptimaVentures in Dubai, its web app and its apps for agents, owners and tenants."}, "delete-account": {"t": "Delete your Optima CRM account | Optima CRM", "d": "How to ask for your Optima CRM account and its data to be deleted, for the web app and the apps for agents, owners and tenants."}};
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

  /* demo form: one design, used on the Contact page and in the side panel.
     For real estate it asks the same questions as our Facebook lead forms, so every lead is scored the same way.
     Question 1 and 2 depend on the part of Optima CRM the visitor came from; the general form is used otherwise */
  const SIZE = {
    agents: ["Number of agents?", ["Under 10", "10–50", "51–200", "200+"]],
    units: ["Units you manage?", ["Under 100", "100–500", "500–2,000", "2,000+"]],
    projects: ["Projects selling or building?", ["1–2", "3–5", "6–10", "More than 10"]],
    team: ["Team handling leads?", ["Under 10", "10–50", "51–200", "200+"]]
  };
  const CRMQ = {
    general: { q1: "Your business?", opts: ["Brokerage", "Property management", "Developer", "Individual agent", "Other business with many leads", "Something else"],
      size: a => ({ "Brokerage": "agents", "Property management": "units", "Developer": "projects", "Other business with many leads": "team", "Something else": "team" })[a] },
    "Property Management": { q1: "Which describes you?", opts: ["Property management company", "We manage our own buildings", "Facilities management company", "Brokerage with a leasing / PM team", "Something else"], size: () => "units" },
    "Brokerage Platform": { q1: "Which describes you?", opts: ["Brokerage with agents", "Individual agent", "Developer with an in-house sales team", "Property management company", "Something else"], size: () => "agents" },
    "Developer Platform": { q1: "Which describes you?", opts: ["Developer with active projects", "Preparing our first project", "Development management company", "Brokerage selling projects for developers", "Something else"], size: () => "projects" }
  };
  /* the example under "What would you like to improve?" follows the business they chose */
  const EX = {
    "Brokerage": "For example: portal leads wait too long for a call, or commissions are worked out in Excel",
    "Brokerage Platform": "For example: portal leads wait too long for a call, or commissions are worked out in Excel",
    "Property management": "For example: renewals are missed, or we hear about bounced cheques late",
    "Property Management": "For example: renewals are missed, or we hear about bounced cheques late",
    "Developer": "For example: unit holds, payment plans and broker commissions are tracked in Excel",
    "Developer Platform": "For example: unit holds, payment plans and broker commissions are tracked in Excel",
    "Individual agent": "For example: I lose track of who to call back",
    "Other business with many leads": "For example: leads from ads and portals are not followed up in time",
    "Lead Management": "For example: leads from ads and portals are not followed up in time",
    general: "For example: we lose track of portal leads, or renewals are missed"
  };
  /* shown as "10 to 50"; sent exactly as the Facebook answer ("10–50") */
  const say = v => v.replace(/(\d)–(\d)/g, "$1 to $2");
  const esc = v => v.replace(/&/g, "&amp;").replace(/"/g, "&quot;").replace(/</g, "&lt;");
  const pills = (pre, name, label, opts) => `<p class="df-l" id="${pre}-${name}l">${label}</p><div class="pills" role="radiogroup" aria-labelledby="${pre}-${name}l">` +
    opts.map(o => `<label><input type="radio" name="${name}" value="${esc(o)}" required><span>${esc(say(o))}</span></label>`).join("") + `</div><p class="err-t">Please choose one.</p>`;
  const initForm = w => {
    const form = $("form", w), sub = $("[data-sub]", w), asked = $("[data-asked]", w), modv = $("[data-modv]", w);
    const radios = $$('input[name="interest"]', w), q1 = $("[data-q1]", w), q2 = $("[data-q2]", w);
    const pre = $('input[name="name"]', w).id.split("-")[0];
    const co = $('input[name="company"]', w), tg = $(".more-tg", w), more = $(".more", w);
    let plat = "general", mod = "";
    const msg = $('textarea[name="message"]', w);
    const setEx = () => {
      const a = ($('input[name="q1"]:checked', w) || {}).value;
      msg.placeholder = EX[plat !== "general" ? plat : (a || mod)] || EX.general;
    };
    const check = f => {
      if (f.closest("[hidden]")) { f.classList.remove("err"); return true; }
      let ok;
      if (f.hasAttribute("data-radio")) ok = !!$("input[type=radio]:checked", f);
      else { const el = $("input[required]", f); ok = !el || (el.value.trim() !== "" && el.checkValidity()); }
      f.classList.toggle("err", !ok); return ok;
    };
    const drawQ2 = () => {
      const a = ($('input[name="q1"]:checked', w) || {}).value, k = plat === "general" ? (a ? CRMQ.general.size(a) : null) : CRMQ[plat].size(), had = ($('input[name="q2"]:checked', w) || {}).value;
      if (!k) { q2.hidden = true; q2.innerHTML = ""; q2.removeAttribute("data-k"); return; }
      q2.hidden = false;
      if (q2.dataset.k === k) return;
      q2.dataset.k = k; q2.innerHTML = pills(pre, "q2", SIZE[k][0], SIZE[k][1]);
      const keep = had && $$('input[name="q2"]', q2).find(x => x.value === had); if (keep) keep.checked = true;
    };
    const drawQ1 = () => {
      q1.innerHTML = pills(pre, "q1", CRMQ[plat].q1, CRMQ[plat].opts); q1.classList.remove("err");
      $$('input[name="q1"]', q1).forEach(r => r.addEventListener("change", () => { q1.classList.remove("err"); drawQ2(); setEx(); }));
      q2.removeAttribute("data-k"); drawQ2();
    };
    const showSub = () => {
      const crm = (radios.find(r => r.checked) || {}).value === "Optima CRM";
      sub.hidden = !crm;
      /* real estate: the company name is one of the questions, and size is asked above, so the optional extras step aside */
      co.required = crm; $("[data-coo]", w).hidden = crm; $("[data-col]", w).textContent = crm ? "Company name" : "Company";
      if (!crm) co.closest(".field").classList.remove("err");
      tg.hidden = crm; if (crm) { more.hidden = true; tg.setAttribute("aria-expanded", "false"); }
    };
    const setModule = m => {
      modv.value = m || ""; $("[data-mod]", w).textContent = m || ""; asked.hidden = !m;
      const p = CRMQ[m] ? m : "general";
      mod = m || "";
      if (p !== plat || !q1.innerHTML) { plat = p; drawQ1(); }
      setEx();
      /* the Book a demo page shows the chosen part on its buttons too */
      if (!w.closest("dialog")) $$("[data-pick]").forEach(b => b.setAttribute("aria-pressed", b.dataset.pick === mod ? "true" : "false"));
    };
    form.addEventListener("change", e => { const f = e.target.closest(".field"); if (f && f.classList.contains("err")) check(f); });
    $$(".field input", w).forEach(i => i.addEventListener("input", () => { const f = i.closest(".field"); if (f.classList.contains("err")) check(f); }));
    radios.forEach(r => r.addEventListener("change", () => { r.closest(".field").classList.remove("err"); showSub(); }));
    $("[data-modx]", w).addEventListener("click", () => setModule(""));
    tg.addEventListener("click", () => { const o = more.hidden; more.hidden = !o; tg.setAttribute("aria-expanded", o); if (o) $("select", more).focus(); });
    setModule("");
    showSub();  /* on this site the business is always real estate, so its questions show from the start */
    const wa = d => "https://wa.me/971508750960?text=" + encodeURIComponent("Hello, I would like a demo of Optima CRM" + (d.module ? " (" + d.module + ")" : "") + ". My name is " + (d.name || "") + ".");
    const submit = async () => {
      const bad = $$(".field", form).filter(f => !check(f));
      if (bad.length) { const el = $("input:not([type=hidden])", bad[0]); if (el) el.focus(); return; }
      const d = Object.fromEntries(new FormData(form).entries());
      const trap = d.website; delete d.website;
      if (d.interest === "Optima CRM") {
        d.platform = plat; d.business_q = CRMQ[plat].q1;
        if (d.q2) d.size_q = SIZE[q2.dataset.k][0];
        delete d.team_size; delete d.location;
      } else ["q1", "q2", "role", "start"].forEach(k => delete d[k]);
      Object.keys(d).forEach(k => { if (d[k] === "") delete d[k]; });
      d.form = w.closest("dialog") ? "demo panel" : "demo page";
      const btn = $(".df-go", form); btn.disabled = true; btn.textContent = "Sending";
      /* a filled honeypot means a bot: show success and send nothing */
      const res = trap ? "sent" : await sendLead(d);
      btn.disabled = false; btn.textContent = "Book my demo";
      if (res === "failed") { $("[data-badwa]", w).href = wa(d); w.classList.add("bad"); $(".df-state.bad", w).focus(); return; }
      const first = String(d.name || "").trim().split(" ")[0];
      $("[data-okt]", w).textContent = "Thank you" + (first ? ", " + first : "");
      $("[data-okp]", w).textContent = (d.interest === "Optima CRM" ? "A product specialist will call you within one working day to book your walkthrough." : "Your request is with our Dubai team.") + (res === "preview" ? " (Preview: the form is not connected yet, so nothing was sent.)" : "");
      $("[data-okwa]", w).href = wa(d);
      w.classList.remove("bad"); w.classList.add("ok"); $(".df-state.ok", w).focus();
      form.reset(); setModule(""); drawQ1(); showSub();
    };
    form.addEventListener("submit", e => { e.preventDefault(); submit(); });
    $("[data-retry]", w).addEventListener("click", () => { w.classList.remove("bad"); submit(); });
    $("[data-again]", w).addEventListener("click", () => { w.classList.remove("ok"); (radios[0].closest("[hidden]") ? $('input[name="name"]', w) : radios[0]).focus(); });
    return {
      w,
      set(interest, module) {
        w.classList.remove("ok", "bad");
        const r = radios.find(x => x.value === interest);
        if (r) { r.checked = true; r.closest(".field").classList.remove("err"); }
        showSub();
        setModule(module || "");
      },
      focus() { const r = radios.find(x => x.checked); (r ? $('input[name="name"]', w) : radios[0]).focus(); }
    };
  };
  const forms = Object.fromEntries($$("[data-dfw]").map(w => [w.closest("dialog") ? "panel" : "page", initForm(w)]));

  /* Book a demo page: "What would you like to see?" sets the part, so the form asks that part's questions */
  $$("[data-pick]").forEach(b => b.addEventListener("click", () => {
    const off = b.getAttribute("aria-pressed") === "true";
    forms.page.set("Optima CRM", off ? "" : b.dataset.pick);
    /* on phones the form sits below, so bring it up */
    const f = $(".fpanel", views.contact);
    if (!off && f.getBoundingClientRect().top > innerHeight * .6) f.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" });
  }));
  const PAGE_MODULE = { "lead-management": "Lead Management", "brokerage-platform": "Brokerage Platform", "property-management": "Property Management", "developer-platform": "Developer Platform" };
  /* every demo button opens the side panel; the Contact link still goes to the Contact page */
  const dw = $("#dw");
  const openPanel = () => {
    if (dw.open) return;
    document.documentElement.classList.add("dw-open");
    if (dw.showModal) dw.showModal(); else dw.setAttribute("open", "");
    forms.panel.focus();
  };
  const closePanel = () => { if (dw.open) dw.close(); };
  dw.addEventListener("close", () => document.documentElement.classList.remove("dw-open"));
  $("#dwX").addEventListener("click", closePanel);
  dw.addEventListener("click", e => { if (e.target === dw) closePanel(); });
  document.addEventListener("click", e => {
    const a = e.target.closest('a[href="#contact"], a[data-demo]'); if (!a) return;
    if (a.closest(".ft") || (a.closest(".mnav") && !a.classList.contains("btn"))) return;
    e.preventDefault(); closeMenu();
    /* every request on this site is about Optima CRM; a button on a part's page asks about that part */
    const interest = "Optima CRM", module = a.dataset.module || PAGE_MODULE[page] || "";
    if (page === "contact") { forms.page.set(interest, module); $(".fpanel", views.contact).scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" }); forms.page.focus(); return; }
    if (forms.panel.w.classList.contains("ok")) forms.panel.w.classList.remove("ok");
    forms.panel.set(interest, module);
    openPanel();
  });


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
