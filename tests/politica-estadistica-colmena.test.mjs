import test from "node:test"; import assert from "node:assert/strict";
import { decidir, evaluar, debeRevertir, apagarPorReversiones, MAX_AUTO_DIA, POLITICA_POR_DEFECTO } from "../src/politica.ts";
import { comparar, wilson, decidirCambio, embudo, barreraRota } from "../src/estadistica.ts";
import { elegirAgentes, atribuir, promptAgente } from "../src/colmena.ts";
const cfg = { ...POLITICA_POR_DEFECTO, categoriasAuto: ["contenido"] };
const base = { categoria: "contenido", riesgo: "bajo", reversible: true, medible: true, ejecutor: true }, ctx = { pausado: false, autoHoy: 0, maxAutoDia: 10 };
test("policy: nothing runs by itself by default; allowed low-risk reversible measurable work does", () => {
  assert.equal(decidir(base, ctx).modo, "aprobacion"); assert.equal(decidir(base, ctx, cfg).modo, "auto");
});
test("policy: money, legal and code always need a person, even if listed as auto", () => {
  const abierta = { categoriasAuto: ["codigo", "gasto"], categoriasSiempreConPersona: ["codigo", "gasto"] };
  for (const c of ["codigo", "gasto"]) assert.equal(decidir({ ...base, categoria: c }, ctx, abierta).modo, "aprobacion");
});
test("policy: pause, shutdown, daily cap, risk and missing safeguards stop autonomy", () => {
  assert.equal(decidir(base, { ...ctx, pausado: true }, cfg).modo, "aprobacion"); assert.equal(decidir(base, { ...ctx, apagadoAutomatico: true }, cfg).modo, "aprobacion");
  assert.equal(decidir(base, { ...ctx, autoHoy: MAX_AUTO_DIA }, cfg).modo, "aprobacion"); assert.equal(decidir(base, { ...ctx, autoHoy: 999, maxAutoDia: 999 }, cfg).modo, "aprobacion");
  for (const r of ["medio", "alto", "critico"]) assert.equal(decidir({ ...base, riesgo: r }, ctx, cfg).modo, "aprobacion");
  for (const k of ["reversible", "medible", "ejecutor"]) assert.equal(decidir({ ...base, [k]: false }, ctx, cfg).modo, "aprobacion");
});
test("policy: evaluar never assumes success without data; two reversals switch autonomy off", () => {
  assert.equal(evaluar(null, 4), "sin_datos"); assert.equal(evaluar(5, 6), "mejora"); assert.equal(evaluar(5, 4, "baja"), "mejora"); assert.equal(debeRevertir(evaluar(5, 4)), true);
  assert.equal(apagarPorReversiones(1), false); assert.equal(apagarPorReversiones(2), true);
});
test("stats: no winner with small sample or short window; clear difference is detected", () => {
  assert.equal(comparar({ n: 50, x: 10 }, { n: 50, x: 30 }, { dias: 10 }).estado, "insuficiente");
  assert.equal(comparar({ n: 1000, x: 100 }, { n: 1000, x: 200 }, { dias: 3 }).estado, "insuficiente");
  assert.equal(comparar({ n: 1000, x: 100 }, { n: 1000, x: 200 }, { dias: 10 }).estado, "mejora");
  assert.equal(comparar({ n: 1000, x: 100 }, { n: 1000, x: 102 }, { dias: 10 }).estado, "sin_diferencia");
  const w = wilson({ n: 100, x: 50 }); assert.ok(w[0] < 0.5 && w[1] > 0.5); assert.equal(wilson({ n: 0, x: 0 }), null);
});
test("stats: decidirCambio waits, keeps or reverts only with evidence; guardrail breaks revert", () => {
  assert.equal(decidirCambio(comparar({ n: 10, x: 1 }, { n: 10, x: 5 })).veredicto, "esperar");
  assert.equal(decidirCambio(comparar({ n: 1000, x: 100 }, { n: 1000, x: 200 }, { dias: 10 })).veredicto, "mantener");
  assert.equal(decidirCambio(comparar({ n: 1000, x: 200 }, { n: 1000, x: 100 }, { dias: 10 })).veredicto, "revertir");
  assert.equal(barreraRota({ base: 0.01, actual: 0.05, maxSubida: 0.02, n: 500 }), true); assert.equal(barreraRota({ base: 0.01, actual: 0.05, maxSubida: 0.02, n: 50 }), false);
});
test("stats: strict funnel counts unique sessions and requires every previous stage", () => {
  const ev = [{ sesion: "a", evento: "visita" }, { sesion: "a", evento: "visita" }, { sesion: "a", evento: "registro" }, { sesion: "b", evento: "visita" }, { sesion: "c", evento: "registro" }];
  const r = embudo(ev, ["visita", "registro"]); assert.deepEqual(r.map((x) => x.sesiones), [2, 1]); assert.equal(r[1].pasoDesdeAnterior, 0.5);
});
test("hive: rotation is deterministic, covers everyone over time, and proposals are attributed", () => {
  const ag = ["e", "d", "c", "b", "a"].map((id) => ({ id, nombre: id, rol: "r" })); const dia = (n) => `2026-01-${String(n).padStart(2, "0")}`;
  assert.deepEqual(elegirAgentes(ag, dia(1)), elegirAgentes(ag, dia(1))); assert.deepEqual(elegirAgentes([], dia(1)), []);
  assert.equal(new Set([1, 2, 3, 4, 5].flatMap((d) => elegirAgentes(ag, dia(d)).map((x) => x.id))).size, 5);
  const p = atribuir({ titulo: "t", razon: "r", metrica: "m", objetivo: 1, accion: { tipo: "otro", agente: "otro", detalle: "d" } }, "a"); assert.equal(p.accion.agente, "a"); assert.equal(p.accion.tipo, "tarea_oficina");
  assert.match(promptAgente("Biz.", ag[0], ["m1"], { m1: null }, [], []).usuario, /no data/);
});
