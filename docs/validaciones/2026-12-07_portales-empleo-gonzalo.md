# ¿Se puede conectar TalentMatch a Computrabajo, ZonaJobs y Bumeran?

Fecha: 2026-12-07 · Rol: Gonzalo (arquitectura) · Estado: respuesta a la consulta de Matias.

## Respuesta corta

**Sí, pero solo por convenio con cada portal, no "automáticamente" desde afuera.** Ninguno de los tres ofrece una API pública abierta para que cualquier sistema lea sus avisos y descargue los CV de los postulantes.

- Las integraciones que existen son acuerdos comerciales con los portales.
- Las usan sistemas de reclutamiento (ATS) como HiringRoom o Manatal, y casi siempre a través del contrato que la empresa cliente ya tiene con el portal.
- Leer los avisos o los CV con robots (scraping) no es una opción:
  - los términos de uso de los portales lo prohíben;
  - los CV son datos personales que el candidato le dio al portal para otra finalidad (Ley 25.326, art. 4 y 5);
  - para una app que quiere vender a bancos es un riesgo inaceptable.

## Qué existe hoy

| Portal | Grupo | Integración conocida | Qué permite |
| --- | --- | --- | --- |
| Bumeran / ZonaJobs | Jobint (también Laborum, Konzerta, Multitrabajos) | ATS integrados, como [HiringRoom](https://intercom.help/hiringroom/es/articles/8386498-publicar-aviso-talento-select-bumeran-zonajobs-laborum-konzerta-multitrabajos) o [Manatal "mis propios contratos"](https://www.manatal.com/es/integrations/my-contract-bumeran) | Publicar el aviso desde el ATS. Bajar el CV de un postulante consume créditos de búsqueda del contrato de la empresa. |
| Computrabajo | Redarbor (tiene su propio ATS, Pandapé) | Sin API pública. Las integraciones van por acuerdo con Redarbor ([aviso legal](https://ar.computrabajo.com/avisolegal/)). | A confirmar con el área comercial de Redarbor |

Hay "scrapers" de terceros que leen estos portales, por ejemplo en Apify. No los recomendamos, por los motivos de arriba.

## Qué proponemos (de menor a mayor esfuerzo)

1. **Ya funciona:** pegar el link del aviso en TalentMatch. La app lee el aviso público y arma la búsqueda.
2. **Versión 1, sin convenio:**
   - Cada aviso que se publica en los portales indica que los CV se manden a una casilla de mail propia de la búsqueda (por ejemplo `busquedas@empresa`).
   - TalentMatch lee esa casilla con el conector de mail que ya tiene, y analiza y ordena los CV solo.
   - El candidato se postula por su cuenta y acepta el aviso de privacidad, así que no hay problema legal.
   - **Recomendación para la versión 1.**
3. **Versión 1, con la cuenta del portal de la empresa:**
   - RR. HH. exporta los postulantes del portal (Excel o PDF, según el plan contratado) y los arrastra a TalentMatch.
   - Es manual, pero lleva un minuto.
4. **Versión 2, con convenio:**
   - Pedir a Jobint (Bumeran y ZonaJobs) y a Redarbor (Computrabajo) el programa de integración para ATS.
   - Hace falta una empresa constituida, el contrato de encargado (ver la revisión de Laura) y, según el portal, que la empresa cliente tenga plan pago.
   - Con eso, TalentMatch publica el aviso y recibe los postulantes de forma automática.
5. **Formulario propio (pendiente):** cuando exista el backend, un link de postulación de TalentMatch para poner en cualquier aviso. Es la vía más limpia y no depende de nadie.

## Para decidir (Matias)

- [ ] ¿Avanzamos con la opción 2 (casilla de mail por búsqueda) para la versión 1?
- [ ] ¿Contactamos a Jobint y a Redarbor para conocer las condiciones del convenio? Hace falta tener definida la empresa o el titular comercial.
