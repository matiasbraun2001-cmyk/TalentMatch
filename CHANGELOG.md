# Historial de cambios

## 2026-12-07 — Prototipo
- Seguridad: pdf.js 3.11.174 (vulnerable a CVE-2024-4367) reemplazado por 6.5.438 con `isEvalSupported: false`; jsPDF 2.5.1 → 4.2.1. Ambas librerías empaquetadas en `prototipo/lib/` (sin CDN). Cierra G-T01 y G-T03.
- Fuera de Claude, el historial con CV queda solo en memoria y se borran restos en localStorage. Cierra G-T04 en el prototipo.
- Botón "Empresa": nombre, logo, colores, tipografía y texto por empresa, con contraste AA obligatorio y casilla de autorización del logo (RF-12). Ejemplos genéricos "Banco azul" y "Banco rojo".
- Modo Auto / Claro / Oscuro con preferencia guardada (RF-13).
- Revisión humana obligatoria antes de exportar la comparación; el PDF muestra revisor, fecha, pesos y empresa (RF-08, RF-10).

## 2026-12-06 — Diagnóstico inicial
- Diagnóstico técnico, requerimientos v0.1, entrevista funcional, primera auditoría y hoja de ruta.
