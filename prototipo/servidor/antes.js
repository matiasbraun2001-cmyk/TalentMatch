/* NUVORA fuera de Claude (Vercel) · se carga ANTES del prototipo.
   - Descargas: fuera de Claude se bajan con el navegador (mismo resultado que el botón de Claude).
   - Las otras funciones de Claude (IA, conectores de Gmail/Calendar/Drive, base privada de Claude) no existen acá:
     el prototipo ya muestra su aviso o su alternativa (.ics, mailto) cuando no están.
   - La sesión vieja del prototipo no se reutiliza: con servidor siempre se entra con contraseña. */
(function () {
  window.NV_SERVIDOR = true;
  try { localStorage.removeItem("tm-session"); } catch (e) {}
  const descargas = {
    async save({ filename, data }) {
      const url = URL.createObjectURL(data instanceof Blob ? data : new Blob([data]));
      const a = document.createElement("a");
      a.href = url; a.download = filename || "archivo"; document.body.appendChild(a); a.click(); a.remove();
      setTimeout(() => URL.revokeObjectURL(url), 4000);
    },
  };
  window.claude = { use: async (nombre) => (nombre === "downloads" ? descargas : null) };
})();
