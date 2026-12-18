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
