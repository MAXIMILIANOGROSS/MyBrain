// MyBrain · impact measurement: real funnels and control/variant comparison with uncertainty. Pure and deterministic (no network).
// Golden rule: with too little sample or too little time NO winner is declared; the answer is "insuficiente".
export type Grupo = { n: number; x: number }; // n = exposed, x = converted (unique sessions)
export type Opciones = { minPorGrupo?: number; minDias?: number; dias?: number };
export type Comparacion = { estado: "insuficiente" | "mejora" | "empeora" | "sin_diferencia"; motivo: string; tasaControl: number | null; tasaVariante: number | null; diferencia: number | null; ic95: [number, number] | null };
export const tasa = (g: Grupo) => (g.n > 0 ? g.x / g.n : null);
/** Wilson 95% interval for a proportion. */
export function wilson(g: Grupo, z = 1.96): [number, number] | null {
  if (g.n <= 0 || g.x < 0 || g.x > g.n) return null; const p = g.x / g.n, d = 1 + (z * z) / g.n;
  const c = (p + (z * z) / (2 * g.n)) / d, m = (z * Math.sqrt((p * (1 - p)) / g.n + (z * z) / (4 * g.n * g.n))) / d; return [Math.max(0, c - m), Math.min(1, c + m)];
}
export function comparar(control: Grupo, variante: Grupo, o: Opciones = {}): Comparacion {
  const minN = o.minPorGrupo ?? 200, minD = o.minDias ?? 7; const tc = tasa(control), tv = tasa(variante);
  const base = { tasaControl: tc, tasaVariante: tv, diferencia: tc !== null && tv !== null ? tv - tc : null, ic95: null as [number, number] | null };
  if (control.n < 0 || variante.n < 0 || control.x > control.n || variante.x > variante.n) return { ...base, estado: "insuficiente", motivo: "Inconsistent data." };
  if (control.n < minN || variante.n < minN) return { ...base, estado: "insuficiente", motivo: `Not enough sample: at least ${minN} exposed per group are needed (have ${control.n} and ${variante.n}).` };
  if ((o.dias ?? 0) < minD) return { ...base, estado: "insuficiente", motivo: `Window too short: at least ${minD} days are needed (have ${o.dias ?? 0}).` };
  const pc = control.x / control.n, pv = variante.x / variante.n; const se = Math.sqrt((pc * (1 - pc)) / control.n + (pv * (1 - pv)) / variante.n); const dif = pv - pc;
  const ic: [number, number] = [dif - 1.96 * se, dif + 1.96 * se]; const r = { ...base, diferencia: dif, ic95: ic };
  if (ic[0] > 0) return { ...r, estado: "mejora", motivo: "The 95% confidence interval is above zero." };
  if (ic[1] < 0) return { ...r, estado: "empeora", motivo: "The 95% confidence interval is below zero." };
  return { ...r, estado: "sin_diferencia", motivo: "The interval includes zero: no difference can be claimed." };
}
export type Barrera = { base: number; actual: number; maxSubida: number; n: number; minN?: number }; // guardrail, e.g. error rate
export const barreraRota = (b: Barrera) => b.n >= (b.minN ?? 200) && b.actual - b.base > b.maxSubida;
export type VeredictoCambio = "mantener" | "modificar" | "revertir" | "esperar";
/** Keep, modify, revert or wait. Never reverts on noise: enough evidence is required. */
export function decidirCambio(c: Comparacion, barreras: Barrera[] = []): { veredicto: VeredictoCambio; motivo: string } {
  if (barreras.some(barreraRota)) return { veredicto: "revertir", motivo: "A guardrail got worse with enough sample." };
  if (c.estado === "insuficiente") return { veredicto: "esperar", motivo: c.motivo };
  if (c.estado === "mejora") return { veredicto: "mantener", motivo: c.motivo };
  if (c.estado === "empeora") return { veredicto: "revertir", motivo: c.motivo };
  return { veredicto: "modificar", motivo: "No provable difference: try another variant." };
}
export type Evento = { sesion: string; evento: string };
/** Strict funnel: a session counts in a stage only if it went through all the previous ones. Unique sessions; repeats do not add. */
export function embudo(eventos: Evento[], etapas: string[]) {
  const por = new Map<string, Set<string>>(); for (const e of eventos) { if (!e.sesion) continue; (por.get(e.sesion) ?? por.set(e.sesion, new Set()).get(e.sesion)!).add(e.evento); }
  const vivas = new Set(por.keys()); let prev = -1;
  return etapas.map((et, i) => { for (const s of [...vivas]) if (!por.get(s)!.has(et)) vivas.delete(s); const n = vivas.size; const r = { etapa: et, sesiones: n, pasoDesdeAnterior: prev > 0 ? n / prev : i === 0 ? 1 : null }; prev = n; return r; });
}
