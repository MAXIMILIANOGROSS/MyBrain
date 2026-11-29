<div align="center">

<p><a href="README.md"><img src="https://img.shields.io/badge/%F0%9F%87%AC%F0%9F%87%A7%20English-00D9FF?style=for-the-badge&labelColor=07132D" alt="English"></a> <a href="README.es.md"><img src="https://img.shields.io/badge/%F0%9F%87%AA%F0%9F%87%B8%20Espa%C3%B1ol-161B22?style=for-the-badge&labelColor=07132D" alt="Español"></a> <a href="README.de.md"><img src="https://img.shields.io/badge/%F0%9F%87%A9%F0%9F%87%AA%20Deutsch-161B22?style=for-the-badge&labelColor=07132D" alt="Deutsch"></a> <a href="README.pt.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B9%20Portugu%C3%AAs-161B22?style=for-the-badge&labelColor=07132D" alt="Português"></a> <a href="README.zh.md"><img src="https://img.shields.io/badge/%F0%9F%87%A8%F0%9F%87%B3%20%E4%B8%AD%E6%96%87-161B22?style=for-the-badge&labelColor=07132D" alt="中文"></a> <a href="README.pl.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B1%20Polski-161B22?style=for-the-badge&labelColor=07132D" alt="Polski"></a> <a href="README.ru.md"><img src="https://img.shields.io/badge/%F0%9F%87%B7%F0%9F%87%BA%20%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-161B22?style=for-the-badge&labelColor=07132D" alt="Русский"></a></p>

<img src="docs/assets/ui/hero-en.svg" alt="MyBrain" width="100%">
<!-- contador:inicio -->
<p align="center"><img src="https://komarev.com/ghpvc/?username=MAXIMILIANOGROSS-mybrain&label=%F0%9F%91%81%20VIEWS&color=00d4ff&style=for-the-badge" alt="VIEWS"></p>
<!-- contador:fin -->

<a href="#a-what"><img src="docs/assets/ui/nav-en-what.svg" alt="WHAT IT IS" height="44"></a> <a href="#a-loop"><img src="docs/assets/ui/nav-en-loop.svg" alt="THE LOOP" height="44"></a> <a href="#a-safety"><img src="docs/assets/ui/nav-en-safety.svg" alt="SAFETY" height="44"></a> <a href="#a-start"><img src="docs/assets/ui/nav-en-start.svg" alt="QUICK START" height="44"></a> <a href="#a-arch"><img src="docs/assets/ui/nav-en-arch.svg" alt="ARCHITECTURE" height="44"></a> <a href="#a-license"><img src="docs/assets/ui/nav-en-license.svg" alt="LICENSE" height="44"></a>

<h3>A “second self” for your business: one measurable action a day, approved by you, measured with real data.</h3>

<img src="https://img.shields.io/badge/License-MIT-FFB52E?style=for-the-badge&labelColor=07132D" alt="MIT"> <img src="https://img.shields.io/badge/Cost-%E2%82%AC0-2BFF88?style=for-the-badge&labelColor=07132D" alt="free"> <img src="https://img.shields.io/badge/Tests-node%3Atest-00D9FF?style=for-the-badge&labelColor=07132D" alt="tests">

<img src="docs/assets/ui/ticker-en.svg" alt="status" width="100%">
<img src="docs/assets/ui/pulse.svg" alt="" width="100%">

</div>

<a id="a-what"></a>

<img src="docs/assets/ui/section-en-1.svg" alt="WHAT IT IS" width="100%">

## 🧠 What it is

MyBrain is a **second self** for your business. Every day it **observes real data**, **proposes one single measurable action**, **waits for your approval**, **measures the result** and **learns** from what you approve or reject.

<img src="docs/assets/ui/stats-en.svg" alt="stats" width="100%">

<table>
<tr><td width="50%"><img src="docs/assets/ui/feature-en-1.svg" width="100%"></td><td width="50%"><img src="docs/assets/ui/feature-en-2.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="docs/assets/ui/feature-en-3.svg" width="100%"></td><td width="50%"><img src="docs/assets/ui/feature-en-4.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="docs/assets/ui/feature-en-5.svg" width="100%"></td><td width="50%"><img src="docs/assets/ui/feature-en-6.svg" width="100%"></td></tr>
</table>

<a id="a-loop"></a>

<img src="docs/assets/ui/section-en-2.svg" alt="THE LOOP" width="100%">

## 🔁 The loop

<img src="docs/assets/ui/pipeline-en.svg" alt="loop" width="100%">

<a id="a-safety"></a>

<img src="docs/assets/ui/section-en-3.svg" alt="SAFETY BY DESIGN" width="100%">

## 🛡️ Safety by design

- Your approval is tied to the **exact version** (SHA-256 hash) of the action you saw. If it changes, it cannot run.
- It **never** sends messages or spends money on its own. You decide what happens on approval (the `ejecutar` hook).
- **No data, no conclusions**: a metric without data is “no data”, never a success.
- Code, prices, spending and legal changes **always** need a person; auto-mode switches itself off after repeated reversals.

<a id="a-start"></a>

<img src="docs/assets/ui/section-en-4.svg" alt="QUICK START" width="100%">

## 🚀 Quick start

1. Create a Supabase project and run `supabase/maxi.sql` in the SQL editor.
2. Edit `src/maxi.config.ts` (your business and the tables you want to measure).
3. Copy `.env.example` to `.env` and fill it in. Then `npm install`.
4. Try it: `node --env-file=.env --experimental-strip-types src/cli.ts ciclo`, then `pendientes`, then `aprobar <id>`.
5. Automatic: in GitHub add the secrets (`SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY`, `LLM_*`) and set the variable `MAXI_ACTIVO=true`.

`npm test` runs the pure-logic suite (no network), also in CI on every push.

<div align="center"><img src="docs/assets/video.webp" alt="MYBRAIN" width="100%"></div>

<a id="a-arch"></a>

<img src="docs/assets/ui/section-en-5.svg" alt="ARCHITECTURE" width="100%">

## 🏗️ Architecture

```mermaid
flowchart LR
  D[("📊 Your data<br>Supabase tables")] --> C["🔁 ciclo.ts<br>observe · measure · learn"]
  C --> AI["🤖 LLM<br>any OpenAI-compatible"]
  AI --> N["🔐 nucleo.ts<br>parse · SHA-256"]
  N --> P["💡 Proposal<br>1 per day"]
  P --> Y{"👤 You<br>approve / reject"}
  Y --> PO["⚖️ politica.ts<br>auto or person"]
  PO --> E["⚙️ ejecutar<br>your hook"]
  E --> ME[("🧠 Memory<br>maxi.sql")]
  ME --> C
  CR["⏰ Daily cron<br>GitHub Actions"] --> C
```

<img src="docs/assets/ui/section-en-6.svg" alt="TECH STACK" width="100%">

## 🛠️ Tech stack

<p align="center">
<img src="https://img.shields.io/badge/TypeScript-strip-types-3178C6?style=for-the-badge&labelColor=07132D&logo=typescript&logoColor=white" alt="TypeScript">
<img src="https://img.shields.io/badge/Node.js-22-339933?style=for-the-badge&labelColor=07132D&logo=nodedotjs&logoColor=white" alt="Node.js">
<img src="https://img.shields.io/badge/Supabase-free%20tier-3ECF8E?style=for-the-badge&labelColor=07132D&logo=supabase&logoColor=white" alt="Supabase">
<img src="https://img.shields.io/badge/GitHub%20Actions-daily%20cycle-2088FF?style=for-the-badge&labelColor=07132D&logo=githubactions&logoColor=white" alt="GitHub Actions">
<img src="https://img.shields.io/badge/OpenAI-compatible-Groq%20%C2%B7%20OpenRouter%20%C2%B7%20Ollama-873DFF?style=for-the-badge&labelColor=07132D" alt="OpenAI-compatible">
<img src="https://img.shields.io/badge/SHA-256-exact%20approval-FFB52E?style=for-the-badge&labelColor=07132D" alt="SHA-256">
<img src="https://img.shields.io/badge/node%3Atest-CI-FF6B47?style=for-the-badge&labelColor=07132D" alt="node:test">
</p>

<img src="docs/assets/ui/section-en-7.svg" alt="CAPABILITIES" width="100%">

## 📋 Capabilities

See [docs/CAPABILITIES.md](docs/CAPABILITIES.md) for what is implemented, what is tested and what still lives elsewhere.

<a id="a-license"></a>

<img src="docs/assets/ui/section-en-8.svg" alt="LICENSE & CREDITS" width="100%">

## 📜 License & credits

MIT License. Created by [Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/) (Island Crew). If you use or adapt this project, please keep this credit and the LICENSE notice.

<img src="docs/assets/ui/pulse.svg" alt="" width="100%">

<div align="center">

Created by **[Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/)** for Island Crew<br>
**hola@islandcrew.es** · <b>Made in the Canary Islands 🌴</b>

</div>
