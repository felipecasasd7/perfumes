/* Tienda en tiempo real.
 * Cada pocos segundos pregunta qué versión del catálogo hay. Si alguien editó
 * algo en /admin/, vuelve a pedir la página actual y reemplaza solo las zonas
 * marcadas con data-live (destacados, catálogo, marcas, detalle).
 * Respeta los filtros activos porque pide la misma URL que ve la persona.
 */
(() => {
  const URL_VERSION = window.CATALOGO_VERSION_URL;
  if (!URL_VERSION || !document.querySelector("[data-live]")) return;

  const INTERVALO_MS = 3000;
  let version = Number(window.CATALOGO_VERSION) || 0;
  let temporizador = null;

  function aviso(texto) {
    let el = document.getElementById("liveToast");
    if (!el) {
      el = document.createElement("div");
      el.id = "liveToast";
      el.setAttribute("role", "status");
      document.body.appendChild(el);
    }
    el.textContent = texto;
    el.classList.add("visible");
    clearTimeout(el._t);
    el._t = setTimeout(() => el.classList.remove("visible"), 2200);
  }

  async function repintar() {
    const respuesta = await fetch(location.pathname + location.search, { cache: "no-store" });
    if (!respuesta.ok) { location.reload(); return; } // p. ej. el perfume ya no existe
    const nuevo = new DOMParser().parseFromString(await respuesta.text(), "text/html");
    let cambio = false;
    document.querySelectorAll("[data-live]").forEach(zona => {
      const origen = nuevo.querySelector(`[data-live="${zona.dataset.live}"]`);
      if (origen && origen.innerHTML !== zona.innerHTML) {
        zona.innerHTML = origen.innerHTML;
        cambio = true;
      }
    });
    if (cambio) aviso("Catálogo actualizado");
  }

  async function revisar() {
    try {
      const r = await fetch(URL_VERSION, { cache: "no-store" });
      if (r.ok) {
        const { version: actual } = await r.json();
        if (actual !== version) { version = actual; await repintar(); }
      }
    } catch (_) { /* sin conexión: se reintenta en el próximo ciclo */ }
    programar();
  }

  function programar() {
    clearTimeout(temporizador);
    if (!document.hidden) temporizador = setTimeout(revisar, INTERVALO_MS);
  }

  document.addEventListener("visibilitychange", () => { if (!document.hidden) revisar(); else clearTimeout(temporizador); });
  programar();
})();
