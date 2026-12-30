<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/wordmark-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/wordmark-light.svg" />
  <img alt="Shashank Gowda — Engineer's Manual" src="./assets/wordmark-dark.svg" width="100%" />
</picture>

<p align="center">
  <a href="#systems"><code>systems</code></a> ·
  <a href="#telemetry"><code>telemetry</code></a> ·
  <a href="#activity"><code>activity</code></a> ·
  <a href="#stances"><code>stances</code></a> ·
  <a href="#stack"><code>stack</code></a> ·
  <a href="https://www.linkedin.com/in/shashank-gowda-37241927b"><code>linkedin</code></a> ·
  <a href="https://x.com/Shashanknj"><code>x</code></a> ·
  <a href="mailto:shashankshashank4023@gmail.com"><code>email</code></a>
</p>

### SYNOPSIS

I build backend services, distributed state pipelines, and grounded AI systems — mostly in **Java 21**, **Spring Boot**, **PostgreSQL**, **Redis**, and **Python**. Every repository below is public, deployed where applicable, and engineered around explicit failure modes instead of demo happy paths.

---

### SYSTEMS

| System | Engineering Abstract | Live / Source |
| :--- | :--- | :--- |
| **[`vexor-ai`](https://github.com/shashankshashank4023-cmyk/vexor-ai)**<br /><sub>Java 21 · Spring AI · pgvector · Redis · TS</sub> | Autonomous PR security & architecture reviewer. Verifies webhooks via `HMAC-SHA256`, enforces per-repo Redis Lua / Bucket4j rate limits, runs zero-latency deterministic static analysis **before** invoking a `pgvector` RAG + Spring AI critic loop, and dispatches work through a transactional outbox on virtual threads. | [UI](https://vexor-ui.vercel.app/) · [API](https://vexor-ai-production.up.railway.app/) · [CI](https://github.com/shashankshashank4023-cmyk/vexor-ai/actions) |
| **[`technova-ai`](https://github.com/shashankshashank4023-cmyk/technova-ai)**<br /><sub>Java 17 · Spring Boot 3 · SQL · Docker</sub> | Live-data-grounded AI assistant that eliminates stale-weight hallucinations. Continuously ingests real-time market, crypto, weather, and news feeds into SQL, pairs web search with a dual-solver + reviewer pipeline, cites sources inline, and tracks measured accuracy. | [App](https://technova-ai-production.up.railway.app) · [CI](https://github.com/shashankshashank4023-cmyk/technova-ai/actions) |
| **[`a3-overhead-book-scanner-software`](https://github.com/shashankshashank4023-cmyk/a3-overhead-book-scanner-software)**<br /><sub>Python 3.11+ · PySide6 · OpenCV 4.10+</sub> | Windows archival workstation for A3 bound ledgers. Lock-free 30 FPS `3840×2160` `MJPG` UVC capture in `QThread`, CIE `LAB` flat-field normalization, ruled gridline suppression, `INTER_CUBIC` homography dewarp, spine splitting, vectorized Sauvola thresholding, and lossless 300 DPI PDF export. | [Source](https://github.com/shashankshashank4023-cmyk/a3-overhead-book-scanner-software) |
| **[`sp-tech-mart`](https://github.com/shashankshashank4023-cmyk/sp-tech-mart)**<br /><sub>Java 17 · Spring Boot 3 · MySQL 8 · React 19</sub> | Hardware e-commerce platform and 7-step custom PC builder. Implements stateless JWT + RBAC security, pessimistic-locked inventory checkout, Razorpay signature/capture verification, and single-flag H2 demo / MySQL 8 production persistence. | [Store](https://sp-tech-mart-store.onrender.com/) · [CI](https://github.com/shashankshashank4023-cmyk/sp-tech-mart/actions) |
| **[`infinity-universe`](https://github.com/shashankshashank4023-cmyk/infinity-universe)**<br /><sub>Three.js · GLSL · R3F · Express · NASA API</sub> | Real-time 3D astrophysics observatory. Renders a custom GLSL raymarched Schwarzschild black hole with bounded lensing (`rBound = 12.0`) and relativistic Doppler beaming, SGP4 orbital propagation, and fault-tolerant NASA telemetry on desktop and mobile GPUs. | [App](https://infinity-universe-dun.vercel.app/) · [CI](https://github.com/shashankshashank4023-cmyk/infinity-universe/actions) |
| **[`mudra-clothing`](https://github.com/shashankshashank4023-cmyk/mudra-clothing)**<br /><sub>Node.js · Express 5 · React 18 · Vite 5</sub> | Bespoke luxury commerce platform built with a strict core/adapter boundary (`server/app.js` decoupled from HTTP listener & serverless entry) and a dual-runtime persistence layer deploying unchanged to Render and Vercel. | [Store](https://mudra-clothing.vercel.app/) · [CI](https://github.com/shashankshashank4023-cmyk/mudra-clothing/actions) |

---

### TELEMETRY

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/telemetry-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/telemetry-light.svg" />
  <img alt="Live GitHub engineering telemetry for shashankshashank4023-cmyk" src="./assets/telemetry-dark.svg" width="100%" />
</picture>

<sub>Generated inside this repository by [`scripts/update_profile.py`](./scripts/update_profile.py) and refreshed every 12 hours via [GitHub Actions](./.github/workflows/update-profile.yml) — no external card proxies, no stale screenshots.</sub>

---

### ACTIVITY

<!-- ACTIVITY:START -->
| Date | Repository | Commit | Summary |
| :--- | :--- | :--- | :--- |
| `2026-12-10` | [`a3-overhead-book-scanner-software`](https://github.com/shashankshashank4023-cmyk/a3-overhead-book-scanner-software) | [`83f8a97`](https://github.com/shashankshashank4023-cmyk/a3-overhead-book-scanner-software/commit/83f8a979ec1910f7ea87ba77d0051a2c51890d9c) | docs: add step-by-step pipeline walkthrough to README |
| `2026-12-05` | [`sp-tech-mart`](https://github.com/shashankshashank4023-cmyk/sp-tech-mart) | [`8991dbe`](https://github.com/shashankshashank4023-cmyk/sp-tech-mart/commit/8991dbeb658fb6513207e6ac696d9c2d071d3674) | chore: add GitHub Actions CI, MIT license, and developer showcase README |
| `2026-12-05` | [`technova-ai`](https://github.com/shashankshashank4023-cmyk/technova-ai) | [`b2b2452`](https://github.com/shashankshashank4023-cmyk/technova-ai/commit/b2b24524c6107d45c444e09e9b0ae19f6403e02c) | feat: add graceful Live Data Demo Mode fallback when ANTHROPIC_API_KEY is unset |
| `2026-12-04` | [`infinity-universe`](https://github.com/shashankshashank4023-cmyk/infinity-universe) | [`d29bb52`](https://github.com/shashankshashank4023-cmyk/infinity-universe/commit/d29bb52642c98204912892015d7546ac402dfa23) | docs(oss): add CI workflow, MIT license, and architecture showcase README |
| `2026-12-04` | [`mudra-clothing`](https://github.com/shashankshashank4023-cmyk/mudra-clothing) | [`b91707b`](https://github.com/shashankshashank4023-cmyk/mudra-clothing/commit/b91707bb87200085134d24fe2b37944f7d7ddb18) | chore: add GitHub Actions CI and developer showcase README |
| `2026-12-04` | [`vexor-ai`](https://github.com/shashankshashank4023-cmyk/vexor-ai) | [`0b3fe0a`](https://github.com/shashankshashank4023-cmyk/vexor-ai/commit/0b3fe0a9e708ecb2021d259f4b613a81912179c5) | style(ui): unify entire inside workbench and diff viewer in pure black and white monochrome |
<!-- ACTIVITY:END -->

---

### STANCES

1. **Deterministic code before models.** Parse, validate, lock, and enforce invariants in plain code first. Bring an LLM in only where synthesis or ambiguity genuinely lives — then verify its output.
2. **Design for the retry, not the first request.** Duplicate webhooks, force-pushes, partial network drops, and concurrent checkouts are normal traffic. Idempotency keys, outboxes, and DB locks beat hope.
3. **Measure instead of claiming.** Ship green CI, `/actuator/health`, citation trails, and reproducible local demo modes. If another engineer cannot run or audit a system in five minutes, the design isn't finished.
4. **Restraint is a feature.** Fewer abstractions, fewer runtime dependencies, clearer boundaries, and honest documentation always outlive clever scaffolding.

---

### STACK

```text
languages     java (17/21) · python (3.11+) · sql / plpgsql · typescript · javascript · glsl
backend       spring boot 3 · spring security (jwt/rbac) · spring ai · rest · sse · express 5 · node.js
state / ai    postgresql 16 · pgvector (rag) · mysql 8 · redis (lua/bucket4j) · transactional outbox
vision / 3d   opencv · pyside6 / qt 6 · 4k uvc mjpg · three.js · react three fiber · webgl
infra / ci    docker · github actions · railway · vercel · render · linux / windows
```

---

### SEE ALSO

- **GitHub:** [github.com/shashankshashank4023-cmyk](https://github.com/shashankshashank4023-cmyk)
- **LinkedIn:** [linkedin.com/in/shashank-gowda-37241927b](https://www.linkedin.com/in/shashank-gowda-37241927b)
- **X:** [@Shashanknj](https://x.com/Shashanknj)
- **Email:** [shashankshashank4023@gmail.com](mailto:shashankshashank4023@gmail.com)

<sub>Open to architecture discussions, code reviews, issues, and PRs across any repository above. Bangalore, Karnataka, India.</sub>
