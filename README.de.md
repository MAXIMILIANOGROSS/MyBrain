<div align="center">

<p><a href="README.md"><img src="https://img.shields.io/badge/%F0%9F%87%AC%F0%9F%87%A7%20English-161B22?style=for-the-badge&labelColor=07132D" alt="English"></a> <a href="README.es.md"><img src="https://img.shields.io/badge/%F0%9F%87%AA%F0%9F%87%B8%20Espa%C3%B1ol-161B22?style=for-the-badge&labelColor=07132D" alt="Español"></a> <a href="README.de.md"><img src="https://img.shields.io/badge/%F0%9F%87%A9%F0%9F%87%AA%20Deutsch-00D9FF?style=for-the-badge&labelColor=07132D" alt="Deutsch"></a> <a href="README.pt.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B9%20Portugu%C3%AAs-161B22?style=for-the-badge&labelColor=07132D" alt="Português"></a> <a href="README.zh.md"><img src="https://img.shields.io/badge/%F0%9F%87%A8%F0%9F%87%B3%20%E4%B8%AD%E6%96%87-161B22?style=for-the-badge&labelColor=07132D" alt="中文"></a> <a href="README.pl.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B1%20Polski-161B22?style=for-the-badge&labelColor=07132D" alt="Polski"></a> <a href="README.ru.md"><img src="https://img.shields.io/badge/%F0%9F%87%B7%F0%9F%87%BA%20%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-161B22?style=for-the-badge&labelColor=07132D" alt="Русский"></a></p>

<img src="docs/assets/ui/hero-de.svg" alt="MyBrain" width="100%">
<!-- contador:inicio -->
<p align="center"><img src="https://komarev.com/ghpvc/?username=MAXIMILIANOGROSS-mybrain&label=%F0%9F%91%81%20AUFRUFE&color=00d4ff&style=for-the-badge" alt="AUFRUFE"></p>
<!-- contador:fin -->

<a href="#a-what"><img src="docs/assets/ui/nav-de-what.svg" alt="WAS ES IST" height="44"></a> <a href="#a-loop"><img src="docs/assets/ui/nav-de-loop.svg" alt="DIE SCHLEIFE" height="44"></a> <a href="#a-safety"><img src="docs/assets/ui/nav-de-safety.svg" alt="SICHERHEIT" height="44"></a> <a href="#a-start"><img src="docs/assets/ui/nav-de-start.svg" alt="SCHNELLSTART" height="44"></a> <a href="#a-arch"><img src="docs/assets/ui/nav-de-arch.svg" alt="ARCHITEKTUR" height="44"></a> <a href="#a-license"><img src="docs/assets/ui/nav-de-license.svg" alt="LIZENZ" height="44"></a>

<h3>Ein „zweites Ich“ für dein Geschäft: eine messbare Aktion pro Tag, von dir freigegeben und mit echten Daten gemessen.</h3>

<img src="https://img.shields.io/badge/License-MIT-FFB52E?style=for-the-badge&labelColor=07132D" alt="MIT"> <img src="https://img.shields.io/badge/Cost-%E2%82%AC0-2BFF88?style=for-the-badge&labelColor=07132D" alt="free"> <img src="https://img.shields.io/badge/Tests-node%3Atest-00D9FF?style=for-the-badge&labelColor=07132D" alt="tests">

<img src="docs/assets/ui/ticker-de.svg" alt="status" width="100%">
<img src="docs/assets/ui/pulse.svg" alt="" width="100%">

</div>

<a id="a-what"></a>

<img src="docs/assets/ui/section-de-1.svg" alt="WAS ES IST" width="100%">

## 🧠 Was es ist

MyBrain ist ein **zweites Ich** für dein Geschäft. Jeden Tag **beobachtet es echte Daten**, **schlägt eine einzige messbare Aktion vor**, **wartet auf deine Freigabe**, **misst das Ergebnis** und **lernt** aus dem, was du freigibst oder ablehnst.

<img src="docs/assets/ui/stats-de.svg" alt="stats" width="100%">

<table>
<tr><td width="50%"><img src="docs/assets/ui/feature-de-1.svg" width="100%"></td><td width="50%"><img src="docs/assets/ui/feature-de-2.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="docs/assets/ui/feature-de-3.svg" width="100%"></td><td width="50%"><img src="docs/assets/ui/feature-de-4.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="docs/assets/ui/feature-de-5.svg" width="100%"></td><td width="50%"><img src="docs/assets/ui/feature-de-6.svg" width="100%"></td></tr>
</table>

<a id="a-loop"></a>

<img src="docs/assets/ui/section-de-2.svg" alt="DIE SCHLEIFE" width="100%">

## 🔁 Die Schleife

<img src="docs/assets/ui/pipeline-de.svg" alt="loop" width="100%">

<a id="a-safety"></a>

<img src="docs/assets/ui/section-de-3.svg" alt="SICHER DURCH DESIGN" width="100%">

## 🛡️ Sicher durch Design

- Deine Freigabe ist an die **exakte Version** (SHA-256-Hash) der gesehenen Aktion gebunden. Ändert sie sich, kann sie nicht laufen.
- Es sendet **nie** selbst Nachrichten und gibt kein Geld aus. Du entscheidest, was bei der Freigabe passiert (der Hook `ejecutar`).
- **Keine Daten, keine Schlüsse**: Eine Kennzahl ohne Daten ist „keine Daten“, nie ein Erfolg.
- Code, Preise, Ausgaben und Rechtliches brauchen **immer** einen Menschen; der Automodus schaltet sich nach wiederholten Rücknahmen selbst ab.

<a id="a-start"></a>

<img src="docs/assets/ui/section-de-4.svg" alt="SCHNELLSTART" width="100%">

## 🚀 Schnellstart

1. Ein Supabase-Projekt anlegen und `supabase/maxi.sql` im SQL Editor ausführen.
2. `src/maxi.config.ts` anpassen (dein Geschäft und die Tabellen, die du messen willst).
3. `.env.example` nach `.env` kopieren und ausfüllen. Danach `npm install`.
4. Ausprobieren: `node --env-file=.env --experimental-strip-types src/cli.ts ciclo`, dann `pendientes`, dann `aprobar <id>`.
5. Automatisch: in GitHub die Secrets (`SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY`, `LLM_*`) und die Variable `MAXI_ACTIVO=true` setzen.

`npm test` führt die Tests der reinen Logik aus (ohne Netz), auch in der CI bei jedem Push.

<div align="center"><img src="docs/assets/video.webp" alt="MYBRAIN" width="100%"></div>

<a id="a-arch"></a>

<img src="docs/assets/ui/section-de-5.svg" alt="ARCHITEKTUR" width="100%">

## 🏗️ Architektur

```mermaid
flowchart LR
  D[("📊 Deine Daten<br>Supabase-Tabellen")] --> C["🔁 ciclo.ts<br>beobachten · messen · lernen"]
  C --> AI["🤖 KI<br>jede kompatible API"]
  AI --> N["🔐 nucleo.ts<br>parsen · SHA-256"]
  N --> P["💡 Vorschlag<br>1 pro Tag"]
  P --> Y{"👤 Du<br>freigeben / ablehnen"}
  Y --> PO["⚖️ politica.ts<br>allein oder mit Mensch"]
  PO --> E["⚙️ ejecutar<br>dein Hook"]
  E --> ME[("🧠 Gedächtnis<br>maxi.sql")]
  ME --> C
  CR["⏰ Täglicher Cron<br>GitHub Actions"] --> C
```

<img src="docs/assets/ui/section-de-6.svg" alt="TECHNIK" width="100%">

## 🛠️ Technik

<p align="center">
<img src="https://img.shields.io/badge/TypeScript-strip-types-3178C6?style=for-the-badge&labelColor=07132D&logo=typescript&logoColor=white" alt="TypeScript">
<img src="https://img.shields.io/badge/Node.js-22-339933?style=for-the-badge&labelColor=07132D&logo=nodedotjs&logoColor=white" alt="Node.js">
<img src="https://img.shields.io/badge/Supabase-free%20tier-3ECF8E?style=for-the-badge&labelColor=07132D&logo=supabase&logoColor=white" alt="Supabase">
<img src="https://img.shields.io/badge/GitHub%20Actions-daily%20cycle-2088FF?style=for-the-badge&labelColor=07132D&logo=githubactions&logoColor=white" alt="GitHub Actions">
<img src="https://img.shields.io/badge/OpenAI-compatible-Groq%20%C2%B7%20OpenRouter%20%C2%B7%20Ollama-873DFF?style=for-the-badge&labelColor=07132D" alt="OpenAI-compatible">
<img src="https://img.shields.io/badge/SHA-256-exact%20approval-FFB52E?style=for-the-badge&labelColor=07132D" alt="SHA-256">
<img src="https://img.shields.io/badge/node%3Atest-CI-FF6B47?style=for-the-badge&labelColor=07132D" alt="node:test">
</p>

<img src="docs/assets/ui/section-de-7.svg" alt="FÄHIGKEITEN" width="100%">

## 📋 Fähigkeiten

Siehe [docs/CAPABILITIES.md](docs/CAPABILITIES.md): was umgesetzt ist, was getestet ist und was noch anderswo lebt.

<a id="a-license"></a>

<img src="docs/assets/ui/section-de-8.svg" alt="LIZENZ & CREDITS" width="100%">

## 📜 Lizenz & Credits

MIT-Lizenz. Erstellt von [Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/) (Island Crew). Wenn du dieses Projekt nutzt oder anpasst, behalte bitte diesen Credit und den Lizenzhinweis.

<img src="docs/assets/ui/pulse.svg" alt="" width="100%">

<div align="center">

Erstellt von **[Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/)** für Island Crew<br>
**hola@islandcrew.es** · <b>Gemacht auf den Kanaren 🌴</b>

</div>
