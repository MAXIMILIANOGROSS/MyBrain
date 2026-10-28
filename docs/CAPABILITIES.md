# MyBrain capabilities

Honest inventory. Status: **tested** = covered by `npm test` (pure logic, no network). Nothing here has been verified against a live Supabase/LLM from this repo's CI.

| Capability | Location | Status |
|---|---|---|
| Observe → measure → learn → propose cycle | `src/ciclo.ts`, `src/nucleo.ts` | implemented; core logic tested |
| SHA-256 hash of the exact approved action | `src/nucleo.ts` | tested |
| Persistence (cycles, decisions, memory, results) | `supabase/maxi.sql` | implemented; not verified live |
| CLI (`ciclo`, `pendientes`) | `src/cli.ts` | implemented |
| Daily cycle workflow (guarded by `vars.MAXI_ACTIVO`) | `.github/workflows/ciclo.yml` | implemented; GitHub cron is not punctual |
| Impact statistics (rate, Wilson interval, compare, funnel, change decision) | `src/estadistica.ts` | tested |
| Generic autonomy policy (auto only if allowed category + low risk + reversible + measurable; code/price/spend/legal always need a person; auto-off after repeated reversals) | `src/politica.ts` | tested |
| Hive ("colmena"): agent selection, attribution, prompts | `src/colmena.ts` | tested |
| CI running the test suite | `.github/workflows/test.yml` | added |

## Not in this repo (lives in island-crew-web)
Code-engineering dispatcher (GitHub Actions + PR + safe merge), production smoke verification, heartbeat endpoint, module registry, Virtual Office UI, meeting ("reunión") flow, revenue/commercial engine (no real evidence yet).
