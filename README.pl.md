<div align="center">

<p><a href="README.md"><img src="https://img.shields.io/badge/%F0%9F%87%AC%F0%9F%87%A7%20English-161B22?style=for-the-badge&labelColor=07132D" alt="English"></a> <a href="README.es.md"><img src="https://img.shields.io/badge/%F0%9F%87%AA%F0%9F%87%B8%20Espa%C3%B1ol-161B22?style=for-the-badge&labelColor=07132D" alt="Español"></a> <a href="README.de.md"><img src="https://img.shields.io/badge/%F0%9F%87%A9%F0%9F%87%AA%20Deutsch-161B22?style=for-the-badge&labelColor=07132D" alt="Deutsch"></a> <a href="README.pt.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B9%20Portugu%C3%AAs-161B22?style=for-the-badge&labelColor=07132D" alt="Português"></a> <a href="README.zh.md"><img src="https://img.shields.io/badge/%F0%9F%87%A8%F0%9F%87%B3%20%E4%B8%AD%E6%96%87-161B22?style=for-the-badge&labelColor=07132D" alt="中文"></a> <a href="README.pl.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B1%20Polski-00D9FF?style=for-the-badge&labelColor=07132D" alt="Polski"></a> <a href="README.ru.md"><img src="https://img.shields.io/badge/%F0%9F%87%B7%F0%9F%87%BA%20%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-161B22?style=for-the-badge&labelColor=07132D" alt="Русский"></a></p>

<img src="docs/assets/ui/hero-pl.svg" alt="MyBrain" width="100%">
<!-- contador:inicio -->
<p align="center"><img src="https://komarev.com/ghpvc/?username=MAXIMILIANOGROSS-mybrain&label=%F0%9F%91%81%20WY%C5%9AWIETLENIA&color=00d4ff&style=for-the-badge" alt="WYŚWIETLENIA"></p>
<!-- contador:fin -->

<a href="#a-what"><img src="docs/assets/ui/nav-pl-what.svg" alt="CO TO JEST" height="44"></a> <a href="#a-loop"><img src="docs/assets/ui/nav-pl-loop.svg" alt="PĘTLA" height="44"></a> <a href="#a-safety"><img src="docs/assets/ui/nav-pl-safety.svg" alt="BEZPIECZEŃSTWO" height="44"></a> <a href="#a-start"><img src="docs/assets/ui/nav-pl-start.svg" alt="SZYBKI START" height="44"></a> <a href="#a-arch"><img src="docs/assets/ui/nav-pl-arch.svg" alt="ARCHITEKTURA" height="44"></a> <a href="#a-license"><img src="docs/assets/ui/nav-pl-license.svg" alt="LICENCJA" height="44"></a>

<h3>„Drugie ja” dla twojej firmy: jedno mierzalne działanie dziennie, zatwierdzone przez ciebie i zmierzone na prawdziwych danych.</h3>

<img src="https://img.shields.io/badge/License-MIT-FFB52E?style=for-the-badge&labelColor=07132D" alt="MIT"> <img src="https://img.shields.io/badge/Cost-%E2%82%AC0-2BFF88?style=for-the-badge&labelColor=07132D" alt="free"> <img src="https://img.shields.io/badge/Tests-node%3Atest-00D9FF?style=for-the-badge&labelColor=07132D" alt="tests">

<img src="docs/assets/ui/ticker-pl.svg" alt="status" width="100%">
<img src="docs/assets/ui/pulse.svg" alt="" width="100%">

</div>

<a id="a-what"></a>

<img src="docs/assets/ui/section-pl-1.svg" alt="CO TO JEST" width="100%">

## 🧠 Co to jest

MyBrain to **drugie ja** twojej firmy. Każdego dnia **obserwuje prawdziwe dane**, **proponuje jedno mierzalne działanie**, **czeka na twoje zatwierdzenie**, **mierzy wynik** i **uczy się** z tego, co zatwierdzasz lub odrzucasz.

<img src="docs/assets/ui/stats-pl.svg" alt="stats" width="100%">

<table>
<tr><td width="50%"><img src="docs/assets/ui/feature-pl-1.svg" width="100%"></td><td width="50%"><img src="docs/assets/ui/feature-pl-2.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="docs/assets/ui/feature-pl-3.svg" width="100%"></td><td width="50%"><img src="docs/assets/ui/feature-pl-4.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="docs/assets/ui/feature-pl-5.svg" width="100%"></td><td width="50%"><img src="docs/assets/ui/feature-pl-6.svg" width="100%"></td></tr>
</table>

<a id="a-loop"></a>

<img src="docs/assets/ui/section-pl-2.svg" alt="PĘTLA" width="100%">

## 🔁 Pętla

<img src="docs/assets/ui/pipeline-pl.svg" alt="loop" width="100%">

<a id="a-safety"></a>

<img src="docs/assets/ui/section-pl-3.svg" alt="BEZPIECZNE Z ZAŁOŻENIA" width="100%">

## 🛡️ Bezpieczne z założenia

- Twoje zatwierdzenie jest powiązane z **dokładną wersją** (hash SHA-256) działania, które widziałeś. Jeśli się zmieni, nie może zostać wykonane.
- **Nigdy** sam nie wysyła wiadomości ani nie wydaje pieniędzy. To ty decydujesz, co dzieje się po zatwierdzeniu (hook `ejecutar`).
- **Brak danych, brak wniosków**: wskaźnik bez danych to „brak danych”, nigdy sukces.
- Kod, ceny, wydatki i sprawy prawne **zawsze** wymagają człowieka; tryb automatyczny wyłącza się sam po powtarzających się cofnięciach.

<a id="a-start"></a>

<img src="docs/assets/ui/section-pl-4.svg" alt="SZYBKI START" width="100%">

## 🚀 Szybki start

1. Utwórz projekt w Supabase i uruchom `supabase/maxi.sql` w SQL Editor.
2. Edytuj `src/maxi.config.ts` (twoja firma i tabele, które chcesz mierzyć).
3. Skopiuj `.env.example` do `.env` i uzupełnij. Następnie `npm install`.
4. Wypróbuj: `node --env-file=.env --experimental-strip-types src/cli.ts ciclo`, potem `pendientes`, a potem `aprobar <id>`.
5. Automatycznie: w GitHubie dodaj sekrety (`SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY`, `LLM_*`) i zmienną `MAXI_ACTIVO=true`.

`npm test` uruchamia testy czystej logiki (bez sieci), także w CI przy każdym pushu.

<div align="center"><img src="docs/assets/video.webp" alt="MYBRAIN" width="100%"></div>

<a id="a-arch"></a>

<img src="docs/assets/ui/section-pl-5.svg" alt="ARCHITEKTURA" width="100%">

## 🏗️ Architektura

```mermaid
flowchart LR
  D[("📊 Twoje dane<br>tabele Supabase")] --> C["🔁 ciclo.ts<br>obserwuje · mierzy · uczy się"]
  C --> AI["🤖 AI<br>dowolne kompatybilne API"]
  AI --> N["🔐 nucleo.ts<br>parsowanie · SHA-256"]
  N --> P["💡 Propozycja<br>1 dziennie"]
  P --> Y{"👤 Ty<br>zatwierdzasz / odrzucasz"}
  Y --> PO["⚖️ politica.ts<br>samo lub z człowiekiem"]
  PO --> E["⚙️ ejecutar<br>twój hook"]
  E --> ME[("🧠 Pamięć<br>maxi.sql")]
  ME --> C
  CR["⏰ Codzienny cron<br>GitHub Actions"] --> C
```

<img src="docs/assets/ui/section-pl-6.svg" alt="TECHNOLOGIA" width="100%">

## 🛠️ Technologia

<p align="center">
<img src="https://img.shields.io/badge/TypeScript-strip-types-3178C6?style=for-the-badge&labelColor=07132D&logo=typescript&logoColor=white" alt="TypeScript">
<img src="https://img.shields.io/badge/Node.js-22-339933?style=for-the-badge&labelColor=07132D&logo=nodedotjs&logoColor=white" alt="Node.js">
<img src="https://img.shields.io/badge/Supabase-free%20tier-3ECF8E?style=for-the-badge&labelColor=07132D&logo=supabase&logoColor=white" alt="Supabase">
<img src="https://img.shields.io/badge/GitHub%20Actions-daily%20cycle-2088FF?style=for-the-badge&labelColor=07132D&logo=githubactions&logoColor=white" alt="GitHub Actions">
<img src="https://img.shields.io/badge/OpenAI-compatible-Groq%20%C2%B7%20OpenRouter%20%C2%B7%20Ollama-873DFF?style=for-the-badge&labelColor=07132D" alt="OpenAI-compatible">
<img src="https://img.shields.io/badge/SHA-256-exact%20approval-FFB52E?style=for-the-badge&labelColor=07132D" alt="SHA-256">
<img src="https://img.shields.io/badge/node%3Atest-CI-FF6B47?style=for-the-badge&labelColor=07132D" alt="node:test">
</p>

<img src="docs/assets/ui/section-pl-7.svg" alt="MOŻLIWOŚCI" width="100%">

## 📋 Możliwości

Zobacz [docs/CAPABILITIES.md](docs/CAPABILITIES.md): co jest gotowe, co ma testy i co wciąż żyje w innym projekcie.

<a id="a-license"></a>

<img src="docs/assets/ui/section-pl-8.svg" alt="LICENCJA I AUTORSTWO" width="100%">

## 📜 Licencja i autorstwo

Licencja MIT. Stworzone przez [Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/) (Island Crew). Jeśli używasz lub adaptujesz ten projekt, zachowaj to autorstwo i informację o licencji.

<img src="docs/assets/ui/pulse.svg" alt="" width="100%">

<div align="center">

Stworzone przez **[Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/)** dla Island Crew<br>
**hola@islandcrew.es** · <b>Zrobione na Wyspach Kanaryjskich 🌴</b>

</div>
