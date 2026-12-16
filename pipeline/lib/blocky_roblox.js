/* Blocky Constructor (CHR-001, estilo Roblox) como títere de recortes (D-0027).
   Capas: #P bk (posición) > #P bkin (vida/habla) > presentador + mano martillo + mano pulgar.
   Tarjetas de reacción: #P rx-<expresión>. Cámara del fondo: #P foco (detalles). Todo depende solo del tiempo. */
window.RB = (function () {
  const q = (P, id) => "#" + P + id;
  const mano = (tl, P, cual, rot, t, dur, ease) =>
    tl.to(q(P, "bk-" + cual), { rotation: rot, duration: dur || 0.3, ease: ease || "back.out(2)" }, t);
  const reaccion = (tl, P, t, expr, dur) => {
    const id = q(P, "rx-" + expr);
    tl.fromTo(id, { opacity: 0, scale: 0.4, rotation: -12 }, { opacity: 1, scale: 1, rotation: 3, duration: 0.28, ease: "back.out(2.6)" }, t);
    tl.to(id, { rotation: -2, duration: (dur || 1.4) - 0.5, ease: "sine.inOut" }, t + 0.28);
    tl.to(id, { opacity: 0, scale: 0.6, duration: 0.2, ease: "power2.in" }, t + (dur || 1.4) - 0.2);
  };
  const A = {
    idle(tl, P, t0, dur) {
      const n = Math.max(1, Math.floor(dur / 1.6));
      for (let i = 0; i < n; i++) {
        tl.to(q(P, "bkin"), { scaleY: 1.012, scaleX: 0.995, duration: 0.8, ease: "sine.inOut" }, t0 + i * 1.6);
        tl.to(q(P, "bkin"), { scaleY: 1, scaleX: 1, duration: 0.8, ease: "sine.inOut" }, t0 + i * 1.6 + 0.8);
      }
    },
    blinks() {},
    // Habla: cada cambio de boca fuerte da un pequeño rebote (no hay boca animable en el arte aprobado)
    mouth(tl, P, cambios, offset) {
      let ult = -1;
      (cambios || []).forEach(([t, lv]) => {
        if (lv >= 2 && t - ult > 0.22) {
          tl.to(q(P, "bkin"), { y: -10, rotation: (Math.floor(t * 10) % 2 ? 1.2 : -1.2), duration: 0.08, ease: "power2.out" }, t + (offset || 0));
          tl.to(q(P, "bkin"), { y: 0, rotation: 0, duration: 0.18, ease: "power2.in" }, t + (offset || 0) + 0.08);
          ult = t;
        }
      });
    },
    hablar(tl, P, lista, offset) {
      (lista || []).forEach(([t0, tipo, brazo]) => {
        const t = t0 + (offset || 0);
        if (tipo === "fuerte") {
          tl.to(q(P, "bkin"), { y: -22, scale: 1.03, duration: 0.1, ease: "power2.out" }, t - 0.06);
          tl.to(q(P, "bkin"), { y: 0, scale: 1, duration: 0.35, ease: "back.out(2.4)" }, t + 0.04);
          mano(tl, P, brazo === "L" ? "mart" : "pulg", brazo === "L" ? -14 : 12, t - 0.08, 0.14);
          mano(tl, P, brazo === "L" ? "mart" : "pulg", 0, t + 0.4, 0.35, "power2.inOut");
        } else if (tipo === "pregunta") {
          tl.to(q(P, "bkin"), { rotation: -4, duration: 0.2, ease: "back.out(2)" }, t - 0.15);
          tl.to(q(P, "bkin"), { rotation: 0, duration: 0.35, ease: "power2.inOut" }, t + 0.55);
        }
      });
    },
    // ---------- gestos ----------
    saludar(tl, P, t, o) {
      const n = (o && o.n) || 2;
      for (let i = 0; i < n; i++) {
        mano(tl, P, "pulg", 22, t + i * 0.36, 0.18, "power2.out");
        mano(tl, P, "pulg", -14, t + i * 0.36 + 0.18, 0.18, "power2.inOut");
      }
      mano(tl, P, "pulg", 0, t + n * 0.36, 0.25, "power2.out");
    },
    // Señala con el martillo hacia el detalle (golpecitos), o con el pulgar a la derecha
    senalar(tl, P, t, o) {
      const dir = (o && o.dir) || "arriba";
      if (dir === "derecha") {
        mano(tl, P, "pulg", 80, t - 0.1, 0.25, "back.out(2.2)");
        mano(tl, P, "pulg", 0, t + 1.3, 0.3, "power2.inOut");
        return;
      }
      const rot = { arriba: -22, izquierda: -48, abajo: -95 }[dir] ?? -22;
      tl.to(q(P, "bk-mart"), { rotation: rot, y: -40, duration: 0.25, ease: "back.out(2.2)" }, t - 0.1);
      for (let i = 0; i < 2; i++) {
        tl.to(q(P, "bk-mart"), { rotation: rot - 8, duration: 0.09, ease: "power2.out" }, t + 0.2 + i * 0.22);
        tl.to(q(P, "bk-mart"), { rotation: rot, duration: 0.11, ease: "power2.in" }, t + 0.29 + i * 0.22);
      }
      tl.to(q(P, "bk-mart"), { rotation: 0, y: 0, duration: 0.35, ease: "power2.inOut" }, t + 1.4);
    },
    pulgar_arriba(tl, P, t) {
      tl.fromTo(q(P, "bk-pulg"), { scale: 1 }, { scale: 1.3, duration: 0.14, ease: "back.out(3)" }, t);
      tl.to(q(P, "bk-pulg"), { rotation: -10, duration: 0.08, yoyo: true, repeat: 3, ease: "sine.inOut" }, t + 0.14);
      tl.to(q(P, "bk-pulg"), { scale: 1, rotation: 0, duration: 0.3, ease: "power2.out" }, t + 0.5);
    },
    celebrar(tl, P, t) {
      tl.to(q(P, "bkin"), { y: -90, rotation: -5, duration: 0.2, ease: "power2.out" }, t);
      tl.to(q(P, "bkin"), { y: 0, rotation: 0, duration: 0.45, ease: "bounce.out" }, t + 0.2);
      mano(tl, P, "mart", -30, t, 0.2); mano(tl, P, "mart", 0, t + 0.8, 0.3, "power2.inOut");
      reaccion(tl, P, t + 0.1, "feliz", 1.4);
    },
    feliz(tl, P, t) { reaccion(tl, P, t, "alegre", 1.3); },
    pensar(tl, P, t) { reaccion(tl, P, t, "pensativo", 1.6); },
    asustado(tl, P, t) {
      tl.to(q(P, "bkin"), { x: -14, duration: 0.05, yoyo: true, repeat: 5, ease: "none" }, t);
      reaccion(tl, P, t, "sorprendido", 1.4);
    },
    sorprendido(tl, P, t) { A.asustado(tl, P, t); },
    enojado(tl, P, t) { reaccion(tl, P, t, "enfadado", 1.4); },
    triste(tl, P, t) { reaccion(tl, P, t, "triste", 1.5); },
    confiado(tl, P, t) { reaccion(tl, P, t, "confiado", 1.3); },
    determinado(tl, P, t) { reaccion(tl, P, t, "determinado", 1.3); },
    negar(tl, P, t) {
      for (let i = 0; i < 3; i++)
        tl.to(q(P, "bkin"), { rotation: i % 2 ? 5 : -5, duration: 0.11, ease: "sine.inOut" }, t + i * 0.11);
      tl.to(q(P, "bkin"), { rotation: 0, duration: 0.15 }, t + 0.33);
      reaccion(tl, P, t, "determinado", 1.2);
    },
    asentir(tl, P, t) {
      tl.to(q(P, "bkin"), { y: 12, duration: 0.12, yoyo: true, repeat: 3, ease: "sine.inOut" }, t);
    },
    mirar(tl, P, t, o) {
      tl.to(q(P, "bkin"), { rotation: (o && o.dir) === "derecha" ? 3 : -3, duration: 0.3, ease: "power2.out" }, t);
    },
    saltar(tl, P, t) {
      tl.to(q(P, "bkin"), { y: -70, duration: 0.18, ease: "power2.out" }, t);
      tl.to(q(P, "bkin"), { y: 0, duration: 0.4, ease: "bounce.out" }, t + 0.18);
    },
    caminar(tl, P, t, o) {
      tl.to(q(P, "bk"), { x: "+=" + ((o && o.dx_u) || 0), duration: (o && o.dur) || 0.8, ease: "power2.out" }, t);
    },
    entrar(tl, P, t) {
      tl.fromTo(q(P, "bk"), { x: 700, rotation: 8 }, { x: 0, rotation: 0, duration: 0.55, ease: "back.out(1.6)" }, t);
    },
    // ---------- director de cámara ----------
    zoom_blocky(tl, P, t, o) {
      const d = (o && o.dur) || 1.2;
      tl.to(q(P, "cam"), { scale: 1.35, transformOrigin: "62% 78%", duration: 0.3, ease: "power3.out" }, t);
      tl.to(q(P, "cam"), { scale: 1, duration: 0.4, ease: "power2.inOut" }, t + d);
    },
    // Lleva el punto (sx, sy) del cuadro al centro de interés y lo agranda; anillo pulsante encima
    detalle(tl, P, t, o) {
      const d = o.dur || 1.8, z = o.zoom || 1.8, cx = 540, cy = 640;
      const tx = (cx - z * o.sx).toFixed(1), ty = (cy - z * o.sy).toFixed(1);
      tl.set(q(P, "foco"), { attr: { transform: "translate(0 0) scale(1)" } }, 0);
      tl.to(q(P, "foco"), { attr: { transform: `translate(${tx} ${ty}) scale(${z})` }, duration: 0.45, ease: "power3.inOut" }, t);
      tl.fromTo(q(P, "anillo-" + o._id), { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.4)" }, t + 0.3);
      tl.to(q(P, "anillo-" + o._id), { scale: 1.12, duration: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut" }, t + 0.6);
      if (o.texto) tl.fromTo(q(P, "dtx-" + o._id), { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.25, ease: "back.out(2)" }, t + 0.4);
      if (!o.mantener) {
        tl.to(q(P, "foco"), { attr: { transform: "translate(0 0) scale(1)" }, duration: 0.45, ease: "power3.inOut" }, t + d);
        tl.to([q(P, "anillo-" + o._id), q(P, "dtx-" + o._id)], { opacity: 0, duration: 0.2 }, t + d - 0.1);
      }
    },
    sacudir(tl, P, t) {
      tl.to(q(P, "cam"), { x: 18, rotation: 0.8, duration: 0.05, yoyo: true, repeat: 5, ease: "none" }, t);
      tl.to(q(P, "cam"), { x: 0, rotation: 0, duration: 0.05 }, t + 0.3);
    },
  };
  return A;
})();
