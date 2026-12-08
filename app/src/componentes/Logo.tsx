/* Logo de NUVORA: símbolo Umbral (arco con franja de luz). Cambia solo con el modo claro u oscuro (variables --nv-arco y --nv-luz). */
export function Logo({ alto = 30, texto = true }: { alto?: number; texto?: boolean }) {
  return (
    <span className="logo-nv">
      <svg viewBox="18 18 64 78" width={alto * 0.82} height={alto} aria-hidden="true">
        <path d="M24 90V50a26 26 0 0 1 52 0v40" fill="none" stroke="var(--nv-arco)" strokeWidth="11" />
        <rect x="45" y="54" width="10" height="36" rx="5" fill="var(--nv-luz)" />
      </svg>
      {texto && <span className="logo-nv-texto">NUVORA</span>}
    </span>
  );
}
