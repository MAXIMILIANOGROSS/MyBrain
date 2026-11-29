<div align="center">

<p><a href="README.md"><img src="https://img.shields.io/badge/%F0%9F%87%AC%F0%9F%87%A7%20English-161B22?style=for-the-badge&labelColor=07132D" alt="English"></a> <a href="README.es.md"><img src="https://img.shields.io/badge/%F0%9F%87%AA%F0%9F%87%B8%20Espa%C3%B1ol-161B22?style=for-the-badge&labelColor=07132D" alt="Español"></a> <a href="README.de.md"><img src="https://img.shields.io/badge/%F0%9F%87%A9%F0%9F%87%AA%20Deutsch-161B22?style=for-the-badge&labelColor=07132D" alt="Deutsch"></a> <a href="README.pt.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B9%20Portugu%C3%AAs-161B22?style=for-the-badge&labelColor=07132D" alt="Português"></a> <a href="README.zh.md"><img src="https://img.shields.io/badge/%F0%9F%87%A8%F0%9F%87%B3%20%E4%B8%AD%E6%96%87-00D9FF?style=for-the-badge&labelColor=07132D" alt="中文"></a> <a href="README.pl.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B1%20Polski-161B22?style=for-the-badge&labelColor=07132D" alt="Polski"></a> <a href="README.ru.md"><img src="https://img.shields.io/badge/%F0%9F%87%B7%F0%9F%87%BA%20%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-161B22?style=for-the-badge&labelColor=07132D" alt="Русский"></a></p>

<img src="docs/assets/ui/hero-zh.svg" alt="MyBrain" width="100%">
<!-- contador:inicio -->
<p align="center"><img src="https://komarev.com/ghpvc/?username=MAXIMILIANOGROSS-mybrain&label=%F0%9F%91%81%20%E8%AE%BF%E9%97%AE%E9%87%8F&color=00d4ff&style=for-the-badge" alt="访问量"></p>
<!-- contador:fin -->

<a href="#a-what"><img src="docs/assets/ui/nav-zh-what.svg" alt="简介" height="44"></a> <a href="#a-loop"><img src="docs/assets/ui/nav-zh-loop.svg" alt="循环" height="44"></a> <a href="#a-safety"><img src="docs/assets/ui/nav-zh-safety.svg" alt="安全" height="44"></a> <a href="#a-start"><img src="docs/assets/ui/nav-zh-start.svg" alt="快速开始" height="44"></a> <a href="#a-arch"><img src="docs/assets/ui/nav-zh-arch.svg" alt="架构" height="44"></a> <a href="#a-license"><img src="docs/assets/ui/nav-zh-license.svg" alt="许可" height="44"></a>

<h3>为你的生意打造的“第二个自己”：每天一个可衡量的行动，由你批准，用真实数据衡量。</h3>

<img src="https://img.shields.io/badge/License-MIT-FFB52E?style=for-the-badge&labelColor=07132D" alt="MIT"> <img src="https://img.shields.io/badge/Cost-%E2%82%AC0-2BFF88?style=for-the-badge&labelColor=07132D" alt="free"> <img src="https://img.shields.io/badge/Tests-node%3Atest-00D9FF?style=for-the-badge&labelColor=07132D" alt="tests">

<img src="docs/assets/ui/ticker-zh.svg" alt="status" width="100%">
<img src="docs/assets/ui/pulse.svg" alt="" width="100%">

</div>

<a id="a-what"></a>

<img src="docs/assets/ui/section-zh-1.svg" alt="简介" width="100%">

## 🧠 简介

MyBrain 是你生意的 **第二个自己**。它每天 **观察真实数据**，**只提出一个可衡量的行动**，**等待你的批准**，**衡量结果**，并从你批准或拒绝的内容中 **学习**。

<img src="docs/assets/ui/stats-zh.svg" alt="stats" width="100%">

<table>
<tr><td width="50%"><img src="docs/assets/ui/feature-zh-1.svg" width="100%"></td><td width="50%"><img src="docs/assets/ui/feature-zh-2.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="docs/assets/ui/feature-zh-3.svg" width="100%"></td><td width="50%"><img src="docs/assets/ui/feature-zh-4.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="docs/assets/ui/feature-zh-5.svg" width="100%"></td><td width="50%"><img src="docs/assets/ui/feature-zh-6.svg" width="100%"></td></tr>
</table>

<a id="a-loop"></a>

<img src="docs/assets/ui/section-zh-2.svg" alt="循环" width="100%">

## 🔁 循环

<img src="docs/assets/ui/pipeline-zh.svg" alt="loop" width="100%">

<a id="a-safety"></a>

<img src="docs/assets/ui/section-zh-3.svg" alt="安全设计" width="100%">

## 🛡️ 安全设计

- 你的批准绑定你所看到行动的 **精确版本**（SHA-256 哈希）。一旦改变，就无法执行。
- 它 **绝不** 擅自发送消息或花钱。批准后发生什么由你决定（`ejecutar` 钩子）。
- **没有数据就没有结论**：没有数据的指标显示为“无数据”，绝不会算作成功。
- 代码、价格、支出和法律相关变更 **始终** 需要人工确认；多次被撤回后，自动模式会自行关闭。

<a id="a-start"></a>

<img src="docs/assets/ui/section-zh-4.svg" alt="快速开始" width="100%">

## 🚀 快速开始

1. 创建 Supabase 项目，并在 SQL Editor 中运行 `supabase/maxi.sql`。
2. 编辑 `src/maxi.config.ts`（你的生意以及要衡量的数据表）。
3. 将 `.env.example` 复制为 `.env` 并填写，然后运行 `npm install`。
4. 试运行：`node --env-file=.env --experimental-strip-types src/cli.ts ciclo`，然后 `pendientes`，再 `aprobar <id>`。
5. 自动运行：在 GitHub 中添加密钥（`SUPABASE_URL`、`SUPABASE_SERVICE_ROLE_KEY`、`LLM_*`），并设置变量 `MAXI_ACTIVO=true`。

`npm test` 运行纯逻辑测试（无需网络），每次推送也会在 CI 中运行。

<div align="center"><img src="docs/assets/video.webp" alt="MYBRAIN" width="100%"></div>

<a id="a-arch"></a>

<img src="docs/assets/ui/section-zh-5.svg" alt="架构" width="100%">

## 🏗️ 架构

```mermaid
flowchart LR
  D[("📊 你的数据<br>Supabase 数据表")] --> C["🔁 ciclo.ts<br>观察 · 衡量 · 学习"]
  C --> AI["🤖 AI<br>任意兼容 API"]
  AI --> N["🔐 nucleo.ts<br>解析 · SHA-256"]
  N --> P["💡 提议<br>每天 1 个"]
  P --> Y{"👤 你<br>批准 / 拒绝"}
  Y --> PO["⚖️ politica.ts<br>自动或人工"]
  PO --> E["⚙️ ejecutar<br>你的钩子"]
  E --> ME[("🧠 记忆<br>maxi.sql")]
  ME --> C
  CR["⏰ 每日定时任务<br>GitHub Actions"] --> C
```

<img src="docs/assets/ui/section-zh-6.svg" alt="技术栈" width="100%">

## 🛠️ 技术栈

<p align="center">
<img src="https://img.shields.io/badge/TypeScript-strip-types-3178C6?style=for-the-badge&labelColor=07132D&logo=typescript&logoColor=white" alt="TypeScript">
<img src="https://img.shields.io/badge/Node.js-22-339933?style=for-the-badge&labelColor=07132D&logo=nodedotjs&logoColor=white" alt="Node.js">
<img src="https://img.shields.io/badge/Supabase-free%20tier-3ECF8E?style=for-the-badge&labelColor=07132D&logo=supabase&logoColor=white" alt="Supabase">
<img src="https://img.shields.io/badge/GitHub%20Actions-daily%20cycle-2088FF?style=for-the-badge&labelColor=07132D&logo=githubactions&logoColor=white" alt="GitHub Actions">
<img src="https://img.shields.io/badge/OpenAI-compatible-Groq%20%C2%B7%20OpenRouter%20%C2%B7%20Ollama-873DFF?style=for-the-badge&labelColor=07132D" alt="OpenAI-compatible">
<img src="https://img.shields.io/badge/SHA-256-exact%20approval-FFB52E?style=for-the-badge&labelColor=07132D" alt="SHA-256">
<img src="https://img.shields.io/badge/node%3Atest-CI-FF6B47?style=for-the-badge&labelColor=07132D" alt="node:test">
</p>

<img src="docs/assets/ui/section-zh-7.svg" alt="能力" width="100%">

## 📋 能力

请查看 [docs/CAPABILITIES.md](docs/CAPABILITIES.md)：哪些已实现、哪些有测试、哪些仍在其他项目中。

<a id="a-license"></a>

<img src="docs/assets/ui/section-zh-8.svg" alt="许可与署名" width="100%">

## 📜 许可与署名

MIT 许可。由 [Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/)（Island Crew）创建。如果你使用或改编本项目，请保留此署名和许可声明。

<img src="docs/assets/ui/pulse.svg" alt="" width="100%">

<div align="center">

由 **[Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/)** 为 Island Crew 创建<br>
**hola@islandcrew.es** · <b>加那利群岛制造 🌴</b>

</div>
