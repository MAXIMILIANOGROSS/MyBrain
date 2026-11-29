<div align="center">

<p><a href="README.md"><img src="https://img.shields.io/badge/%F0%9F%87%AC%F0%9F%87%A7%20English-161B22?style=for-the-badge&labelColor=07132D" alt="English"></a> <a href="README.es.md"><img src="https://img.shields.io/badge/%F0%9F%87%AA%F0%9F%87%B8%20Espa%C3%B1ol-00D9FF?style=for-the-badge&labelColor=07132D" alt="Español"></a> <a href="README.de.md"><img src="https://img.shields.io/badge/%F0%9F%87%A9%F0%9F%87%AA%20Deutsch-161B22?style=for-the-badge&labelColor=07132D" alt="Deutsch"></a> <a href="README.pt.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B9%20Portugu%C3%AAs-161B22?style=for-the-badge&labelColor=07132D" alt="Português"></a> <a href="README.zh.md"><img src="https://img.shields.io/badge/%F0%9F%87%A8%F0%9F%87%B3%20%E4%B8%AD%E6%96%87-161B22?style=for-the-badge&labelColor=07132D" alt="中文"></a> <a href="README.pl.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B1%20Polski-161B22?style=for-the-badge&labelColor=07132D" alt="Polski"></a> <a href="README.ru.md"><img src="https://img.shields.io/badge/%F0%9F%87%B7%F0%9F%87%BA%20%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-161B22?style=for-the-badge&labelColor=07132D" alt="Русский"></a></p>

<img src="docs/assets/ui/hero-es.svg" alt="MyBrain" width="100%">
<!-- contador:inicio -->
<p align="center"><img src="https://komarev.com/ghpvc/?username=MAXIMILIANOGROSS-mybrain&label=%F0%9F%91%81%20VISITAS&color=00d4ff&style=for-the-badge" alt="VISITAS"></p>
<!-- contador:fin -->

<a href="#a-what"><img src="docs/assets/ui/nav-es-what.svg" alt="QUÉ ES" height="44"></a> <a href="#a-loop"><img src="docs/assets/ui/nav-es-loop.svg" alt="EL CICLO" height="44"></a> <a href="#a-safety"><img src="docs/assets/ui/nav-es-safety.svg" alt="SEGURIDAD" height="44"></a> <a href="#a-start"><img src="docs/assets/ui/nav-es-start.svg" alt="EMPEZAR" height="44"></a> <a href="#a-arch"><img src="docs/assets/ui/nav-es-arch.svg" alt="ARQUITECTURA" height="44"></a> <a href="#a-license"><img src="docs/assets/ui/nav-es-license.svg" alt="LICENCIA" height="44"></a>

<h3>Un «segundo yo» para tu negocio: una acción medible al día, aprobada por ti y medida con datos reales.</h3>

<img src="https://img.shields.io/badge/License-MIT-FFB52E?style=for-the-badge&labelColor=07132D" alt="MIT"> <img src="https://img.shields.io/badge/Cost-%E2%82%AC0-2BFF88?style=for-the-badge&labelColor=07132D" alt="free"> <img src="https://img.shields.io/badge/Tests-node%3Atest-00D9FF?style=for-the-badge&labelColor=07132D" alt="tests">

<img src="docs/assets/ui/ticker-es.svg" alt="status" width="100%">
<img src="docs/assets/ui/pulse.svg" alt="" width="100%">

</div>

<a id="a-what"></a>

<img src="docs/assets/ui/section-es-1.svg" alt="QUÉ ES" width="100%">

## 🧠 Qué es

MyBrain es un **segundo yo** para tu negocio. Cada día **observa datos reales**, **propone una sola acción medible**, **espera tu aprobación**, **mide el resultado** y **aprende** de lo que apruebas o rechazas.

<img src="docs/assets/ui/stats-es.svg" alt="stats" width="100%">

<table>
<tr><td width="50%"><img src="docs/assets/ui/feature-es-1.svg" width="100%"></td><td width="50%"><img src="docs/assets/ui/feature-es-2.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="docs/assets/ui/feature-es-3.svg" width="100%"></td><td width="50%"><img src="docs/assets/ui/feature-es-4.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="docs/assets/ui/feature-es-5.svg" width="100%"></td><td width="50%"><img src="docs/assets/ui/feature-es-6.svg" width="100%"></td></tr>
</table>

<a id="a-loop"></a>

<img src="docs/assets/ui/section-es-2.svg" alt="EL CICLO" width="100%">

## 🔁 El ciclo

<img src="docs/assets/ui/pipeline-es.svg" alt="loop" width="100%">

<a id="a-safety"></a>

<img src="docs/assets/ui/section-es-3.svg" alt="SEGURO POR DISEÑO" width="100%">

## 🛡️ Seguro por diseño

- Tu aprobación va ligada a la **versión exacta** (hash SHA-256) de la acción que viste. Si cambia, no se puede ejecutar.
- **Nunca** envía mensajes ni gasta dinero por su cuenta. Tú decides qué pasa al aprobar (el gancho `ejecutar`).
- **Sin datos no hay conclusiones**: una métrica sin datos es «sin datos», nunca un éxito.
- Código, precios, gastos y temas legales **siempre** necesitan una persona; el modo automático se apaga solo tras varias marchas atrás.

<a id="a-start"></a>

<img src="docs/assets/ui/section-es-4.svg" alt="EMPEZAR" width="100%">

## 🚀 Empezar

1. Crea un proyecto en Supabase y ejecuta `supabase/maxi.sql` en el SQL Editor.
2. Edita `src/maxi.config.ts` (tu negocio y las tablas que quieres medir).
3. Copia `.env.example` a `.env` y rellénalo. Después `npm install`.
4. Pruébalo: `node --env-file=.env --experimental-strip-types src/cli.ts ciclo`, luego `pendientes` y luego `aprobar <id>`.
5. Automático: en GitHub añade los secretos (`SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY`, `LLM_*`) y la variable `MAXI_ACTIVO=true`.

`npm test` ejecuta las pruebas de la lógica pura (sin red), también en CI en cada subida.

<div align="center"><img src="docs/assets/video.webp" alt="MYBRAIN" width="100%"></div>

<a id="a-arch"></a>

<img src="docs/assets/ui/section-es-5.svg" alt="ARQUITECTURA" width="100%">

## 🏗️ Arquitectura

```mermaid
flowchart LR
  D[("📊 Tus datos<br>tablas de Supabase")] --> C["🔁 ciclo.ts<br>observa · mide · aprende"]
  C --> AI["🤖 IA<br>cualquier API compatible"]
  AI --> N["🔐 nucleo.ts<br>analiza · SHA-256"]
  N --> P["💡 Propuesta<br>1 al día"]
  P --> Y{"👤 Tú<br>apruebas / rechazas"}
  Y --> PO["⚖️ politica.ts<br>solo o con persona"]
  PO --> E["⚙️ ejecutar<br>tu gancho"]
  E --> ME[("🧠 Memoria<br>maxi.sql")]
  ME --> C
  CR["⏰ Cron diario<br>GitHub Actions"] --> C
```

<img src="docs/assets/ui/section-es-6.svg" alt="TECNOLOGÍA" width="100%">

## 🛠️ Tecnología

<p align="center">
<img src="https://img.shields.io/badge/TypeScript-strip-types-3178C6?style=for-the-badge&labelColor=07132D&logo=typescript&logoColor=white" alt="TypeScript">
<img src="https://img.shields.io/badge/Node.js-22-339933?style=for-the-badge&labelColor=07132D&logo=nodedotjs&logoColor=white" alt="Node.js">
<img src="https://img.shields.io/badge/Supabase-free%20tier-3ECF8E?style=for-the-badge&labelColor=07132D&logo=supabase&logoColor=white" alt="Supabase">
<img src="https://img.shields.io/badge/GitHub%20Actions-daily%20cycle-2088FF?style=for-the-badge&labelColor=07132D&logo=githubactions&logoColor=white" alt="GitHub Actions">
<img src="https://img.shields.io/badge/OpenAI-compatible-Groq%20%C2%B7%20OpenRouter%20%C2%B7%20Ollama-873DFF?style=for-the-badge&labelColor=07132D" alt="OpenAI-compatible">
<img src="https://img.shields.io/badge/SHA-256-exact%20approval-FFB52E?style=for-the-badge&labelColor=07132D" alt="SHA-256">
<img src="https://img.shields.io/badge/node%3Atest-CI-FF6B47?style=for-the-badge&labelColor=07132D" alt="node:test">
</p>

<img src="docs/assets/ui/section-es-7.svg" alt="CAPACIDADES" width="100%">

## 📋 Capacidades

Consulta [docs/CAPABILITIES.md](docs/CAPABILITIES.md): qué está hecho, qué tiene pruebas y qué vive en otro proyecto.

<a id="a-license"></a>

<img src="docs/assets/ui/section-es-8.svg" alt="LICENCIA Y CRÉDITOS" width="100%">

## 📜 Licencia y créditos

Licencia MIT. Creado por [Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/) (Island Crew). Si usas o adaptas este proyecto, mantén este crédito y el aviso de la licencia.

<img src="docs/assets/ui/pulse.svg" alt="" width="100%">

<div align="center">

Creado por **[Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/)** para Island Crew<br>
**hola@islandcrew.es** · <b>Hecho en Canarias 🌴</b>

</div>
