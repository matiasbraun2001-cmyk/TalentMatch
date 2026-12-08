/* Logo de NUVORA: símbolo Umbral (arco con franja de luz) + logotipo dibujado a medida (trazo geométrico, A en arco).
   Es la versión horizontal oficial (docs/marca/svg/nuvora-horizontal-adaptativo.svg): cambia sola con el modo claro u oscuro
   (variables --nv-arco, --nv-luz y el color del texto, --marca). El nombre no se escribe con una fuente. */
const LETRAS: [number, string][] = [
  [0, "M7 100V0L73 100V0"],
  [110, "M7 0V60A33 33 0 0 0 73 60V0"],
  [220, "M7 0L42 100L77 0"],
  [334, "M50 7A43 43 0 1 1 49.99 7Z"],
  [464, "M7 100V7H38A25.5 25.5 0 0 1 38 58H7M36 58L70 100"],
  [570, "M7 100V40A33 33 0 0 1 73 40V100M7 66H73"],
];
const ARCO = "M24 90V50a26 26 0 0 1 52 0v40";

export function Logo({ alto = 30, texto = true }: { alto?: number; texto?: boolean }) {
  if (!texto)
    return (
      <span className="logo-nv">
        <svg viewBox="18 18 64 78" width={alto * 0.82} height={alto} aria-hidden="true">
          <path d={ARCO} fill="none" stroke="var(--nv-arco)" strokeWidth="11" />
          <rect x="45" y="54" width="10" height="36" rx="5" fill="var(--nv-luz)" />
        </svg>
      </span>
    );
  return (
    <span className="logo-nv">
      <svg viewBox="29 29 808 116" width={(alto * 808) / 116} height={alto} role="img" aria-label="NUVORA">
        <defs>
          <clipPath id="nv-logo-corte">
            <rect x="-5" y="0" width="660" height="100" />
          </clipPath>
        </defs>
        <g transform="scale(1.6)">
          <path d={ARCO} fill="none" stroke="var(--nv-arco)" strokeWidth="11" />
          <rect x="45" y="54" width="10" height="36" rx="5" fill="var(--nv-luz)" />
        </g>
        <g transform="translate(186 44)">
          <g fill="none" stroke="currentColor" strokeWidth="14" strokeLinejoin="miter" strokeMiterlimit="10" clipPath="url(#nv-logo-corte)">
            {LETRAS.map(([x, d]) => (
              <path key={x} transform={`translate(${x} 0)`} d={d} />
            ))}
          </g>
        </g>
      </svg>
    </span>
  );
}
