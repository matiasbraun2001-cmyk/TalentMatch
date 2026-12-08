import { offerReqs, offerScope, parseSearch } from "./busqueda";
import { setPsArea } from "./texto";
import type { Busqueda } from "./tipos";

/** Arma la búsqueda igual que computeSearch() del prototipo (sin aviso investigado con IA). */
export function armarBusqueda(puesto: string, aviso: string, area: string): Busqueda {
  setPsArea(area);
  const s = parseSearch(puesto + "\n" + offerScope(aviso));
  s.area = area;
  offerReqs(aviso, s);
  return s;
}
