{
  /* demo requests go to our own server (LEAD_URL), which adds the Optima CRM user and source and sends the lead to Optima CRM.
     The CRM details never reach the browser. The build sets LEAD_URL for the live site; in the one file preview it is empty, so nothing is sent */
  const LEAD_URL = "/api/lead";
  /* newsletter sign ups are not leads (the CRM needs a name), so they have their own address. Leave as is until there is a list to send them to */
  const NEWSLETTER_URL = "YOUR_NEWSLETTER_URL_HERE";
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
  const send = async data => {
    if (!NEWSLETTER_URL.startsWith("http")) { console.warn("Newsletter address not set: request not sent", data); return "preview"; }
    return post(NEWSLETTER_URL, data);
  };
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const ease = t => 1 - Math.pow(1 - t, 3);
  const lerp = (a, b, t) => a + (b - a) * t;
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const desk = matchMedia("(min-width: 900px)");
  const SLANT = 0.306;
  const hdr = $("#hdr");
  const hdH = () => hdr.offsetHeight;

  /* clocks */
  const tick = () => $$("time[data-tz]").forEach(t => { try { t.textContent = new Intl.DateTimeFormat("en-GB", { hour: "2-digit", minute: "2-digit", timeZone: t.dataset.tz }).format(new Date()); } catch (e) {} });
  tick(); setInterval(tick, 30000);

  /* header and menu */
  const mb = $("#menuBtn"), mn = $("#mnav");
  const closeMenu = () => { mn.classList.remove("open"); mb.setAttribute("aria-expanded", "false"); mb.setAttribute("aria-label", "Open menu"); };
  mb.addEventListener("click", () => { const o = mn.classList.toggle("open"); mb.setAttribute("aria-expanded", o); mb.setAttribute("aria-label", o ? "Close menu" : "Open menu"); req(); });

  /* slanted windows follow the logo's angle */
  const setSlants = () => $$(".sl, [data-slant]").forEach(el => { if (el.offsetParent !== null) el.style.setProperty("--s", Math.round(el.offsetHeight * SLANT) + "px"); });
  const ro = "ResizeObserver" in window ? new ResizeObserver(() => { setSlants(); req(); }) : null;
  if (ro) $$(".sl, [data-slant]").forEach(el => ro.observe(el));
  let io = null;
  const watch = () => {
    const els = $$(".rv:not(.in)").filter(el => el.offsetParent !== null);
    if (reduce || !("IntersectionObserver" in window)) { els.forEach(el => el.classList.add("in")); return; }
    if (!io) io = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } }), { rootMargin: "0px 0px -12% 0px" });
    els.forEach(el => io.observe(el));
  };

  /* every page: the hero's blade opens across the screen and carries you into the blue section */
  const blades = $$("[data-bh]").map(sec => {
    const poster = $(".poster", sec);
    return { sec, stage: $(".bh-stage", sec), cover: $(".bh-cover", sec), next: $(".bh-next", sec), body: $(".bh-next > .wrap", sec), poster, blade: $(".p-blade", poster), dot: $(".p-dot", poster), obj: $(".p-obj", poster), fade: [...poster.children].filter(c => !c.classList.contains("p-vis")) };
  });
  const bhReset = b => [b.cover, b.next, b.dot, b.obj, b.blade, ...b.fade].forEach(el => el.removeAttribute("style"));
  const bhUpdate = b => {
    if (!b.sec.classList.contains("pin") || b.sec.offsetParent === null) return;
    const r = b.sec.getBoundingClientRect(), H = b.stage.offsetHeight;
    const p = clamp((hdH() - r.top) / (r.height - H));
    const sr = b.stage.getBoundingClientRect(), br = b.blade.getBoundingClientRect();
    const W = sr.width, x0 = br.left - sr.left, y0 = br.top - sr.top, bw = br.width, bhh = br.height, s0 = bhh * SLANT;
    const e = ease(clamp(p / 0.72)), s1 = H * SLANT;
    const top = lerp(y0, 0, e), bot = lerp(y0 + bhh, H, e);
    const TL = lerp(x0 + s0, 0, e), TR = lerp(x0 + bw, W + s1 + 2, e);
    const BL = lerp(x0, -s1 - 2, e), BR = lerp(x0 + bw - s0, W + 2, e);
    b.cover.style.opacity = ease(clamp(p / 0.2));
    b.blade.style.opacity = 1 - clamp(p / 0.2);
    b.cover.style.clipPath = `polygon(${TL}px ${top}px, ${TR}px ${top}px, ${BR}px ${bot}px, ${BL}px ${bot}px)`;
    const o = 1 - clamp(p / 0.14);
    b.fade.forEach(el => { el.style.opacity = o; el.style.transform = `translateY(${-36 * (1 - o)}px)`; });
    b.dot.style.opacity = 1 - clamp((p - 0.04) / 0.22);
    b.dot.style.transform = `translate(${-80 * e}px, ${-40 * e}px) scale(${1 - 0.4 * e})`;
    b.obj.style.opacity = 1 - clamp((p - 0.12) / 0.3);
    b.obj.style.transform = `translateY(${-140 * e}px)`;
    const q = clamp((p - 0.58) / 0.28);
    b.next.style.opacity = q; b.next.style.visibility = q > 0 ? "visible" : "hidden";
    b.next.style.transform = `translateY(${28 * (1 - q)}px)`;
    if (q > 0.5) b.next.classList.add("shown");
  };
  /* if the blue section would not fit on a short screen, that page falls back to a normal scroll */
  const bhFit = () => {
    const on = desk.matches && !reduce;
    blades.forEach(b => {
      if (!on || b.sec.offsetParent === null) return;
      b.sec.classList.add("pin");
      if (b.body.offsetHeight > b.stage.offsetHeight - 32) { b.sec.classList.remove("pin"); bhReset(b); }
    });
  };

  /* solution pages: one pinned stage, each screen cuts in at the blade's angle */
  const stories = $$("[data-ms]").map(sec => {
    const st = { sec, scene: $(".ms-scene", sec), beats: $$(".ms-beat", sec), layers: $$(".ms-layer", sec), rail: $$(".ms-rail button", sec), railEl: $(".ms-rail", sec), idx: 0 };
    st.go = (k, smooth) => {
      const top = sec.getBoundingClientRect().top + scrollY - hdH(), len = sec.offsetHeight - st.scene.closest(".ms-stage").offsetHeight;
      const n = st.layers.length;
      window.scrollTo({ top: top + len * (k / n + (k ? 0.1 / n * 4 : 0)), behavior: smooth && !reduce ? "smooth" : "instant" });
    };
    st.rail.forEach((b, k) => b.addEventListener("click", () => { if (sec.classList.contains("pin")) st.go(k, true); }));
    return st;
  });
  const msMode = (st, on) => {
    st.sec.classList.toggle("pin", on);
    st.sec.style.height = on ? (100 + st.layers.length * 85) + "vh" : "";
    st.layers.forEach((l, k) => {
      if (on) { if (l.parentNode !== st.scene) st.scene.appendChild(l); }
      else { l.style.clipPath = ""; const im = l.querySelector(":scope > img"); if (im) im.style.transform = ""; st.beats[k].appendChild(l); }
    });
    if (on) { st.beats.forEach((b, k) => b.classList.toggle("on", k === 0)); st.rail.forEach((b, k) => b.classList.toggle("on", k === 0)); st.idx = 0; }
    else st.beats.forEach(b => b.classList.add("on"));
  };
  const msUpdate = st => {
    if (!st.sec.classList.contains("pin") || st.sec.offsetParent === null) return;
    const stage = st.scene.closest(".ms-stage"), r = st.sec.getBoundingClientRect();
    const p = clamp((hdH() - r.top) / (r.height - stage.offsetHeight));
    st.railEl.style.setProperty("--p", p.toFixed(4));
    const W = st.scene.clientWidth, H = st.scene.clientHeight, s = H * SLANT, n = st.layers.length;
    st.layers.forEach((l, k) => {
      const im = l.querySelector(":scope > img");
      if (k === 0) { if (im) im.style.transform = `scale(${1.05 - 0.05 * clamp(p * n)})`; return; }
      const t = ease(clamp((p - k / n + 0.02) / (0.36 / n)));
      const Lb = lerp(W + 1, -s - 1, t), Lt = Lb + s;
      l.style.clipPath = t >= 1 ? "none" : `polygon(${Lt}px 0, ${W + s + 2}px 0, ${W + s + 2}px ${H}px, ${Lb}px ${H}px)`;
      if (im) im.style.transform = `scale(${1.05 - 0.05 * clamp((p - k / n) * n)})`;
    });
    const i = Math.min(n - 1, Math.floor((p + 0.14 / n) * n));
    if (i !== st.idx) { st.idx = i; st.beats.forEach((b, k) => b.classList.toggle("on", k === i)); st.rail.forEach((b, k) => b.classList.toggle("on", k === i)); }
  };

  /* product pages: how the work moves. Every step can be read at once; when a flow comes into view its line draws in, then a pulse travels along it while it stays on screen */
  const rails = $$("[data-fl]").map(fl => {
    const w = $(".fl-w", fl), items = $$(".fl-r > li", fl);
    items.forEach((li, i) => li.style.setProperty("--i", i));
    const mk = c => { const e = document.createElement("span"); e.className = c; e.setAttribute("aria-hidden", "true"); w.appendChild(e); return e; };
    return { fl, w, items, ln: mk("fl-ln"), fill: mk("fl-fl"), dot: mk("fl-dot") };
  });
  const flMeasure = r => {
    if (r.fl.offsetParent === null) return false;
    const b = r.w.getBoundingClientRect();
    const c = r.items.map(li => { const e = $(".fl-i", li).getBoundingClientRect(); return [e.left - b.left + e.width / 2, e.top - b.top + e.height / 2]; });
    const [x0, y0] = c[0], [x1, y1] = c[c.length - 1], v = Math.abs(x1 - x0) < 4;
    const box = v ? { left: x0 - 1 + "px", top: y0 + "px", width: "2px", height: y1 - y0 + "px" } : { left: x0 + "px", top: y0 - 1 + "px", width: x1 - x0 + "px", height: "2px" };
    Object.assign(r.ln.style, box); Object.assign(r.fill.style, box);
    r.fl.classList.toggle("v", v);
    [["--x0", x0], ["--y0", y0], ["--x1", x1], ["--y1", y1]].forEach(([k, n]) => r.dot.style.setProperty(k, n + "px"));
    return true;
  };
  const flShow = r => { if (flMeasure(r)) requestAnimationFrame(() => r.fl.classList.add("lit")); };
  const flAll = () => rails.forEach(r => { if (r.fl.offsetParent !== null) flMeasure(r); });
  if ("IntersectionObserver" in window && !reduce) {
    const fio = new IntersectionObserver(es => es.forEach(en => {
      const r = rails.find(x => x.fl === en.target);
      r.fl.classList.toggle("live", en.isIntersecting);
      if (en.isIntersecting) flShow(r);
    }), { threshold: 0.25 });
    rails.forEach(r => fio.observe(r.fl));
  } else rails.forEach(r => { r.fl.classList.add("lit"); flMeasure(r); });
  addEventListener("resize", () => rails.forEach(flMeasure));

  /* product pages, problems it solves: drag the slash, or use the arrow keys, to compare the usual way with the product */
  $$("[data-cmp]").forEach(c => {
    const k = $(".cmp-k", c);
    let p = 50, drag = false;
    const set = (v, used) => {
      p = Math.max(2, Math.min(98, v));
      c.style.setProperty("--p", p.toFixed(2));
      k.setAttribute("aria-valuenow", String(Math.round(p)));
      k.setAttribute("aria-valuetext", p < 35 ? "Mostly the product" : p > 65 ? "Mostly the usual way" : "Half and half");
      if (used) c.classList.add("used");
    };
    const at = e => { const r = c.getBoundingClientRect(), s = r.height * SLANT; return (e.clientX - r.left - s / 2 + (e.clientY - r.top) * SLANT) / r.width * 100; };
    c.addEventListener("dragstart", e => e.preventDefault());
    c.addEventListener("pointerdown", e => { if (e.button > 0) return; drag = true; try { c.setPointerCapture(e.pointerId); } catch (_) {} set(at(e), true); });
    c.addEventListener("pointermove", e => { if (drag) set(at(e), true); });
    ["pointerup", "pointercancel", "lostpointercapture"].forEach(t => c.addEventListener(t, () => { drag = false; }));
    k.addEventListener("keydown", e => {
      const d = { ArrowLeft: -5, ArrowDown: -5, ArrowRight: 5, ArrowUp: 5, PageDown: -20, PageUp: 20 }[e.key];
      if (d) { e.preventDefault(); set(p + d, true); }
      else if (e.key === "Home" || e.key === "End") { e.preventDefault(); set(e.key === "Home" ? 0 : 100, true); }
    });
    /* a short nudge the first time it comes into view, so it is clear the slash moves */
    if (!reduce && "IntersectionObserver" in window) {
      const o = new IntersectionObserver(es => {
        if (!es[0].isIntersecting) return;
        o.disconnect();
        const t0 = performance.now();
        const step = t => { if (c.classList.contains("used")) return; const q = Math.min(1, (t - t0) / 1200); set(50 + Math.sin(q * Math.PI * 2) * 8); if (q < 1) requestAnimationFrame(step); };
        setTimeout(() => requestAnimationFrame(step), 300);
      }, { threshold: 0.6 });
      o.observe(c);
    }
  });

  /* product pages: every part in one scroll. The bar of part names follows you, marks the part you are reading and fills as you go */
  const chs = $$("[data-prt]").map(box => {
    const links = $$(".prt-rail a", box), rail = $(".prt-rail", box), parts = links.map(a => document.getElementById(a.getAttribute("href").split("#").pop()));
    let cur = -1;
    const upd = () => {
      if (box.offsetParent === null) return;
      const line = innerHeight * 0.4;
      let k = 0;
      parts.forEach((el, i) => { if (el && el.getBoundingClientRect().top < line) k = i; });
      const r = box.getBoundingClientRect();
      box.style.setProperty("--chp", Math.min(1, Math.max(0, (line - r.top) / r.height)).toFixed(3));
      if (k === cur) return;
      cur = k;
      links.forEach((a, i) => { a.classList.toggle("on", i === k); if (i === k) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current"); });
      /* on a phone the bar scrolls sideways, so keep the current part in view */
      const a = links[k];
      if (rail.scrollWidth > rail.clientWidth + 4) rail.scrollTo({ left: a.offsetLeft - (rail.clientWidth - a.offsetWidth) / 2, behavior: reduce ? "auto" : "smooth" });
    };
    return { box, parts, upd };
  });
  const chUpd = () => chs.forEach(c => c.upd());
  addEventListener("scroll", chUpd, { passive: true });
  addEventListener("resize", chUpd);

  /* product tours: a button appears only when the video file exists */
  const vd = $("#vd"), vdV = $("#vdV"), vdT = $("#vdT");
  [...new Set($$(".ms-play").map(b => b.dataset.video))].forEach(u => {
    fetch(u, { method: "HEAD" }).then(r => { if (r.ok && /video/.test(r.headers.get("content-type") || "")) $$(`.ms-play[data-video="${u}"]`).forEach(b => { b.hidden = false; }); }).catch(() => {});
  });
  $$(".ms-play").forEach(b => b.addEventListener("click", () => {
    vdV.src = b.dataset.video; vdT.textContent = b.dataset.title || "";
    if (vd.showModal) vd.showModal(); else vd.setAttribute("open", "");
    vdV.play().catch(() => {});
  }));
  const vdClose = () => { vdV.pause(); vdV.removeAttribute("src"); vdV.load(); if (vd.open) vd.close(); };
  $("#vdX").addEventListener("click", vdClose);
  vd.addEventListener("click", e => { if (e.target === vd) vdClose(); });
  vd.addEventListener("close", () => { vdV.pause(); });

  /* leadership: each note opens as a letter */
  const letter = $("#letter");
  if (letter) {
  $$(".ld-open").forEach(b => b.addEventListener("click", () => {
    const ld = b.closest(".ld");
    $("#ltN").textContent = $("h3", ld).textContent;
    $("#ltR").textContent = $(".ld-r", ld).textContent + ", OptimaVentures";
    $("#ltS").textContent = $("h3", ld).textContent;
    const body = $("#ltB"); body.textContent = ""; body.appendChild($("template", ld).content.cloneNode(true));
    if (letter.showModal) letter.showModal(); else letter.setAttribute("open", "");
  }));
  $("#ltX").addEventListener("click", () => letter.close());
  letter.addEventListener("click", e => { if (e.target === letter) letter.close(); });
  }

  /* pages */
  const VIEWS = $$("[data-view]").map(v => v.dataset.view);
  const SPA = VIEWS.length > 1, HOME = document.body.dataset.page || VIEWS[0];
  const META = {"home": {"t": "Optima CRM | Real Estate CRM for the UAE and the GCC", "d": "Real estate CRM for brokerages, property managers and developers: portal and Facebook leads, listings, deals, tenancies, Ejari, cheques and off plan sales."}, "lead-management": {"t": "Real Estate Lead Management in the UAE | Optima CRM", "d": "Leads from Bayut, Property Finder, Dubizzle, Facebook and Instagram ads, WhatsApp and your website, assigned to an agent the moment they arrive."}, "brokerage-platform": {"t": "CRM for Real Estate Brokerages in the UAE | Optima CRM", "d": "List once, publish to Bayut, Property Finder and Dubizzle, send sales offers and follow every deal through to commission."}, "property-management": {"t": "Property Management Software in the UAE | Optima CRM", "d": "Tenancy contracts, Ejari, post dated cheques, rent collection, renewals and maintenance for every unit, with apps for owners and tenants."}, "developer-platform": {"t": "Off Plan Sales Software for UAE Developers | Optima CRM", "d": "Live unit inventory, sales offers, reservations, SPA and Oqood, payment plans and broker commissions, so your team and your brokers see the same picture."}, "mobile-apps": {"t": "Optima CRM Apps for Agents, Owners and Tenants", "d": "The Optima CRM app for agents on iPhone and Android, an owner app for payouts and statements, and a tenant app for cheques, payments and repairs."}, "contact": {"t": "Book a Demo of Optima CRM | Pricing in AED", "d": "Book a demo of Optima CRM with our team in Dubai Silicon Oasis and get a quote in AED for the parts you use. WhatsApp +971 50 875 0960."}};
  const metaD = $('meta[name="description"]');
  const views = Object.fromEntries(VIEWS.map(v => [v, $(`[data-view="${v}"]`)]));
  let page = null;
  const modes = () => {
    const on = desk.matches && !reduce;
    blades.forEach(b => { b.sec.classList.toggle("pin", on); if (!on) bhReset(b); });
    stories.forEach(st => msMode(st, on));
  };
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
      setSlants(); watch(); bhFit(); jrSize(); flAll(); chUpd();
    }
    if (anchor) requestAnimationFrame(() => {
      /* a link to one part of a product lands on that part, below the bar of part names */
      if (anchor.classList.contains("prt")) {
        const go = smooth => { anchor.scrollIntoView({ behavior: smooth ? "smooth" : "auto" }); chUpd(); };
        go(!changed && !reduce);
        /* the browser jumps to the anchor again when the page finishes loading, so land on the part once more */
        if (document.readyState !== "complete") addEventListener("load", () => requestAnimationFrame(() => go(false)), { once: true });
        return;
      }
      const st = anchor.classList.contains("ms-beat") && stories.find(s => s.sec.contains(anchor) && s.sec.classList.contains("pin"));
      if (st) st.go(st.beats.indexOf(anchor), !changed);
      else anchor.scrollIntoView({ behavior: changed || reduce ? "auto" : "smooth" });
    });
    else if (SPA) window.scrollTo(0, 0);
    closeMenu();
    req();
  };
  window.addEventListener("hashchange", route);

  /* team directory: a filter appears once the team is large enough */
  const rows = $$("#dir tbody tr[data-team]"), teams = [...new Set(rows.map(r => r.dataset.team))], dirF = $("#dirF");
  if (rows.length > 8 && teams.length > 1) {
    dirF.hidden = false;
    ["Everyone"].concat(teams).forEach((t, i) => { const b = document.createElement("button"); b.type = "button"; b.textContent = t; b.setAttribute("aria-pressed", i ? "false" : "true"); dirF.appendChild(b); });
    $$("button", dirF).forEach(b => b.addEventListener("click", () => {
      $$("button", dirF).forEach(x => x.setAttribute("aria-pressed", x === b));
      rows.forEach(r => { r.hidden = !(b.textContent === "Everyone" || r.dataset.team === b.textContent); });
    }));
  }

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
    let plat = "general";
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
      $$('input[name="q1"]', q1).forEach(r => r.addEventListener("change", () => { q1.classList.remove("err"); drawQ2(); }));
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
      if (p !== plat || !q1.innerHTML) { plat = p; drawQ1(); }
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
    if (a.closest(".nav, .ft-main") || (a.closest(".mnav") && !a.classList.contains("btn"))) return;
    e.preventDefault(); closeMenu();
    /* every request on this site is about Optima CRM; a button on a part's page asks about that part */
    const interest = "Optima CRM", module = a.dataset.module || PAGE_MODULE[page] || "";
    if (page === "contact") { forms.page.set(interest, module); $(".fpanel", views.contact).scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" }); forms.page.focus(); return; }
    if (forms.panel.w.classList.contains("ok")) forms.panel.w.classList.remove("ok");
    forms.panel.set(interest, module);
    openPanel();
  });

  /* client quotes: arrows move one card at a time and switch off at either end */
  $$("[data-tq]").forEach(w => {
    const row = $(".tq-row", w), [pv, nx] = $$(".tq-nav button", w);
    if (!row || !pv) return;
    const step = () => (row.firstElementChild ? row.firstElementChild.offsetWidth + 24 : row.clientWidth);
    const sync = () => { const max = row.scrollWidth - row.clientWidth - 2; pv.disabled = row.scrollLeft <= 2; nx.disabled = row.scrollLeft >= max; $(".tq-nav", w).hidden = max <= 0; };
    pv.addEventListener("click", () => row.scrollBy({ left: -step(), behavior: reduce ? "instant" : "smooth" }));
    nx.addEventListener("click", () => row.scrollBy({ left: step(), behavior: reduce ? "instant" : "smooth" }));
    row.addEventListener("scroll", sync, { passive: true }); addEventListener("resize", sync); sync();
  });

  /* back to top */
  $("#toTop").addEventListener("click", () => { window.scrollTo({ top: 0, behavior: reduce ? "instant" : "smooth" }); $(".logo").focus({ preventScroll: true }); });

  /* newsletter */
  const sub = $("#subForm");
  if (sub) {
  sub.addEventListener("submit", async e => {
    e.preventDefault();
    if (!sub.checkValidity()) { sub.reportValidity(); return; }
    const res = await send({ email: sub.email.value, source: CRM_SOURCE, type: "newsletter" });
    $("#subNote").textContent = res === "failed" ? "Could not subscribe right now. Please try again later." : res === "preview" ? "Preview: the form is not connected yet, so nothing was sent." : "Thank you. You are on the list.";
    if (res === "sent") sub.reset();
  });
  }

  /* hero notes: each new note comes out of the logo's dot; the two before it move down, the oldest fades out */
  const notes = $$(".p-notes").map(ul => ({ ul, poster: ul.closest(".poster"), use: $(".p-dot use", ul.closest(".poster")), items: $$("li", ul), k: 0 }));
  const noteList = n => (n.poster.dataset.st && desk.matches) ? n.items.filter(li => li.dataset.st === n.poster.dataset.st) : n.items;
  const noteSize = n => { const h = Math.max(...n.items.map(li => li.offsetHeight)); if (h > 0) n.ul.style.setProperty("--nh", h + "px"); };
  const noteShow = (n, l) => {
    const L = l.length, slots = [...new Set([l[n.k % L], l[(n.k + 1) % L], l[(n.k + 2) % L]])];
    n.items.forEach(li => {
      const at = slots.indexOf(li);
      if (at === -1) { li.className = li.classList.contains("n2") || li.classList.contains("gone") ? "gone" : ""; return; }
      if (at === 0 && !li.classList.contains("n0") && !li.classList.contains("n1")) { li.className = ""; li.style.transition = "none"; void li.offsetWidth; li.style.transition = ""; }
      li.className = "n" + at;
    });
    if (n.use) n.use.setAttribute("href", "#ni-" + slots[0].dataset.ic);
  };
  const resetNotes = n => { n.k = 0; const l = noteList(n); if (l.length) noteShow(n, l); noteSize(n); };
  notes.forEach(resetNotes);
  if (!reduce) setInterval(() => notes.forEach(n => {
    if (document.hidden || n.poster.offsetParent === null) return;
    const r = n.poster.getBoundingClientRect(), lo = $(".p-low", n.poster);
    if (r.bottom < 0 || r.top > innerHeight || (lo && parseFloat(lo.style.opacity || "1") < 0.5)) return;
    const l = noteList(n); if (l.length < 2) return;
    n.k = (n.k - 1 + l.length) % l.length; noteShow(n, l);
  }), 3600);
  addEventListener("resize", () => notes.forEach(noteSize));
  if (document.fonts) document.fonts.ready.then(() => notes.forEach(noteSize));
  /* home hero: Real estate or Sports academy switches the screens and the notes */
  $$(".p-tg").forEach(g => {
    const poster = g.closest(".poster");
    $$("button", g).forEach(b => b.addEventListener("click", () => {
      if (poster.dataset.st === b.dataset.st) return;
      poster.dataset.st = b.dataset.st;
      $$("button", g).forEach(x => x.setAttribute("aria-pressed", String(x === b)));
      notes.filter(n => n.poster === poster).forEach(resetNotes);
    }));
  });

  /* how we work: the line fills as you scroll and each stage lights up when the line reaches it */
  const jr = $$("[data-jrny]").map(ol => ({ ol, steps: $$(".j-step", ol) }));
  const jrSize = () => jr.forEach(j => {
    if (j.ol.offsetParent === null) return;
    const a = $(".ico", j.steps[0]).getBoundingClientRect(), z = $(".ico", j.steps[j.steps.length - 1]).getBoundingClientRect();
    j.w = Math.round(z.left - a.left); j.h = Math.round(z.top - a.top);
    j.ol.style.setProperty("--jw", j.w + "px"); j.ol.style.setProperty("--jh", j.h + "px");
  });
  const jrUpdate = j => {
    if (j.ol.offsetParent === null) return;
    if (j.w === undefined) jrSize();
    const r = j.ol.getBoundingClientRect(), vh = innerHeight;
    const p = reduce ? 1 : j.h > 40 ? clamp((vh * 0.62 - r.top - 23) / j.h) : clamp((vh * 0.85 - r.top) / (vh * 0.45));
    j.ol.style.setProperty("--jp", p.toFixed(3));
    const n = j.steps.length - 1;
    j.steps.forEach((st, k) => st.classList.toggle("on", p >= k / n - 0.02));
  };

  /* the phone bar and the corner WhatsApp button appear once the hero's buttons are out of view */
  const mbar = $("#mbar"), fwa = $("#fwa");
  const bars = () => {
    const v = views[page]; if (!v || !mbar) return;
    const cta = $(".p-cta", v), lo = cta && cta.closest(".p-low");
    let past;
    if (cta) { const r = cta.getBoundingClientRect(); past = r.bottom < hdH() + 8 || r.top > innerHeight - 72 || parseFloat((lo && lo.style.opacity) || "1") < 0.3; }
    else past = scrollY > innerHeight * 0.5;
    const fc = $$(".ft-close").find(e => e.offsetParent !== null);
    const end = fc ? fc.getBoundingClientRect().top < innerHeight - 24 : false;
    const on = page !== "contact" && past && !end && !mn.classList.contains("open");
    mbar.classList.toggle("on", on); fwa.classList.toggle("on", on);
  };

  /* one scroll loop: read first, then write */
  let raf = 0;
  const frame = () => { raf = 0; hdr.classList.toggle("scrolled", scrollY > 4); blades.forEach(bhUpdate); stories.forEach(msUpdate); jr.forEach(jrUpdate); bars(); };
  function req() { if (!raf) raf = requestAnimationFrame(frame); }
  addEventListener("scroll", req, { passive: true });
  addEventListener("resize", () => { setSlants(); bhFit(); jrSize(); req(); });
  desk.addEventListener("change", () => { modes(); setSlants(); req(); });
  modes();
  route();
  if (document.fonts) document.fonts.ready.then(() => { jrSize(); req(); });
}
