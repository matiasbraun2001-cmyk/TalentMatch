# ADR-0003: Temas por empresa con tokens de diseño

Estado: aceptado (prototipo) · Fecha: 2026-12-07

**Decisión:** cada empresa tiene una configuración propia (nombre, logo, color de acción, color de marca, acento, fondo, tipografía de títulos, texto institucional) que se aplica como variables CSS sobre tokens de uso. Claro y oscuro: cada token tiene valor claro y oscuro; el modo sigue al dispositivo y se puede fijar a mano.

**Reglas:** contraste mínimo 4,5:1 (WCAG AA) validado al guardar; logo solo con autorización del titular (Ley 22.362); ejemplos con empresas genéricas.

**Prototipo:** configuración en el navegador (`tm-orgs`). **Versión 1:** tabla de temas por empresa en la base, editable solo por Administrador.
