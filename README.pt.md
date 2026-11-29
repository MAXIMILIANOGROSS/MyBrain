<div align="center">

<p><a href="README.md"><img src="https://img.shields.io/badge/%F0%9F%87%AC%F0%9F%87%A7%20English-161B22?style=for-the-badge&labelColor=07132D" alt="English"></a> <a href="README.es.md"><img src="https://img.shields.io/badge/%F0%9F%87%AA%F0%9F%87%B8%20Espa%C3%B1ol-161B22?style=for-the-badge&labelColor=07132D" alt="Español"></a> <a href="README.de.md"><img src="https://img.shields.io/badge/%F0%9F%87%A9%F0%9F%87%AA%20Deutsch-161B22?style=for-the-badge&labelColor=07132D" alt="Deutsch"></a> <a href="README.pt.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B9%20Portugu%C3%AAs-00D9FF?style=for-the-badge&labelColor=07132D" alt="Português"></a> <a href="README.zh.md"><img src="https://img.shields.io/badge/%F0%9F%87%A8%F0%9F%87%B3%20%E4%B8%AD%E6%96%87-161B22?style=for-the-badge&labelColor=07132D" alt="中文"></a> <a href="README.pl.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B1%20Polski-161B22?style=for-the-badge&labelColor=07132D" alt="Polski"></a> <a href="README.ru.md"><img src="https://img.shields.io/badge/%F0%9F%87%B7%F0%9F%87%BA%20%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-161B22?style=for-the-badge&labelColor=07132D" alt="Русский"></a></p>

<img src="docs/assets/ui/hero-pt.svg" alt="MyBrain" width="100%">
<!-- contador:inicio -->
<p align="center"><img src="https://komarev.com/ghpvc/?username=MAXIMILIANOGROSS-mybrain&label=%F0%9F%91%81%20VISITAS&color=00d4ff&style=for-the-badge" alt="VISITAS"></p>
<!-- contador:fin -->

<a href="#a-what"><img src="docs/assets/ui/nav-pt-what.svg" alt="O QUE É" height="44"></a> <a href="#a-loop"><img src="docs/assets/ui/nav-pt-loop.svg" alt="O CICLO" height="44"></a> <a href="#a-safety"><img src="docs/assets/ui/nav-pt-safety.svg" alt="SEGURANÇA" height="44"></a> <a href="#a-start"><img src="docs/assets/ui/nav-pt-start.svg" alt="COMEÇAR" height="44"></a> <a href="#a-arch"><img src="docs/assets/ui/nav-pt-arch.svg" alt="ARQUITETURA" height="44"></a> <a href="#a-license"><img src="docs/assets/ui/nav-pt-license.svg" alt="LICENÇA" height="44"></a>

<h3>Um «segundo eu» para o teu negócio: uma ação mensurável por dia, aprovada por ti e medida com dados reais.</h3>

<img src="https://img.shields.io/badge/License-MIT-FFB52E?style=for-the-badge&labelColor=07132D" alt="MIT"> <img src="https://img.shields.io/badge/Cost-%E2%82%AC0-2BFF88?style=for-the-badge&labelColor=07132D" alt="free"> <img src="https://img.shields.io/badge/Tests-node%3Atest-00D9FF?style=for-the-badge&labelColor=07132D" alt="tests">

<img src="docs/assets/ui/ticker-pt.svg" alt="status" width="100%">
<img src="docs/assets/ui/pulse.svg" alt="" width="100%">

</div>

<a id="a-what"></a>

<img src="docs/assets/ui/section-pt-1.svg" alt="O QUE É" width="100%">

## 🧠 O que é

MyBrain é um **segundo eu** para o teu negócio. Todos os dias **observa dados reais**, **propõe uma única ação mensurável**, **espera pela tua aprovação**, **mede o resultado** e **aprende** com o que aprovas ou rejeitas.

<img src="docs/assets/ui/stats-pt.svg" alt="stats" width="100%">

<table>
<tr><td width="50%"><img src="docs/assets/ui/feature-pt-1.svg" width="100%"></td><td width="50%"><img src="docs/assets/ui/feature-pt-2.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="docs/assets/ui/feature-pt-3.svg" width="100%"></td><td width="50%"><img src="docs/assets/ui/feature-pt-4.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="docs/assets/ui/feature-pt-5.svg" width="100%"></td><td width="50%"><img src="docs/assets/ui/feature-pt-6.svg" width="100%"></td></tr>
</table>

<a id="a-loop"></a>

<img src="docs/assets/ui/section-pt-2.svg" alt="O CICLO" width="100%">

## 🔁 O ciclo

<img src="docs/assets/ui/pipeline-pt.svg" alt="loop" width="100%">

<a id="a-safety"></a>

<img src="docs/assets/ui/section-pt-3.svg" alt="SEGURO DE RAIZ" width="100%">

## 🛡️ Seguro de raiz

- A tua aprovação fica ligada à **versão exata** (hash SHA-256) da ação que viste. Se mudar, não pode ser executada.
- **Nunca** envia mensagens nem gasta dinheiro sozinho. Tu decides o que acontece ao aprovar (o hook `ejecutar`).
- **Sem dados não há conclusões**: uma métrica sem dados é «sem dados», nunca um sucesso.
- Código, preços, gastos e questões legais precisam **sempre** de uma pessoa; o modo automático desliga-se sozinho após várias reversões.

<a id="a-start"></a>

<img src="docs/assets/ui/section-pt-4.svg" alt="COMEÇAR" width="100%">

## 🚀 Começar

1. Cria um projeto no Supabase e executa `supabase/maxi.sql` no SQL Editor.
2. Edita `src/maxi.config.ts` (o teu negócio e as tabelas que queres medir).
3. Copia `.env.example` para `.env` e preenche-o. Depois `npm install`.
4. Experimenta: `node --env-file=.env --experimental-strip-types src/cli.ts ciclo`, depois `pendientes` e depois `aprobar <id>`.
5. Automático: no GitHub adiciona os segredos (`SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY`, `LLM_*`) e a variável `MAXI_ACTIVO=true`.

`npm test` corre os testes da lógica pura (sem rede), também em CI a cada envio.

<div align="center"><img src="docs/assets/video.webp" alt="MYBRAIN" width="100%"></div>

<a id="a-arch"></a>

<img src="docs/assets/ui/section-pt-5.svg" alt="ARQUITETURA" width="100%">

## 🏗️ Arquitetura

```mermaid
flowchart LR
  D[("📊 Os teus dados<br>tabelas do Supabase")] --> C["🔁 ciclo.ts<br>observa · mede · aprende"]
  C --> AI["🤖 IA<br>qualquer API compatível"]
  AI --> N["🔐 nucleo.ts<br>analisa · SHA-256"]
  N --> P["💡 Proposta<br>1 por dia"]
  P --> Y{"👤 Tu<br>aprovas / rejeitas"}
  Y --> PO["⚖️ politica.ts<br>sozinho ou com pessoa"]
  PO --> E["⚙️ ejecutar<br>o teu hook"]
  E --> ME[("🧠 Memória<br>maxi.sql")]
  ME --> C
  CR["⏰ Cron diário<br>GitHub Actions"] --> C
```

<img src="docs/assets/ui/section-pt-6.svg" alt="TECNOLOGIA" width="100%">

## 🛠️ Tecnologia

<p align="center">
<img src="https://img.shields.io/badge/TypeScript-strip-types-3178C6?style=for-the-badge&labelColor=07132D&logo=typescript&logoColor=white" alt="TypeScript">
<img src="https://img.shields.io/badge/Node.js-22-339933?style=for-the-badge&labelColor=07132D&logo=nodedotjs&logoColor=white" alt="Node.js">
<img src="https://img.shields.io/badge/Supabase-free%20tier-3ECF8E?style=for-the-badge&labelColor=07132D&logo=supabase&logoColor=white" alt="Supabase">
<img src="https://img.shields.io/badge/GitHub%20Actions-daily%20cycle-2088FF?style=for-the-badge&labelColor=07132D&logo=githubactions&logoColor=white" alt="GitHub Actions">
<img src="https://img.shields.io/badge/OpenAI-compatible-Groq%20%C2%B7%20OpenRouter%20%C2%B7%20Ollama-873DFF?style=for-the-badge&labelColor=07132D" alt="OpenAI-compatible">
<img src="https://img.shields.io/badge/SHA-256-exact%20approval-FFB52E?style=for-the-badge&labelColor=07132D" alt="SHA-256">
<img src="https://img.shields.io/badge/node%3Atest-CI-FF6B47?style=for-the-badge&labelColor=07132D" alt="node:test">
</p>

<img src="docs/assets/ui/section-pt-7.svg" alt="CAPACIDADES" width="100%">

## 📋 Capacidades

Consulta [docs/CAPABILITIES.md](docs/CAPABILITIES.md): o que está feito, o que tem testes e o que vive noutro projeto.

<a id="a-license"></a>

<img src="docs/assets/ui/section-pt-8.svg" alt="LICENÇA E CRÉDITOS" width="100%">

## 📜 Licença e créditos

Licença MIT. Criado por [Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/) (Island Crew). Se usares ou adaptares este projeto, mantém este crédito e o aviso da licença.

<img src="docs/assets/ui/pulse.svg" alt="" width="100%">

<div align="center">

Criado por **[Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/)** para a Island Crew<br>
**hola@islandcrew.es** · <b>Feito nas Canárias 🌴</b>

</div>
