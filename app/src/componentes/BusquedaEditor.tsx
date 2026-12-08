import { useState } from "react";
import { AREAS, CATS, detectArea, type AreaId, type Pesos } from "../motor";

export interface DatosBusqueda { puesto: string; aviso: string; area: string; pesos: Pesos; areaManual: boolean }

const areas = AREAS as { id: string; name: string; w: Pesos }[];
const cats = CATS as { id: AreaId; short: string }[];

/** Puesto, aviso pegado y tipo de puesto. Pesos solo para administrador y acceso completo. */
export function BusquedaEditor({ datos, onCambio, editaPesos, puedeEditar }: {
  datos: DatosBusqueda; onCambio: (d: DatosBusqueda) => void; editaPesos: boolean; puedeEditar: boolean;
}) {
  const [abierto, setAbierto] = useState(false);
  const suma = Object.values(datos.pesos).reduce((a, b) => a + b, 0);
  const cambiarTexto = (campo: "puesto" | "aviso", v: string) => {
    const d = { ...datos, [campo]: v };
    if (!d.areaManual) {
      const a = (detectArea as (t: string) => string)(d.puesto + "\n" + d.aviso);
      if (a !== d.area) { d.area = a; d.pesos = { ...areas.find((x) => x.id === a)!.w }; }
    }
    onCambio(d);
  };
  return (
    <section className="tarjeta">
      <div className="fila">
        <p style={{ margin: 0, flex: 1 }}>Buscando <b>{datos.puesto || "sin puesto"}</b> · {areas.find((a) => a.id === datos.area)?.name}</p>
        <button type="button" className="pildora" aria-expanded={abierto} onClick={() => setAbierto(!abierto)}>Editar búsqueda y criterios</button>
      </div>
      {abierto && (
        <div>
          <label htmlFor="puesto">Puesto</label>
          <input id="puesto" value={datos.puesto} disabled={!puedeEditar} onChange={(e) => cambiarTexto("puesto", e.target.value)} />
          <label htmlFor="aviso">Aviso de empleo (pegá el texto)</label>
          <textarea id="aviso" rows={8} value={datos.aviso} disabled={!puedeEditar} onChange={(e) => cambiarTexto("aviso", e.target.value)} />
          <label htmlFor="areasel">Tipo de puesto</label>
          <select id="areasel" value={datos.area} disabled={!editaPesos} onChange={(e) => onCambio({ ...datos, area: e.target.value, areaManual: true, pesos: { ...areas.find((x) => x.id === e.target.value)!.w } })}>
            {areas.map((a) => <option key={a.id} value={a.id}>{a.name}</option>)}
          </select>
          <fieldset disabled={!editaPesos} className="pesos">
            <legend>Pesos {editaPesos ? "" : "(los cambia el administrador o el acceso completo)"}</legend>
            {cats.map((c) => (
              <div key={c.id} className="fila">
                <label htmlFor={"w-" + c.id} style={{ width: 120 }}>{c.short}</label>
                <input id={"w-" + c.id} type="range" min={0} max={50} step={1} value={datos.pesos[c.id]} onChange={(e) => onCambio({ ...datos, pesos: { ...datos.pesos, [c.id]: +e.target.value } })} />
                <output>{datos.pesos[c.id]} %</output>
              </div>
            ))}
            <p className={suma === 100 ? "suave" : "aviso"}>Suman {suma} %{suma === 100 ? "" : ". Se reparten en proporción para llegar a 100."}</p>
          </fieldset>
        </div>
      )}
    </section>
  );
}
