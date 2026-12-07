# ADR-0001: Backend con servicio gestionado para el MVP

Estado: propuesto (requiere aprobación de Matias por costo y alojamiento de datos) · Fecha: 2026-12-06 · Autor: Gonzalo

**Contexto:** un solo desarrollador (Mateo); se necesita login real, roles, base multiempresa y archivos cifrados.

**Decisión propuesta:** opción A, servicio gestionado (Postgres + login + archivos, por ejemplo Supabase), con la lógica de negocio en una API propia en Node.js + TypeScript para poder migrar a infraestructura propia (opción B). Frontend en React + TypeScript.

**Alternativas:** B) API propia (NestJS) + Postgres en la nube; C) seguir en artifacts de Claude (descartada para producción: sin multiempresa ni login real).

**Consecuencias:** dependencia de un proveedor; hay que revisar región de alojamiento y transferencia internacional (art. 12, Ley 25.326).
