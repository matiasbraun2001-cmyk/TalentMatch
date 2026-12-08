/* NUVORA fuera de Claude (Vercel) · se carga DESPUÉS del prototipo y lo conecta con el servidor (Supabase).
   El prototipo queda idéntico; esto solo cambia tres cosas:
   1. Login real (función `login`: contraseña de verdad, bloqueo tras 5 intentos, rol que define el servidor).
   2. Lo que el prototipo guardaba en la memoria de Claude (búsqueda actual, historial, base de datos) va al servidor,
      compartido por la empresa y con permisos por rol (tm_historial_*: el líder no recibe el texto de los CV).
   3. Los CV que mandan los candidatos con el link de subida entran solos a la búsqueda. */
(function () {
  const URL_SB = "https://ahzgwtdbxdeploumqhez.supabase.co";
  const CLAVE = "sb_publishable_EzttHMttwH4mc-35cuGB5w_vcLVyF1s"; // pública por diseño: la seguridad está en RLS
  const sb = window.supabase.createClient(URL_SB, CLAVE, { auth: { persistSession: false } });
  let srv = null; // { mail, rol, org, empresa }
  // Para las pruebas automáticas (el prototipo vive dentro de un bloque y no se ve desde afuera)
  window.NV = {
    get sesion() { return srv; }, get cands() { return cands; }, get cola() { return queue.length; },
    total: (i) => analyze(cands[i], search, W).total, leer: async (k) => (await histStore()).get(k),
  };

  // ---------- Pantalla de ingreso: sin usuarios de prueba ni el aviso de "cualquier contraseña" ----------
  const css = document.createElement("style");
  css.textContent = "#login .demo{display:none!important}";
  document.head.appendChild(css);
  for (const p of document.querySelectorAll("#login p.muted")) if (/cualquier mail/i.test(p.textContent)) p.textContent = "Entrá con el mail y la contraseña que te dio quien administra NUVORA en tu empresa.";

  // ---------- 1. Login real ----------
  document.addEventListener("submit", async (e) => {
    if (e.target?.id !== "login") return;
    e.preventDefault(); e.stopImmediatePropagation();
    const em = $("lmail").value.trim().toLowerCase(), pw = $("lpass").value;
    if (!em) return loginOops("Te faltó escribir el mail.", "lmail");
    if (!mailOk(em)) return loginOops(`“${em}” no parece un mail válido. Revisá que tenga @ y un dominio, por ejemplo nombre@empresa.com.`, "lmail");
    if (!pw) return loginOops("Te faltó escribir la contraseña.", "lpass");
    if (!$("lterms").checked) return loginOops("Para entrar tenés que aceptar los Términos y condiciones y la Política de privacidad. Marcá la casilla de abajo de la contraseña.", "lterms");
    $("lgo").disabled = true; $("lhead").textContent = "Verificando…";
    try {
      const r = await fetch(`${URL_SB}/functions/v1/login`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ mail: em, password: pw }) });
      const j = await r.json().catch(() => ({}));
      if (!r.ok) { $("lhead").textContent = "Hola de nuevo"; return loginOops(j.error || "No se pudo iniciar sesión. Probá de nuevo en un rato.", "lpass"); }
      await sb.auth.setSession({ access_token: j.session.access_token, refresh_token: j.session.refresh_token });
      const m = j.roles && j.roles[0];
      if (!m) { $("lhead").textContent = "Hola de nuevo"; return loginOops("Tu usuario todavía no está asignado a ninguna empresa. Pedile acceso a quien administra NUVORA.", "lmail"); }
      srv = { mail: em, rol: m.rol, org: m.org_id, empresa: (m.organizaciones && m.organizaciones.nombre) || "" };
      legalLog(em, "login");
      $("lerr").textContent = ""; face("h"); $("lhead").textContent = "¡Muy bien! Entrando…"; await wait(700);
      $("lpass").value = "";
      enter(em);
      // El rol lo decide el servidor, no el mail
      user.role = srv.rol; applyRole();
      setTimeout(traerDelLink, 4000);
    } catch (err) {
      $("lhead").textContent = "Hola de nuevo";
      loginOops("No me pude conectar con el servidor. Revisá tu conexión y probá de nuevo.", "lpass");
    } finally { $("lgo").disabled = false; }
  }, true);

  const salirViejo = $("logout").onclick;
  $("logout").onclick = (ev) => { salirViejo && salirViejo.call($("logout"), ev); srv = null; sb.auth.signOut({ scope: "local" }).catch(() => {}); };

  // ---------- 2. Guardado en el servidor ----------
  const rpc = async (fn, args) => { const { data, error } = await sb.rpc(fn, args); if (error) throw Object.assign(new Error(error.message), { code: error.code }); return data; };
  histStore = async function () {
    if (hist) return hist;
    if (!srv) throw new Error("Sin sesión");
    const org = srv.org;
    hist = {
      where: `Se guarda en el servidor de NUVORA, para tu empresa (${srv.empresa}). Cada rol ve solo lo que le corresponde.`,
      async list() {
        const filas = await rpc("tm_historial_lista", { org });
        const out = [];
        for (const f of filas || []) {
          if (f.clave === "links-importados") continue;
          if (f.tipo === "pool") { const d = await rpc("tm_historial_leer", { org, k: f.clave }); if (d) out.push({ id: f.clave, ...d }); }
          else out.push({ id: f.clave, puesto: f.puesto, n: f.n, top: f.top, savedAt: f.guardado, ai: f.con_ia ? {} : null });
        }
        return out;
      },
      async get(id) { return await rpc("tm_historial_leer", { org, k: id }); },
      async put(id, o) {
        if (srv.rol === "admin") return; // el administrador solo mira
        if (o && Array.isArray(o.cands) && ["rrhh", "full"].includes(srv.rol)) {
          // El líder recibe la búsqueda sin el texto de los CV: se guarda también el análisis ya hecho para que vea lo mismo
          o = { ...o, cands: o.cands.map((c) => { const v = cands.find((x) => x.name === c.name); let res = null; try { res = v ? analyze(v, search, W) : null; } catch (e) {} return { ...c, res }; }) };
        }
        await rpc("tm_historial_guardar", { org, k: id, d: o, p_tipo: o && o.kind === "pool" ? "pool" : "busqueda" });
      },
      async del(id) { await rpc("tm_historial_borrar", { org, k: id }); },
    };
    return hist;
  };

  // Sin el texto del CV (líder), se usa el análisis que guardó RR. HH.
  const analizarOriginal = analyze;
  analyze = function (cv, s, w) { return cv && !cv.text && cv.res ? cv.res : analizarOriginal(cv, s, w); };

  // ---------- 3. CV que llegan por el link de subida ----------
  async function busquedaServidor(crear) {
    const { data } = await sb.from("busquedas").select("id").eq("org_id", srv.org).eq("estado", "abierta").order("creada", { ascending: false }).limit(1);
    if (data && data.length) return data[0].id;
    if (!crear) return null;
    const ins = await sb.from("busquedas").insert({ org_id: srv.org, puesto: $("puesto").value || "Búsqueda", requisitos: $("req").value.slice(0, 20000), area: typeof AREA === "string" ? AREA : "gen" }).select("id").single();
    if (ins.error) throw new Error(ins.error.message);
    return ins.data.id;
  }
  async function traerDelLink(avisar) {
    if (!srv || !["rrhh", "full"].includes(srv.rol)) return;
    try {
      const st = await histStore();
      const reg = (await st.get("links-importados").catch(() => null)) || { ids: [] };
      const { data, error } = await sb.from("candidatos").select("id, nombre, cv_archivo").eq("org_id", srv.org).eq("fuente", "link").order("creado");
      if (error) throw error;
      const nuevos = (data || []).filter((c) => !reg.ids.includes(c.id));
      if (!nuevos.length) { if (avisar) info("No llegaron CV nuevos por el link."); return; }
      if (typeof dropExamples === "function") dropExamples();
      for (const c of nuevos) {
        pipeline(c.nombre, "link de subida", async () => {
          const t = await sb.rpc("tm_ver_cv", { cand: c.id });
          if (t.data) return t.data;
          const f = await sb.storage.from("cv").download(c.cv_archivo);
          if (f.error) throw new Error("No pude bajar el CV del servidor.");
          const texto = await readFile(new File([f.data], "cv.pdf", { type: "application/pdf" }));
          sb.from("candidatos").update({ cv_texto: texto }).eq("id", c.id).then(() => {}, () => {});
          return texto;
        });
        reg.ids.push(c.id);
      }
      await st.put("links-importados", { kind: "interno", puesto: "", ids: reg.ids, savedAt: Date.now() });
      say(nuevos.length === 1 ? `Llegó 1 CV por el link de subida: ${nuevos[0].nombre}.` : `Llegaron ${nuevos.length} CV por el link de subida.`, "happy");
    } catch (e) { oops("No pude traer los CV que llegaron por el link. Probá de nuevo en un rato."); }
  }

  // Botón "Link para candidatos" en la barra (solo RR. HH. y acceso completo)
  const b = document.createElement("button");
  b.type = "button"; b.id = "nvlink"; b.textContent = "Link para candidatos"; b.title = "Crear un link para que los candidatos suban su CV";
  $("histbtn").after(b);
  const vis = () => { b.hidden = !(srv && ["rrhh", "full"].includes(srv.rol)); };
  setInterval(vis, 1000); vis();
  b.onclick = async () => {
    try {
      const bus = await busquedaServidor(true);
      const tok = await rpc("tm_crear_link", { bus, dias: 30 });
      const link = `${location.origin}/subir-cv.html#t=${tok}&e=${encodeURIComponent(srv.empresa)}`;
      try { await navigator.clipboard.writeText(link); } catch (e) {}
      say(`Listo, copié el link. Pasáselo a los candidatos (vence en 30 días):\n${link}`, "happy", [["Ver si llegaron CV", () => { $("cbub").hidden = true; traerDelLink(true); }], ["Ok", () => ($("cbub").hidden = true)]]);
    } catch (e) { oops("No pude crear el link. Probá de nuevo en un rato."); }
  };
})();
