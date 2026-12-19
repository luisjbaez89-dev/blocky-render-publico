/* Librería de animación de Blocky y de los mundos (se incrusta en cada escena).
   Todo es función del tiempo de la línea de tiempo: sin Math.random ni relojes. */
window.BL = (function () {
  const O = {
    armL: "136 300", armR: "464 300", feet: "300 556", eyes: "300 270",
    browL: "238 227", browR: "362 227", legL: "218 470", legR: "382 470",
  };
  const q = (P, id) => "#" + P + id;
  const MOUTH_D = [
    "M262 330 Q300 346 338 330 Q300 352 262 330Z",
    "M268 326 Q300 338 332 326 Q300 354 268 326Z",
    "M262 322 Q300 334 338 322 Q300 372 262 322Z",
    "M256 318 Q300 328 344 318 Q300 394 256 318Z",
  ];
  // pseudoaleatorio determinista
  const rnd = (i) => { const x = Math.sin(i * 12.9898 + 78.233) * 43758.5453; return x - Math.floor(x); };

  const arm = (tl, P, side, rot, t, dur, ease) =>
    tl.to(q(P, "arm" + side), { rotation: rot, svgOrigin: O["arm" + side], duration: dur || 0.3, ease: ease || "power2.inOut" }, t);
  const brows = (tl, P, t, y, rotL, rotR, dur) => {
    tl.to(q(P, "browL"), { y: y, rotation: rotL || 0, svgOrigin: O.browL, duration: dur || 0.18, ease: "power2.out" }, t);
    tl.to(q(P, "browR"), { y: y, rotation: rotR || 0, svgOrigin: O.browR, duration: dur || 0.18, ease: "power2.out" }, t + 0.03);
  };
  const squash = (tl, P, t, sy, sx, dur, ease) =>
    tl.to(q(P, "squash"), { scaleY: sy, scaleX: sx, svgOrigin: O.feet, duration: dur, ease: ease || "power2.out" }, t);

  const A = {
    // ---------- vida ----------
    idle(tl, P, t0, dur) {
      const n = Math.max(1, Math.floor(dur / 0.9));
      tl.fromTo(q(P, "breath"), { scaleY: 1 }, { scaleY: 1.018, svgOrigin: O.feet, duration: 0.9, ease: "sine.inOut", yoyo: true, repeat: n - 1 }, t0);
    },
    blinks(tl, P, dur, seed) {
      let t = 0.8 + rnd(seed || 1) * 1.2, i = 0;
      while (t < dur - 0.3) {
        tl.to(q(P, "eyes"), { scaleY: 0.08, svgOrigin: O.eyes, duration: 0.06, ease: "power2.in" }, t);
        tl.to(q(P, "eyes"), { scaleY: 1, svgOrigin: O.eyes, duration: 0.09, ease: "power2.out" }, t + 0.08);
        t += 2.4 + rnd((seed || 1) * 7 + ++i) * 2.2;
      }
    },
    mouth(tl, P, cambios, offset) {
      cambios.forEach(([t, lv]) => tl.set(q(P, "mouth"), { attr: { d: MOUTH_D[lv] } }, t + (offset || 0)));
    },
    // gestos automáticos al hablar: [t, "fuerte"|"pregunta"|"ritmo", brazo "L"|"R"|""]
    hablar(tl, P, lista, offset) {
      (lista || []).forEach(([t0, tipo, brazo]) => {
        const t = t0 + (offset || 0);
        if (tipo === "fuerte") {
          tl.to(q(P, "bob"), { y: -16, duration: 0.1, ease: "power2.out" }, t - 0.06);
          tl.to(q(P, "bob"), { y: 0, duration: 0.3, ease: "back.out(2.2)" }, t + 0.04);
          squash(tl, P, t - 0.06, 1.045, 0.965, 0.1);
          squash(tl, P, t + 0.04, 1, 1, 0.35, "elastic.out(1, 0.5)");
          brows(tl, P, t - 0.06, -9, 0, 0, 0.1);
          brows(tl, P, t + 0.45, 0, 0, 0, 0.25);
          if (brazo) {
            arm(tl, P, brazo, brazo === "R" ? -38 : 38, t - 0.08, 0.14, "back.out(2)");
            arm(tl, P, brazo, 0, t + 0.4, 0.35, "power2.inOut");
          }
        } else if (tipo === "pregunta") {
          tl.to(q(P, "tilt"), { rotation: -6, svgOrigin: O.feet, duration: 0.2, ease: "back.out(2)" }, t - 0.15);
          tl.to(q(P, "tilt"), { rotation: 0, svgOrigin: O.feet, duration: 0.35, ease: "power2.inOut" }, t + 0.55);
          brows(tl, P, t - 0.15, -8, -10, 4, 0.18);
          brows(tl, P, t + 0.6, 0, 0, 0, 0.25);
        } else {
          tl.to(q(P, "bob"), { y: -7, duration: 0.09, ease: "power2.out" }, t - 0.04);
          tl.to(q(P, "bob"), { y: 0, duration: 0.2, ease: "power2.in" }, t + 0.05);
        }
      });
    },
    // ---------- acciones ----------
    saludar(tl, P, t, o) {
      const n = (o && o.n) || 3;
      arm(tl, P, "R", -135, t, 0.25, "back.out(1.6)");
      for (let i = 0; i < n; i++) {
        arm(tl, P, "R", -150, t + 0.25 + i * 0.32, 0.16, "sine.inOut");
        arm(tl, P, "R", -122, t + 0.41 + i * 0.32, 0.16, "sine.inOut");
      }
      brows(tl, P, t, -6);
      arm(tl, P, "R", 0, t + 0.3 + n * 0.32, 0.35, "back.out(1.6)");
      brows(tl, P, t + 0.4 + n * 0.32, 0);
    },
    abrir_brazos(tl, P, t) {
      arm(tl, P, "L", 55, t, 0.28, "back.out(2)");
      arm(tl, P, "R", -48, t + 0.06, 0.3, "back.out(2)");
      squash(tl, P, t, 0.95, 1.03, 0.12); squash(tl, P, t + 0.14, 1, 1, 0.35, "elastic.out(1, 0.5)");
    },
    brazos_reposo(tl, P, t) {
      arm(tl, P, "L", 0, t, 0.4); arm(tl, P, "R", 0, t + 0.06, 0.45);
      brows(tl, P, t, 0); tl.to(q(P, "pupils"), { x: 0, y: 0, duration: 0.25, ease: "power2.inOut" }, t);
    },
    senalar(tl, P, t, o) {
      const dir = (o && o.dir) || "derecha";
      const R = { derecha: ["R", -95, 14, -4], arriba: ["R", -165, 8, -12], abajo: ["R", -25, 10, 10], izquierda: ["L", 95, -14, -4] }[dir];
      tl.to(q(P, "pupils"), { x: R[2], y: R[3], duration: 0.18, ease: "power2.inOut" }, t - 0.15);
      arm(tl, P, R[0], R[1], t - 0.1, 0.3, "back.out(1.8)");
    },
    asustado(tl, P, t) {
      squash(tl, P, t, 0.93, 1.04, 0.08, "power2.in");
      squash(tl, P, t + 0.08, 1.04, 0.97, 0.16);
      squash(tl, P, t + 0.26, 1, 1, 0.3);
      brows(tl, P, t, -12, 10, -10, 0.14);
      tl.to(q(P, "helmet"), { y: -12, duration: 0.1, ease: "power2.out" }, t + 0.04);
      tl.to(q(P, "helmet"), { y: 0, duration: 0.3, ease: "bounce.out" }, t + 0.14);
    },
    feliz(tl, P, t) {
      brows(tl, P, t, -7);
      squash(tl, P, t, 1.05, 0.97, 0.15); squash(tl, P, t + 0.15, 1, 1, 0.4, "elastic.out(1, 0.5)");
    },
    pensar(tl, P, t) {
      tl.to(q(P, "pupils"), { x: 10, y: -12, duration: 0.25, ease: "power2.inOut" }, t);
      brows(tl, P, t, -4, -8, 6, 0.25);
      tl.to(q(P, "tilt"), { rotation: 4, svgOrigin: O.feet, duration: 0.4, ease: "power2.inOut" }, t);
      arm(tl, P, "L", 25, t, 0.35);
      tl.to(q(P, "tilt"), { rotation: 0, svgOrigin: O.feet, duration: 0.4, ease: "power2.inOut" }, t + 1.6);
    },
    negar(tl, P, t) {
      [6, -6, 5, -4, 0].forEach((r, i) =>
        tl.to(q(P, "tilt"), { rotation: r, svgOrigin: O.feet, duration: 0.12, ease: "sine.inOut" }, t + i * 0.12));
      brows(tl, P, t, 2, -10, 10);
    },
    asentir(tl, P, t) {
      [0.96, 1, 0.96, 1].forEach((s, i) => squash(tl, P, t + i * 0.14, s, 1, 0.13, "sine.inOut"));
    },
    saltar(tl, P, t, o) {
      const h = (o && o.alto) || 90;
      squash(tl, P, t - 0.12, 0.88, 1.07, 0.14, "power2.in");
      tl.to(q(P, "pos"), { y: -h, duration: 0.28, ease: "power2.out" }, t + 0.02);
      squash(tl, P, t + 0.02, 1.08, 0.95, 0.14);
      tl.to(q(P, "helmet"), { y: -16, duration: 0.2, ease: "power2.out" }, t + 0.1);
      tl.to(q(P, "pos"), { y: 0, duration: 0.24, ease: "power2.in" }, t + 0.3);
      squash(tl, P, t + 0.54, 0.9, 1.06, 0.08);
      squash(tl, P, t + 0.62, 1, 1, 0.45, "elastic.out(1, 0.45)");
      tl.to(q(P, "helmet"), { y: 0, duration: 0.3, ease: "bounce.out" }, t + 0.6);
    },
    celebrar(tl, P, t) {
      arm(tl, P, "L", 130, t - 0.05, 0.22, "power2.out");
      arm(tl, P, "R", -130, t, 0.22, "power2.out");
      A.saltar(tl, P, t + 0.1, { alto: 70 });
      brows(tl, P, t, -8);
    },
    pulgar_arriba(tl, P, t) {
      arm(tl, P, "R", -70, t, 0.3, "back.out(2)");
      tl.to(q(P, "handR"), { scale: 1.3, svgOrigin: "511 410", duration: 0.2, ease: "back.out(3)" }, t + 0.15);
      brows(tl, P, t, -6);
    },
    mirar(tl, P, t, o) {
      tl.to(q(P, "pupils"), { x: (o && o.dx) || 0, y: (o && o.dy) || 0, duration: 0.2, ease: "power2.inOut" }, t);
    },
    caminar(tl, P, t, o) {
      const dx = o.dx_u, dur = o.dur || 1.0, steps = Math.max(2, Math.round(dur / 0.22));
      tl.to(q(P, "pos"), { x: "+=" + dx, duration: dur, ease: "none" }, t);
      for (let i = 0; i < steps; i++) {
        const tt = t + (i * dur) / steps, d = dur / steps;
        tl.to(q(P, "legL"), { rotation: i % 2 ? -16 : 16, svgOrigin: O.legL, duration: d, ease: "sine.inOut" }, tt);
        tl.to(q(P, "legR"), { rotation: i % 2 ? 16 : -16, svgOrigin: O.legR, duration: d, ease: "sine.inOut" }, tt);
        tl.to(q(P, "bob"), { y: -10, duration: d / 2, ease: "sine.out", yoyo: true, repeat: 1 }, tt);
      }
      tl.to([q(P, "legL"), q(P, "legR")], { rotation: 0, duration: 0.15, ease: "power2.out" }, t + dur);
    },
    // ---------- mundo ----------
    mostrar(tl, P, t, o) {
      tl.fromTo(q(P, o.que), { opacity: 0, scale: 0.85, transformOrigin: "50% 100%" },
        { opacity: 1, scale: 1, transformOrigin: "50% 100%", duration: 0.3, ease: "back.out(2)" }, t);
    },
    ocultar(tl, P, t, o) { tl.to(q(P, o.que), { opacity: 0, duration: 0.25, ease: "power2.in" }, t); },
    construir(tl, P, t, o) {
      const partes = o.que, dur = o.dur || 2.0, paso = dur / partes.length;
      partes.forEach((p, i) => {
        const el = document.querySelector(q(P, p));
        if (!el) return;
        const tt = t + i * paso, kind = el.getAttribute("data-kind");
        if (kind === "hiladas") {
          const rows = Array.from(el.querySelectorAll(".hilada"));  // de abajo hacia arriba
          tl.set(el, { opacity: 1 }, tt);
          rows.forEach((r, k) => tl.fromTo(r, { opacity: 0, y: -18 }, { opacity: 1, y: 0, duration: 0.14, ease: "power2.out" }, tt + (k * paso * 0.9) / rows.length));
        } else if (kind === "vertical") {
          tl.fromTo(el, { opacity: 1, scaleY: 0, transformOrigin: "50% 100%" }, { scaleY: 1, transformOrigin: "50% 100%", duration: Math.min(0.5, paso), ease: "power3.out" }, tt);
        } else if (kind === "horizontal") {
          tl.fromTo(el, { opacity: 1, scaleX: 0, transformOrigin: "0% 50%" }, { scaleX: 1, transformOrigin: "0% 50%", duration: Math.min(0.5, paso), ease: "power3.out" }, tt);
        } else {
          tl.fromTo(el, { opacity: 0, scale: 0.9, transformOrigin: "50% 100%" }, { opacity: 1, scale: 1, transformOrigin: "50% 100%", duration: 0.3, ease: "back.out(2)" }, tt);
        }
      });
    },
    rayos_x(tl, P, t, o) {
      const on = !o || o.on !== false;
      tl.to(q(P, o && o.muro ? o.muro + "-xray" : "xray"), { opacity: on ? 1 : 0, duration: 0.35, ease: "power2.inOut" }, t);
      tl.to(q(P, o && o.muro ? o.muro + "-real" : "real"), { opacity: on ? 0.18 : 1, duration: 0.35, ease: "power2.inOut" }, t);
    },
    grieta(tl, P, t, o) {
      tl.to(q(P, o.que), { strokeDashoffset: 0, duration: o.dur || 0.45, ease: "power3.out" }, t);
    },
    sismo(tl, P, t, o) {
      const dur = (o && o.dur) || 2.0, f = (o && o.fuerza) || 14, n = Math.round(dur / 0.07);
      const tgt = q(P, (o && o.que) || "world");
      for (let i = 0; i < n; i++) {
        const k = 1 - i / n;
        tl.to(tgt, { x: (i % 2 ? -1 : 1) * f * (0.5 + 0.5 * k) * (0.7 + 0.3 * rnd(i)), y: (rnd(i + 99) - 0.5) * f * 0.3 * k, duration: 0.07, ease: "sine.inOut" }, t + i * 0.07);
      }
      tl.to(tgt, { x: 0, y: 0, duration: 0.12, ease: "power2.out" }, t + dur);
    },
    derrumbe(tl, P, t, o) {
      const els = document.querySelectorAll(q(P, o.que) + " .caer");
      els.forEach((el, i) => {
        const d = 0.6 + rnd(i) * 0.4;
        tl.to(el, { y: 700 + rnd(i + 5) * 200, x: (rnd(i + 11) - 0.5) * 160, rotation: (rnd(i + 3) - 0.5) * 120, transformOrigin: "50% 50%", duration: d, ease: "power2.in" }, t + rnd(i + 17) * 0.35);
        tl.to(el, { opacity: 0, duration: 0.15 }, t + 0.5 + d);
      });
    },
    etiqueta(tl, P, t, o) {
      tl.fromTo(q(P, o._id), { opacity: 0, scale: 0.7, transformOrigin: "50% 100%" }, { opacity: 1, scale: 1, transformOrigin: "50% 100%", duration: 0.28, ease: "back.out(2.4)" }, t);
    },
    sello(tl, P, t, o) {
      tl.fromTo(q(P, o._id), { opacity: 0, scale: 2.2, rotation: -12, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, rotation: 0, transformOrigin: "50% 50%", duration: 0.22, ease: "power4.in" }, t);
    },
    cota(tl, P, t, o) {
      tl.fromTo(q(P, o.que), { opacity: 0, scaleX: 0, transformOrigin: "50% 50%" }, { opacity: 1, scaleX: 1, transformOrigin: "50% 50%", duration: 0.35, ease: "power3.out" }, t);
    },
    llover(tl, P, t, o) {
      const dur = (o && o.dur) || 3, n = Math.max(1, Math.round(dur / 0.35)), tgt = q(P, (o && o.que) || "c-lluvia");
      tl.set(tgt, { opacity: 1 }, t);
      tl.fromTo(tgt, { y: -60 }, { y: 60, duration: 0.35, ease: "none", repeat: n - 1 }, t);
      tl.to(tgt, { opacity: 0, duration: 0.3 }, t + dur);
    },
    mover(tl, P, t, o) {
      tl.to(q(P, o.que), { x: o.x || 0, y: o.y || 0, rotation: o.rot || 0, transformOrigin: "50% 100%", duration: o.dur || 0.5, ease: o.ease || "power2.inOut" }, t);
    },
    deslizar(tl, P, t, o) {
      tl.fromTo(q(P, o.que), { x: o.dx || -700, opacity: 1 }, { x: 0, duration: o.dur || 1.2, ease: "power3.out" }, t);
    },
    destello(tl, P, t, o) {
      tl.fromTo(q(P, o.que), { opacity: 0 }, { opacity: 1, duration: 0.15, ease: "power2.out" }, t);
      tl.to(q(P, o.que), { opacity: 0.35, duration: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut" }, t + 0.2);
    },
  };
  // ---------- acciones físicas (Fórmula C1.1: Blocky actúa sobre el problema, no presenta) ----------
  const HERR = ["brocha", "martillo", "pala", "espatula", "cinta"];
  const herr = (tl, P, t, que) => HERR.forEach((h) => tl.set(q(P, "t_" + h), { opacity: h === que ? 1 : 0 }, t));
  const reposo = (tl, P, t) => {
    arm(tl, P, "L", 0, t, 0.3); arm(tl, P, "R", 0, t + 0.04, 0.3);
    tl.to(q(P, "tilt"), { rotation: 0, svgOrigin: O.feet, duration: 0.3, ease: "power2.inOut" }, t);
    squash(tl, P, t, 1, 1, 0.3); brows(tl, P, t, 0);
  };
  const F = {
    empujar(tl, P, t, o) {
      const d = o && o.dir === "izquierda" ? -1 : 1, dur = (o && o.dur) || 1.4, n = Math.max(1, Math.round(dur / 0.24));
      tl.to(q(P, "tilt"), { rotation: 12 * d, svgOrigin: O.feet, duration: 0.2, ease: "power2.out" }, t);
      if (d > 0) { arm(tl, P, "R", -88, t, 0.2, "power3.out"); arm(tl, P, "L", -72, t, 0.2, "power3.out"); }
      else { arm(tl, P, "L", 88, t, 0.2, "power3.out"); arm(tl, P, "R", 72, t, 0.2, "power3.out"); }
      squash(tl, P, t, 0.95, 1.04, 0.2); brows(tl, P, t, 4, -14, 14);
      tl.to(q(P, "bob"), { x: 9 * d, duration: 0.12, yoyo: true, repeat: 2 * n - 1, ease: "sine.inOut" }, t + 0.2);
      reposo(tl, P, t + dur);
    },
    sostener(tl, P, t, o) {
      const dur = (o && o.dur) || 1.6, n = Math.max(1, Math.round(dur / 0.16));
      arm(tl, P, "L", 160, t, 0.22, "power3.out"); arm(tl, P, "R", -160, t, 0.22, "power3.out");
      squash(tl, P, t + 0.15, 0.9, 1.07, 0.2); brows(tl, P, t, 3, -14, 14);
      tl.to(q(P, "tilt"), { rotation: 2.5, svgOrigin: O.feet, duration: 0.08, yoyo: true, repeat: 2 * n - 1, ease: "sine.inOut" }, t + 0.3);
      reposo(tl, P, t + dur);
    },
    cargar(tl, P, t, o) { F.sostener(tl, P, t, o); },
    pintar(tl, P, t, o) {
      const dur = (o && o.dur) || 1.6, n = Math.max(1, Math.round(dur / 0.32));
      herr(tl, P, t, "brocha");
      tl.fromTo(q(P, "armR"), { rotation: -70 }, { rotation: -150, svgOrigin: O.armR, duration: 0.16, yoyo: true, repeat: 2 * n - 1, ease: "sine.inOut", immediateRender: false }, t);
      tl.to(q(P, "tilt"), { rotation: 4, svgOrigin: O.feet, duration: 0.3 }, t);
      reposo(tl, P, t + dur); herr(tl, P, t + dur + 0.3, (o && o.queda) ? "brocha" : "");
    },
    martillar(tl, P, t, o) {
      const dur = (o && o.dur) || 1.5, n = Math.max(1, Math.round(dur / 0.36)), h = (o && o.herr) || "martillo";
      herr(tl, P, t, h);
      for (let i = 0; i < n; i++) {
        const tt = t + i * 0.36;
        tl.to(q(P, "armR"), { rotation: -165, svgOrigin: O.armR, duration: 0.16, ease: "power2.out" }, tt);
        tl.to(q(P, "armR"), { rotation: -55, svgOrigin: O.armR, duration: 0.1, ease: "power3.in" }, tt + 0.18);
        squash(tl, P, tt + 0.28, 0.95, 1.03, 0.06); squash(tl, P, tt + 0.34, 1, 1, 0.1);
      }
      brows(tl, P, t, 4, -10, 10);
      reposo(tl, P, t + n * 0.36 + 0.05); herr(tl, P, t + n * 0.36 + 0.4, "");
    },
    raspar(tl, P, t, o) { F.martillar(tl, P, t, Object.assign({ herr: "espatula" }, o || {})); },
    palear(tl, P, t, o) {
      const dur = (o && o.dur) || 1.6, n = Math.max(1, Math.round(dur / 0.5));
      herr(tl, P, t, "pala");
      tl.to(q(P, "tilt"), { rotation: 10, svgOrigin: O.feet, duration: 0.25, ease: "power2.out" }, t);
      for (let i = 0; i < n; i++) {
        const tt = t + i * 0.5;
        tl.to(q(P, "armR"), { rotation: -20, svgOrigin: O.armR, duration: 0.18, ease: "power2.in" }, tt);
        tl.to(q(P, "armR"), { rotation: -120, svgOrigin: O.armR, duration: 0.24, ease: "power2.out" }, tt + 0.2);
        squash(tl, P, tt + 0.15, 0.93, 1.04, 0.1); squash(tl, P, tt + 0.3, 1, 1, 0.15);
      }
      reposo(tl, P, t + n * 0.5); herr(tl, P, t + n * 0.5 + 0.35, "");
    },
    medir(tl, P, t, o) {
      const dir = (o && o.dir) || "derecha", rot = { derecha: -92, arriba: -178, abajo: -8 }[dir] || -92, l = (o && o.largo) || 1;
      herr(tl, P, t, "cinta");
      arm(tl, P, "R", rot, t, 0.25, "back.out(1.6)");
      tl.fromTo(q(P, "t_cinta_l"), { scaleY: 0 }, { scaleY: l, svgOrigin: "511 428", duration: 0.55, ease: "power2.out", immediateRender: false }, t + 0.25);
      tl.to(q(P, "pupils"), { x: 12, y: -4, duration: 0.2 }, t);
      const fin = t + ((o && o.dur) || 1.8);
      tl.to(q(P, "t_cinta_l"), { scaleY: 0, svgOrigin: "511 428", duration: 0.2, ease: "power2.in" }, fin);
      reposo(tl, P, fin + 0.15); herr(tl, P, fin + 0.45, "");
    },
    mojarse(tl, P, t, o) {
      const dur = (o && o.dur) || 1.6, n = Math.max(1, Math.round(dur / 0.4));
      tl.set(q(P, "gotas_b"), { opacity: 1 }, t);
      tl.fromTo(q(P, "gotas_b"), { y: -60 }, { y: 70, duration: 0.4, ease: "none", repeat: n - 1, immediateRender: false }, t);
      tl.set(q(P, "gotas_b"), { opacity: 0 }, t + n * 0.4);
      brows(tl, P, t, -10, 12, -12); arm(tl, P, "L", 150, t, 0.25); arm(tl, P, "R", -150, t, 0.25);   // se tapa la cabeza
      tl.to(q(P, "tilt"), { rotation: 3, svgOrigin: O.feet, duration: 0.05, yoyo: true, repeat: Math.round(dur / 0.1), ease: "none" }, t + 0.2);
      reposo(tl, P, t + dur);
    },
    caerse(tl, P, t, o) {
      const d = o && o.dir === "izquierda" ? -1 : 1;
      brows(tl, P, t, -14, 12, -12);
      tl.to(q(P, "tilt"), { rotation: 78 * d, svgOrigin: O.feet, duration: 0.32, ease: "power2.in" }, t);
      squash(tl, P, t + 0.32, 0.9, 1.05, 0.08); squash(tl, P, t + 0.4, 1, 1, 0.2);
      tl.to(q(P, "tilt"), { rotation: 0, svgOrigin: O.feet, duration: 0.45, ease: "back.out(1.6)" }, t + ((o && o.dur) || 1.0));
    },
    colocar(tl, P, t, o) {
      arm(tl, P, "R", -48, t, 0.2); arm(tl, P, "L", 48, t, 0.2);
      squash(tl, P, t + 0.1, 0.9, 1.06, 0.15); squash(tl, P, t + 0.3, 1, 1, 0.25, "back.out(2)");
      reposo(tl, P, t + ((o && o.dur) || 0.9));
    },
  };
  Object.assign(A, F);
  A.tache = A.sello;
  A.palomita = A.sello;
  return A;
})();
