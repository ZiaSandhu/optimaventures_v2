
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

