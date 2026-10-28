// MyBrain · autonomy policy (pure, no network, no database). A deterministic policy, NOT an AI, decides what runs by itself and what waits for you.
export type Riesgo = "bajo" | "medio" | "alto" | "critico";
export type Mejora = { categoria: string; riesgo: Riesgo; reversible: boolean; medible: boolean; ejecutor: boolean };
export type Contexto = { pausado: boolean; autoHoy: number; maxAutoDia: number; apagadoAutomatico?: boolean };
export type Decision = { modo: "auto" | "aprobacion"; motivo: string };
/** Hard ceiling: configuration can lower it, never raise it. */
export const MAX_AUTO_DIA = 10;
export type ConfigPolitica = { categoriasAuto: readonly string[]; categoriasSiempreConPersona: readonly string[] };
/** Safe default: nothing runs by itself until you list categories you trust. Money, legal and code always need a person. */
export const POLITICA_POR_DEFECTO: ConfigPolitica = { categoriasAuto: [], categoriasSiempreConPersona: ["codigo", "precio", "gasto", "legal"] };

export function decidir(m: Mejora, c: Contexto, cfg: ConfigPolitica = POLITICA_POR_DEFECTO): Decision {
  if (cfg.categoriasSiempreConPersona.includes(m.categoria) || m.riesgo === "critico") return { modo: "aprobacion", motivo: "Category or risk that always requires your approval." };
  if (c.pausado) return { modo: "aprobacion", motivo: "Autonomy is paused: everything waits for you." };
  if (c.apagadoAutomatico) return { modo: "aprobacion", motivo: "Automatic shutdown after a recent reversal." };
  if (m.riesgo !== "bajo") return { modo: "aprobacion", motivo: `Risk ${m.riesgo}: needs your approval.` };
  if (!cfg.categoriasAuto.includes(m.categoria)) return { modo: "aprobacion", motivo: "Category without permission to run by itself." };
  if (!m.reversible) return { modo: "aprobacion", motivo: "Cannot be reverted: needs your approval." };
  if (!m.medible) return { modo: "aprobacion", motivo: "No metric to check the result." };
  if (!m.ejecutor) return { modo: "aprobacion", motivo: "No automatic executor for this action." };
  if (c.autoHoy >= Math.min(c.maxAutoDia, MAX_AUTO_DIA)) return { modo: "aprobacion", motivo: "Daily limit of automatic changes reached." };
  return { modo: "auto", motivo: "Low risk, reversible, measurable and allowed to run by itself." };
}
export type Evaluacion = "mejora" | "neutra" | "empeora" | "sin_datos";
/** Before/after comparison of a metric. sentido "sube" = higher is better. No data → "sin_datos", never success. */
export function evaluar(antes: number | null, despues: number | null, sentido: "sube" | "baja" = "sube"): Evaluacion {
  if (antes === null || despues === null || !Number.isFinite(antes) || !Number.isFinite(despues)) return "sin_datos";
  const d = despues - antes; if (d === 0) return "neutra";
  return (sentido === "sube" ? d > 0 : d < 0) ? "mejora" : "empeora";
}
export const debeRevertir = (v: Evaluacion) => v === "empeora";
/** With `limite` or more recent reversals, autonomy switches itself off (safe by default). */
export const apagarPorReversiones = (reversionesRecientes: number, limite = 2) => reversionesRecientes >= limite;
