// MyBrain · hive core: several named agents take turns proposing initiatives from their own role. Pure (no network).
// Only PROPOSES; approval stays with you (same exact-hash mechanism as the main cycle).
import type { Propuesta } from "./nucleo.ts";
export type Agente = { id: string; nombre: string; rol: string; personalidad?: string };
export const AGENTES_POR_DIA = 3;
export const MAX_ABIERTAS_COLMENA = 5;
export const ORIGEN = "colmena";

/** Deterministic rotation: a different group each day, so every agent gets a turn. */
export function elegirAgentes<T extends { id: string }>(agentes: T[], fechaISO: string, n = AGENTES_POR_DIA): T[] {
  const orden = [...agentes].sort((a, b) => a.id.localeCompare(b.id));
  if (!orden.length) return [];
  const dia = Math.floor(new Date(fechaISO.slice(0, 10) + "T00:00:00Z").getTime() / 86400000);
  const ini = ((dia * n) % orden.length + orden.length) % orden.length;
  return Array.from({ length: Math.min(n, orden.length) }, (_, i) => orden[(ini + i) % orden.length]);
}
/** A proposal is always attributed to the agent that makes it, whatever the model wrote. */
export function atribuir(p: Propuesta, id: string): Propuesta { return { ...p, accion: { ...p.accion, tipo: "tarea_oficina", agente: id } }; }
export function promptAgente(negocio: string, a: Agente, metricas: readonly string[], obs: Record<string, number | null>, memoria: string[], abiertas: string[]): { sistema: string; usuario: string } {
  return {
    sistema:
      `You are ${a.nombre}, ${a.rol}. Business context: ${negocio} Personality: ${a.personalidad || "professional and direct"}. ` +
      "Think from YOUR role. Propose ONE small, concrete, measurable, free initiative, or none if you have nothing useful today (better to propose nothing than to fill space). " +
      "Do not invent data. Never propose spending money, mass messaging, publishing or touching user data: only preparatory work (drafts, analysis, plans) for the owner to review. Do not repeat what is already proposed. " +
      `Reply ONLY with JSON: {"titulo":"","razon":"","metrica":"${metricas.join("|")}","objetivo":0,"accion":{"tipo":"tarea_oficina","detalle":""}} or {"nada":true,"motivo":""}.`,
    usuario:
      "REAL DATA NOW:\n" + Object.entries(obs).map(([k, v]) => `- ${k}: ${v ?? "no data"}`).join("\n") +
      "\n\nLEARNINGS AND OWNER DECISIONS:\n" + (memoria.length ? memoria.map((m) => "- " + m).join("\n") : "- (none yet)") +
      "\n\nALREADY PROPOSED AND PENDING (do not repeat):\n" + (abiertas.length ? abiertas.map((m) => "- " + m).join("\n") : "- (nothing)"),
  };
}
