# Generates README.md (EN) and README.es.md (ES) in the Island Crew visual style. Usage: python3 scripts/gen_readme.py
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import readme_kit as K

LI = "https://www.linkedin.com/in/maximiliano-olmos-sanchez/"
ME = f"[Maximiliano Olmos Sánchez]({LI})"
U = "docs/assets/ui/"
NAVK = ["what", "loop", "safety", "start", "arch", "license"]
ANCH = ["a-what", "a-loop", "a-safety", "a-start", "a-arch", "a-license"]
STACK = [("TypeScript", "strip-types", "3178C6", "typescript"), ("Node.js", "22", "339933", "nodedotjs"), ("Supabase", "free tier", "3ECF8E", "supabase"),
         ("GitHub Actions", "daily cycle", "2088FF", "githubactions"), ("OpenAI-compatible", "Groq · OpenRouter · Ollama", "873DFF", None), ("SHA-256", "exact approval", "FFB52E", None), ("node:test", "CI", "FF6B47", None)]


def hero(fn, title, sub, steps):
    n = len(steps); cx, cy, r = 760, 200, 120
    pts = [(cx + r * math.cos(-math.pi / 2 + i * 2 * math.pi / n), cy + r * math.sin(-math.pi / 2 + i * 2 * math.pi / n)) for i in range(n)]
    cols = [K.CY, K.VI, K.SU, K.CO, K.GR]
    nodes = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="34" fill="url(#bg)" stroke="{cols[i]}" stroke-width="2.5"><animate attributeName="stroke-opacity" values=".3;1;.3" dur="{n}s" begin="{i}s" repeatCount="indefinite"/></circle>'
                    f'<text x="{x:.0f}" y="{y+4:.0f}" text-anchor="middle" {K.FONT} font-size="10.5" font-weight="800" fill="{K.INK}">{K.e(s)}</text>' for i, ((x, y), s) in enumerate(zip(pts, steps)))
    circ = f"M{cx} {cy-r} A{r} {r} 0 1 1 {cx-0.01} {cy-r}"
    K._w(fn, f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="400" viewBox="0 0 1000 400">{K.DEFS}
<rect width="1000" height="400" rx="16" fill="url(#bg)"/><rect width="1000" height="400" rx="16" fill="url(#px)"/>
<text x="50" y="150" {K.FONT} font-size="78" font-weight="800" fill="url(#g)" filter="url(#glow)">{K.e(title)}</text>
<text x="54" y="196" {K.FONT} font-size="18" fill="{K.INK}" letter-spacing="2">{K.e(sub[0])}</text>
<text x="54" y="226" {K.FONT} font-size="15" fill="{K.CY}" opacity=".85">// {K.e(sub[1])}</text>
<rect x="54" y="250" width="380" height="2" fill="url(#g)"/>
<rect x="54" y="248" width="40" height="6" rx="3" fill="{K.SU}" filter="url(#glow)"><animate attributeName="x" values="54;394;54" dur="5s" repeatCount="indefinite"/></rect>
<text x="54" y="300" {K.FONT} font-size="13" fill="{K.INK}" opacity=".6">{K.e(sub[2])}</text>
<path d="{circ}" fill="none" stroke="{K.CY}" stroke-opacity=".7" stroke-width="2" stroke-dasharray="5 7"><animate attributeName="stroke-dashoffset" from="24" to="0" dur="1s" repeatCount="indefinite"/></path>
<circle r="7" fill="{K.SU}" filter="url(#glow)"><animateMotion dur="{n}s" repeatCount="indefinite" path="{circ}"/></circle>
{nodes}
<text x="{cx}" y="{cy-4}" text-anchor="middle" {K.FONT} font-size="22" font-weight="800" fill="{K.SU}" filter="url(#glow)">{K.e(sub[4])}</text>
<text x="{cx}" y="{cy+18}" text-anchor="middle" {K.FONT} font-size="11" fill="{K.INK}" opacity=".7">{K.e(sub[3])}</text>
<circle cx="965" cy="30" r="5" fill="{K.GR}"><animate attributeName="opacity" values="1;.25;1" dur="1.6s" repeatCount="indefinite"/></circle>
</svg>''')


L = {
"en": dict(file="README.md", nav=["WHAT IT IS", "THE LOOP", "SAFETY", "QUICK START", "ARCHITECTURE", "LICENSE"],
 hero=("MYBRAIN", ["YOUR SECOND SELF", "observe · propose · approve · measure · learn", "free · open source · MIT", "one action", "1/day"], ["OBSERVE", "PROPOSE", "APPROVE", "MEASURE", "LEARN"]),
 tag="A “second self” for your business: one measurable action a day, approved by you, measured with real data.",
 sec=[("WHAT IT IS", "a daily decision loop for your business"), ("THE LOOP", "five steps, every day"), ("SAFETY BY DESIGN", "it never acts behind your back"),
      ("QUICK START", "running in five steps"), ("ARCHITECTURE", "pure core, Supabase memory, daily cron"), ("TECH STACK", "small, free and testable"),
      ("CAPABILITIES", "an honest inventory"), ("LICENSE & CREDITS", "MIT · keep the credit")],
 stats=[("1", "ACTION / DAY"), ("SHA-256", "EXACT APPROVAL"), ("€0", "TO RUN"), ("MIT", "LICENSE")],
 ticker=["OBSERVES REAL DATA", "ONE ACTION A DAY", "YOU APPROVE THE EXACT VERSION", "NO DATA = NO CONCLUSION", "NEVER SPENDS ON ITS OWN", "FREE TIER FRIENDLY", "MADE IN THE CANARY ISLANDS"],
 pipe=(["OBSERVE", "MEASURE", "LEARN", "PROPOSE", "APPROVE", "EXECUTE"], ["real tables", "Wilson 95%", "your yes / no", "1 action", "exact hash", "your hook"]),
 cards=[("shield", "EXACT APPROVAL", "Approval is tied to the SHA-256 of the action you saw. Changed? It cannot run."),
        ("chart", "HONEST STATISTICS", "Wilson intervals and minimum samples: too little data means no winner."),
        ("brain", "AUTONOMY POLICY", "A deterministic rule, not an AI, decides what may run by itself."),
        ("office", "THE HIVE", "Named agents take turns proposing ideas from their own role."),
        ("book", "MEMORY", "Cycles, decisions, results and lessons stored in Supabase."),
        ("up", "DAILY CYCLE", "A GitHub Actions cron runs the loop, guarded by MAXI_ACTIVO.")],
 what="MyBrain is a **second self** for your business. Every day it **observes real data**, **proposes one single measurable action**, **waits for your approval**, **measures the result** and **learns** from what you approve or reject.",
 safety=["Your approval is tied to the **exact version** (SHA-256 hash) of the action you saw. If it changes, it cannot run.", "It **never** sends messages or spends money on its own. You decide what happens on approval (the `ejecutar` hook).",
         "**No data, no conclusions**: a metric without data is “no data”, never a success.", "Code, prices, spending and legal changes **always** need a person; auto-mode switches itself off after repeated reversals."],
 steps=["Create a Supabase project and run `supabase/maxi.sql` in the SQL editor.", "Edit `src/maxi.config.ts` (your business and the tables you want to measure).", "Copy `.env.example` to `.env` and fill it in. Then `npm install`.",
        "Try it: `node --env-file=.env --experimental-strip-types src/cli.ts ciclo`, then `pendientes`, then `aprobar <id>`.", "Automatic: in GitHub add the secrets (`SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY`, `LLM_*`) and set the variable `MAXI_ACTIVO=true`."],
 tests="`npm test` runs the pure-logic suite (no network), also in CI on every push.",
 mer=("Your data<br>Supabase tables", "ciclo.ts<br>observe · measure · learn", "LLM<br>any OpenAI-compatible", "nucleo.ts<br>parse · SHA-256", "Proposal<br>1 per day", "You<br>approve / reject", "politica.ts<br>auto or person", "ejecutar<br>your hook", "Memory<br>maxi.sql", "Daily cron<br>GitHub Actions"),
 caps="See [docs/CAPABILITIES.md](docs/CAPABILITIES.md) for what is implemented, what is tested and what still lives elsewhere.",
 lic=f"MIT License. Created by {ME} (Island Crew). If you use or adapt this project, please keep this credit and the LICENSE notice.",
 credit=f"Created by **{ME}** for Island Crew", made="Made in the Canary Islands 🌴",
 h=["🧠 What it is", "🔁 The loop", "🛡️ Safety by design", "🚀 Quick start", "🏗️ Architecture", "🛠️ Tech stack", "📋 Capabilities", "📜 License & credits"]),
"es": dict(file="README.es.md", nav=["QUÉ ES", "EL CICLO", "SEGURIDAD", "EMPEZAR", "ARQUITECTURA", "LICENCIA"],
 hero=("MYBRAIN", ["TU SEGUNDO YO", "observa · propone · apruebas · mide · aprende", "gratis · código abierto · MIT", "una acción", "1/día"], ["OBSERVA", "PROPONE", "APRUEBAS", "MIDE", "APRENDE"]),
 tag="Un «segundo yo» para tu negocio: una acción medible al día, aprobada por ti y medida con datos reales.",
 sec=[("QUÉ ES", "un ciclo diario de decisiones para tu negocio"), ("EL CICLO", "cinco pasos, cada día"), ("SEGURO POR DISEÑO", "nunca actúa a tus espaldas"),
      ("EMPEZAR", "en marcha en cinco pasos"), ("ARQUITECTURA", "núcleo puro, memoria en Supabase y cron diario"), ("TECNOLOGÍA", "pequeña, gratuita y con pruebas"),
      ("CAPACIDADES", "inventario honesto"), ("LICENCIA Y CRÉDITOS", "MIT · mantén el crédito")],
 stats=[("1", "ACCIÓN / DÍA"), ("SHA-256", "APROBACIÓN EXACTA"), ("0 €", "FUNCIONAR"), ("MIT", "LICENCIA")],
 ticker=["OBSERVA DATOS REALES", "UNA ACCIÓN AL DÍA", "APRUEBAS LA VERSIÓN EXACTA", "SIN DATOS NO HAY CONCLUSIÓN", "NUNCA GASTA POR SU CUENTA", "PLANES GRATUITOS", "HECHO EN CANARIAS"],
 pipe=(["OBSERVA", "MIDE", "APRENDE", "PROPONE", "APRUEBAS", "EJECUTA"], ["tablas reales", "Wilson 95%", "tu sí / no", "1 acción", "hash exacto", "tu gancho"]),
 cards=[("shield", "APROBACIÓN EXACTA", "Tu aprobación va ligada al SHA-256 de lo que viste. Si cambia, no se ejecuta."),
        ("chart", "ESTADÍSTICA HONESTA", "Intervalos de Wilson y muestras mínimas: con pocos datos no hay ganador."),
        ("brain", "POLÍTICA DE AUTONOMÍA", "Una regla fija, no una IA, decide qué puede ir solo."),
        ("office", "LA COLMENA", "Agentes con nombre proponen por turnos desde su propio rol."),
        ("book", "MEMORIA", "Ciclos, decisiones, resultados y lecciones guardados en Supabase."),
        ("up", "CICLO DIARIO", "Un cron de GitHub Actions lo ejecuta, protegido por MAXI_ACTIVO.")],
 what="MyBrain es un **segundo yo** para tu negocio. Cada día **observa datos reales**, **propone una sola acción medible**, **espera tu aprobación**, **mide el resultado** y **aprende** de lo que apruebas o rechazas.",
 safety=["Tu aprobación va ligada a la **versión exacta** (hash SHA-256) de la acción que viste. Si cambia, no se puede ejecutar.", "**Nunca** envía mensajes ni gasta dinero por su cuenta. Tú decides qué pasa al aprobar (el gancho `ejecutar`).",
         "**Sin datos no hay conclusiones**: una métrica sin datos es «sin datos», nunca un éxito.", "Código, precios, gastos y temas legales **siempre** necesitan una persona; el modo automático se apaga solo tras varias marchas atrás."],
 steps=["Crea un proyecto en Supabase y ejecuta `supabase/maxi.sql` en el SQL Editor.", "Edita `src/maxi.config.ts` (tu negocio y las tablas que quieres medir).", "Copia `.env.example` a `.env` y rellénalo. Después `npm install`.",
        "Pruébalo: `node --env-file=.env --experimental-strip-types src/cli.ts ciclo`, luego `pendientes` y luego `aprobar <id>`.", "Automático: en GitHub añade los secretos (`SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY`, `LLM_*`) y la variable `MAXI_ACTIVO=true`."],
 tests="`npm test` ejecuta las pruebas de la lógica pura (sin red), también en CI en cada subida.",
 mer=("Tus datos<br>tablas de Supabase", "ciclo.ts<br>observa · mide · aprende", "IA<br>cualquier API compatible", "nucleo.ts<br>analiza · SHA-256", "Propuesta<br>1 al día", "Tú<br>apruebas / rechazas", "politica.ts<br>solo o con persona", "ejecutar<br>tu gancho", "Memoria<br>maxi.sql", "Cron diario<br>GitHub Actions"),
 caps="Consulta [docs/CAPABILITIES.md](docs/CAPABILITIES.md): qué está hecho, qué tiene pruebas y qué vive en otro proyecto.",
 lic=f"Licencia MIT. Creado por {ME} (Island Crew). Si usas o adaptas este proyecto, mantén este crédito y el aviso de la licencia.",
 credit=f"Creado por **{ME}** para Island Crew", made="Hecho en Canarias 🌴",
 h=["🧠 Qué es", "🔁 El ciclo", "🛡️ Seguro por diseño", "🚀 Empezar", "🏗️ Arquitectura", "🛠️ Tecnología", "📋 Capacidades", "📜 Licencia y créditos"]),
}
from readme_langs_extra import EXTRA
L.update(EXTRA)


def svgs():
    K.OUT = "docs/assets/ui"; K.pulse()
    for k, x in L.items():
        hero(f"hero-{k}.svg", x["hero"][0], x["hero"][1], x["hero"][2])
        for n, lab, col in zip(NAVK, x["nav"], [K.CY, K.VI, K.SU, K.CY, K.VI, K.CO]):
            K.nav(f"{k}-{n}", lab, col)
        for i, (a, b) in enumerate(x["sec"]):
            K.section(f"section-{k}-{i+1}.svg", f"{i+1:02d}", a, b)
        K.stats(f"stats-{k}.svg", [(a, b, c) for (a, b), c in zip(x["stats"], [K.SU, K.CY, K.VI, K.CO])])
        K.ticker(f"ticker-{k}.svg", x["ticker"])
        K.pipeline(f"pipeline-{k}.svg", *x["pipe"])
        for i, (ic, ti, tx) in enumerate(x["cards"]):
            K.card(f"feature-{k}-{i+1}.svg", ic, ti, K.wrap(tx), [K.CY, K.VI, K.SU, K.CO, K.CY, K.VI][i])


def build(k):
    x = L[k]; o = []; a = o.append

    def H(i, anchor=None):
        if anchor: a(f'\n<a id="{anchor}"></a>\n')
        a(f'\n<img src="{U}section-{k}-{i}.svg" alt="{x["sec"][i-1][0]}" width="100%">\n\n## {x["h"][i-1]}\n\n')

    a('<div align="center">\n\n<p>🌐 ' + " ".join(f'<a href="{f}"><img src="https://img.shields.io/badge/{n}-{"00D9FF" if c == k else "161B22"}?style=flat-square&labelColor=07132D" alt="{n}"></a>' for c, n, f in [("en", "English", "README.md"), ("es", "Espa%C3%B1ol", "README.es.md")]) + "</p>\n\n")
    a(f'<img src="{U}hero-{k}.svg" alt="MyBrain" width="100%">\n\n')
    a(" ".join(f'<a href="#{an}"><img src="{U}nav-{k}-{n}.svg" alt="{lab}" height="44"></a>' for n, an, lab in zip(NAVK, ANCH, x["nav"])) + "\n\n")
    a(f"<h3>{x['tag']}</h3>\n\n")
    a(f'<img src="{K.badge("License", "MIT", "FFB52E")}" alt="MIT"> <img src="{K.badge("Cost", "€0", "2BFF88")}" alt="free"> <img src="{K.badge("Tests", "node:test", "00D9FF")}" alt="tests">\n\n')
    a(f'<img src="{U}ticker-{k}.svg" alt="status" width="100%">\n<img src="{U}pulse.svg" alt="" width="100%">\n\n</div>\n')
    H(1, "a-what"); a(x["what"] + f'\n\n<img src="{U}stats-{k}.svg" alt="stats" width="100%">\n\n<table>\n' + "".join(f'<tr><td width="50%"><img src="{U}feature-{k}-{r+1}.svg" width="100%"></td><td width="50%"><img src="{U}feature-{k}-{r+2}.svg" width="100%"></td></tr>\n' for r in (0, 2, 4)) + "</table>\n")
    H(2, "a-loop"); a(f'<img src="{U}pipeline-{k}.svg" alt="loop" width="100%">\n')
    H(3, "a-safety"); a("\n".join(f"- {s}" for s in x["safety"]) + "\n")
    H(4, "a-start"); a("\n".join(f"{i+1}. {s}" for i, s in enumerate(x["steps"])) + f"\n\n{x['tests']}\n")
    m = x["mer"]
    H(5, "a-arch"); a(f'```mermaid\nflowchart LR\n  D[("📊 {m[0]}")] --> C["🔁 {m[1]}"]\n  C --> AI["🤖 {m[2]}"]\n  AI --> N["🔐 {m[3]}"]\n  N --> P["💡 {m[4]}"]\n  P --> Y{{"👤 {m[5]}"}}\n  Y --> PO["⚖️ {m[6]}"]\n  PO --> E["⚙️ {m[7]}"]\n  E --> ME[("🧠 {m[8]}")]\n  ME --> C\n  CR["⏰ {m[9]}"] --> C\n```\n')
    H(6); a('<p align="center">\n' + "\n".join(f'<img src="{K.badge(n, mm, c, l)}" alt="{n}">' for n, mm, c, l in STACK) + "\n</p>\n")
    H(7); a(x["caps"] + "\n")
    H(8, "a-license"); a(x["lic"] + "\n")
    a(f'\n<img src="{U}pulse.svg" alt="" width="100%">\n\n<div align="center">\n\n{x["credit"]}<br>\n**hola@islandcrew.es** · <b>{x["made"]}</b>\n\n</div>\n')
    return "".join(o)


if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    svgs()
    for k, x in L.items():
        open(x["file"], "w", encoding="utf-8").write(build(k)); print("written", x["file"])
