import { offerReqs, offerScope, parseSearch } from "./busqueda";
import { setPsArea } from "./texto";
import type { Busqueda } from "./tipos";

/** Arma la búsqueda igual que computeSearch() del prototipo (sin aviso investigado con IA). */
export function armarBusqueda(puesto: string, aviso: string, area: string): Busqueda {
  setPsArea(area);
  const s = (parseSearch as (t: string) => Busqueda)(puesto + "\n" + (offerScope as (t: string) => string)(aviso));
  s.area = area;
  (offerReqs as (t: string, s: Busqueda) => void)(aviso, s);
  return s;
}
