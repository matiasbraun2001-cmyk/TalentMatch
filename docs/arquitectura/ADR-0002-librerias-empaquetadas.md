# ADR-0002: Librerías empaquetadas con la aplicación

Estado: aceptado · Fecha: 2026-12-07

**Contexto:** el prototipo cargaba pdf.js y jsPDF desde cdnjs, sin verificación de integridad, y pdf.js 3.11.174 era vulnerable (CVE-2024-4367).

**Decisión:** las librerías se versionan en el repositorio (`prototipo/lib/`, luego vía gestor de paquetes en `apps/web`) con versión fija: pdf.js 6.5.438 (build legacy) y jsPDF 4.2.1. Se revisan cada mes.

**Consecuencias:** la app no depende de un CDN externo; actualizar implica un cambio explícito en el repositorio.
