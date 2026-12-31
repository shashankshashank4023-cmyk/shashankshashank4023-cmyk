# Shashank NJ

Java backend & applied AI developer (B.E. ECE '26, Bangalore) building reliable Spring Boot services and grounded LLM workflows.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-shashank--gowda-0A66C2?style=flat&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/shashank-gowda-37241927b)
[![Email](https://img.shields.io/badge/Email-shashankshashank4023%40gmail.com-D14836?style=flat&logo=gmail&logoColor=white)](mailto:shashankshashank4023@gmail.com)
[![GitHub](https://img.shields.io/badge/GitHub-shashankshashank4023--cmyk-181717?style=flat&logo=github&logoColor=white)](https://github.com/shashankshashank4023-cmyk)
![LeetCode](https://img.shields.io/badge/LeetCode-250%2B%20Solved-FFA116?style=flat&logo=leetcode&logoColor=white)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/recruiter-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/recruiter-light.svg" />
  <img alt="6-second recruiter hiring brief for Shashank NJ" src="./assets/recruiter-dark.svg" width="100%" />
</picture>

## About

I build backend-heavy applications in Java 21, Spring Boot, and SQL/NoSQL databases, putting deterministic checks in front of LLM calls so failures stay predictable. Across internships at KodNest Technologies and Unstop and my two flagship projects—**Vexor AI** and **TechNova AI**—I've worked on signed webhook ingestion, transactional outboxes, `pgvector` retrieval, SSE streaming, and containerized cloud deployments. I've also solved 250+ LeetCode problems alongside systems work.

## Featured Projects

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://vexor-ui.vercel.app/"><img src="./assets/cover-vexor.svg" alt="Vexor AI PR security review workbench preview" width="100%" /></a><br />
      <strong>Vexor AI — PR Security Reviewer</strong><br />
      <sub><a href="https://github.com/shashankshashank4023-cmyk/vexor-ai">Repo</a> · <a href="https://vexor-ui.vercel.app/">Live UI</a> · <a href="https://vexor-ai-production.up.railway.app/">API</a> · <a href="https://github.com/shashankshashank4023-cmyk/vexor-ai/actions">CI</a></sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://technova-ai-production.up.railway.app"><img src="./assets/cover-technova.svg" alt="TechNova AI live-data-grounded assistant preview" width="100%" /></a><br />
      <strong>TechNova AI — Grounded AI Assistant</strong><br />
      <sub><a href="https://github.com/shashankshashank4023-cmyk/technova-ai">Repo</a> · <a href="https://technova-ai-production.up.railway.app">Live App</a> · <a href="https://github.com/shashankshashank4023-cmyk/technova-ai/actions">CI</a></sub>
    </td>
  </tr>
</table>

### 1. Vexor AI — Autonomous PR Security Reviewer

**Problem:** Manual PR reviews miss leaked credentials and OWASP/CWE bugs, while naive LLM bots hallucinate line numbers and duplicate work on webhook retries or force-pushes.  
**Solution:** Multi-module Spring Boot 3.4 / Java 21 platform with HMAC-signed webhooks, regex + Shannon-entropy scans, `pgvector` CWE/OWASP retrieval, a Spring AI critic pass, and an SSE React/TypeScript diff workbench. Runs locally without paid keys via seeded RBAC personas and deterministic fallback rules.

```mermaid
flowchart LR
    GH[GitHub Webhook] -->|HMAC-SHA256| ING[Ingestion + Rate Limiter]
    ING -->|ACID Tx| DB[(PostgreSQL + pgvector)]
    DB -->|Outbox 250ms| REL[Virtual Threads Relay]
    REL --> SCAN[Diff + Entropy Scanner]
    SCAN --> RAG[pgvector HNSW RAG]
    RAG --> AI[Spring AI + Critic Pass]
    AI -->|SSE| UI[React Split-Diff UI]
```

- **Static checks before LLM calls:** Filters lockfiles/docs, runs regex + Shannon-entropy (`H ≥ 3.85`) secret scanning, and rejects AI findings outside parsed hunk bounds. Adds parsing code upfront, but avoids wasted LLM calls and invalid line references.
- **Transactional outbox + virtual threads:** Decouples HTTP `202` acknowledgement from analysis latency inside one DB transaction with `head_sha` force-push fencing. Trade-off: the 250ms poller marks rows `DISPATCHED` without `SKIP LOCKED` (simple single-node design; needs row-locking for multi-replica scale).
- **Deterministic fallback:** Rule-based checks (`dangerouslySetInnerHTML`, `.findById(`) keep the full pipeline runnable when `OPENAI_API_KEY` is unset, trading analysis depth for zero-key reproducibility.

<details>
  <summary><strong>View Vexor AI architecture blueprint &amp; live sign-in screenshot</strong></summary>
  <br />
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/architecture-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/architecture-light.svg" />
    <img alt="Vexor AI 4-zone system architecture blueprint" src="./assets/architecture-dark.svg" width="100%" />
  </picture>
  <br /><br />
  <img alt="Vexor AI deployed dark-mode sign-in screen with evaluation RBAC accounts" src="./assets/vexor-signin.png" width="100%" />
</details>

### 2. TechNova AI — Live-Data-Grounded AI Assistant

**Problem:** General chat assistants guess time-sensitive facts from stale training weights, hide sources, and lack feedback tracking.  
**Solution:** Spring Boot 3.3 / Java 17 app with a zero-build vanilla JS PWA that ingests FX, crypto, weather, and RSS news feeds into SQL on a schedule, routes queries across `chat`, `think`, `build`, and `create` modes via Anthropic's API, and logs thumbs feedback and latency metrics. Includes **Live Data Demo Mode** when `ANTHROPIC_API_KEY` is unset.

```mermaid
flowchart LR
    UI[Vanilla JS PWA] -->|REST / SSE| API[Spring Boot 3.3 API]
    API --> ANS[AnswerService]
    LIVE[Scheduled Ingestion] --> SQL[(H2 / PostgreSQL)]
    ANS --> SQL
    API --> STORE{ConversationStore}
    STORE --> SQL
    STORE -. mongo profile .-> MONGO[(MongoDB)]
    ANS --> LLM[Anthropic Messages API]
```

- **Dual-solver + judge (`think` mode):** Runs two parallel `CompletableFuture` solutions plus a reviewer returning `AGREE` or `RESOLVED`. Improves self-consistency on multi-step prompts, trading 3× token cost and non-streaming latency.
- **Profile-switched `ConversationStore`:** Uses SQL by default and swaps to MongoDB under `SPRING_PROFILES_ACTIVE=mongo`, keeping local setup lightweight while supporting document persistence.
- **In-memory Caffeine limiter:** Protects paid endpoints per IP without Redis — lower operational complexity, single-instance trade-off.

## Technical Depth (Verified in Code)

| Area | Proof in code | Source |
| :--- | :--- | :--- |
| **API design** | Versioned REST, `ProblemDetail` advice, Bean Validation, `@PreAuthorize`, SSE streams | [`ApiControllers.java`](https://github.com/shashankshashank4023-cmyk/vexor-ai/blob/main/vexor-api/src/main/java/com/vexor/api/controller/ApiControllers.java) · [`ChatController.java`](https://github.com/shashankshashank4023-cmyk/technova-ai/blob/main/src/main/java/com/technova/ChatController.java) |
| **Data modelling** | Flyway `vector(1536)` HNSW schema, `@Version` FSM, outbox, immutable trigger; SQL/Mongo swap | [`V1__init_l7_schema.sql`](https://github.com/shashankshashank4023-cmyk/vexor-ai/blob/main/vexor-api/src/main/resources/db/migration/V1__init_l7_schema.sql) · [`MongoConversationStore.java`](https://github.com/shashankshashank4023-cmyk/technova-ai/blob/main/src/main/java/com/technova/MongoConversationStore.java) |
| **Caching & limits** | Atomic Redis Lua token bucket + Bucket4j fallback; Caffeine per-IP filter | [`Bucket4jRateLimiter.java`](https://github.com/shashankshashank4023-cmyk/vexor-ai/blob/main/vexor-api/src/main/java/com/vexor/api/ratelimit/Bucket4jRateLimiter.java) · [`RateLimitFilter.java`](https://github.com/shashankshashank4023-cmyk/technova-ai/blob/main/src/main/java/com/technova/RateLimitFilter.java) |
| **Retrieval & AI** | `pgvector` cosine lookup + Micrometer counters; critic pass `< 0.85`; scheduled live feeds | [`RagKnowledgeService.java`](https://github.com/shashankshashank4023-cmyk/vexor-ai/blob/main/vexor-analysis/src/main/java/com/vexor/analysis/rag/RagKnowledgeService.java) · [`StructuredAiAuditEngine.java`](https://github.com/shashankshashank4023-cmyk/vexor-ai/blob/main/vexor-analysis/src/main/java/com/vexor/analysis/ai/StructuredAiAuditEngine.java) · [`LiveDataService.java`](https://github.com/shashankshashank4023-cmyk/technova-ai/blob/main/src/main/java/com/technova/LiveDataService.java) |
| **Security** | Constant-time HMAC-SHA256, AES-256-GCM secrets, SoD override guard, magic-byte + XXE-safe DOCX | [`HmacSignatureVerifier.java`](https://github.com/shashankshashank4023-cmyk/vexor-ai/blob/main/vexor-api/src/main/java/com/vexor/api/security/HmacSignatureVerifier.java) · [`WebhookSecretCipher.java`](https://github.com/shashankshashank4023-cmyk/vexor-ai/blob/main/vexor-api/src/main/java/com/vexor/api/security/WebhookSecretCipher.java) · [`FileService.java`](https://github.com/shashankshashank4023-cmyk/technova-ai/blob/main/src/main/java/com/technova/FileService.java) |
| **Testing** | Testcontainers (`pgvector:pg16`) + WireMock integration test, Mockito governance, JUnit 5 | [`WebhookPipelineIntegrationTest.java`](https://github.com/shashankshashank4023-cmyk/vexor-ai/blob/main/vexor-api/src/test/java/com/vexor/api/integration/WebhookPipelineIntegrationTest.java) · [`ReviewGovernanceOverrideTest.java`](https://github.com/shashankshashank4023-cmyk/vexor-ai/blob/main/vexor-api/src/test/java/com/vexor/api/service/ReviewGovernanceOverrideTest.java) · [`AnswerServiceTest.java`](https://github.com/shashankshashank4023-cmyk/technova-ai/blob/main/src/test/java/com/technova/AnswerServiceTest.java) |
| **Deployment** | Multi-stage non-root Dockerfiles (ZGC / SerialGC), GitHub Actions CI, Railway/Render/Vercel | [`Dockerfile`](https://github.com/shashankshashank4023-cmyk/vexor-ai/blob/main/Dockerfile) · [`ci.yml`](https://github.com/shashankshashank4023-cmyk/vexor-ai/blob/main/.github/workflows/ci.yml) · [`render.yaml`](https://github.com/shashankshashank4023-cmyk/technova-ai/blob/main/render.yaml) |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/telemetry-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/telemetry-light.svg" />
  <img alt="Live GitHub engineering telemetry dashboard for shashankshashank4023-cmyk" src="./assets/telemetry-dark.svg" width="100%" />
</picture>

<sub>Auto-refreshed every 12 hours by [`scripts/update_profile.py`](./scripts/update_profile.py) via [GitHub Actions](./.github/workflows/update-profile.yml) — zero third-party card proxies.</sub>

<!-- ACTIVITY:START -->
| Date | Repository | Commit | Summary |
| :--- | :--- | :--- | :--- |
| `2026-12-10` | [`a3-overhead-book-scanner-software`](https://github.com/shashankshashank4023-cmyk/a3-overhead-book-scanner-software) | [`83f8a97`](https://github.com/shashankshashank4023-cmyk/a3-overhead-book-scanner-software/commit/83f8a979ec1910f7ea87ba77d0051a2c51890d9c) | docs: add step-by-step pipeline walkthrough to README |
| `2026-12-05` | [`sp-tech-mart`](https://github.com/shashankshashank4023-cmyk/sp-tech-mart) | [`8991dbe`](https://github.com/shashankshashank4023-cmyk/sp-tech-mart/commit/8991dbeb658fb6513207e6ac696d9c2d071d3674) | chore: add GitHub Actions CI, MIT license, and developer showcase README |
| `2026-12-05` | [`technova-ai`](https://github.com/shashankshashank4023-cmyk/technova-ai) | [`b2b2452`](https://github.com/shashankshashank4023-cmyk/technova-ai/commit/b2b24524c6107d45c444e09e9b0ae19f6403e02c) | feat: add graceful Live Data Demo Mode fallback when ANTHROPIC_API_KEY is unset |
| `2026-12-04` | [`vexor-ai`](https://github.com/shashankshashank4023-cmyk/vexor-ai) | [`0b3fe0a`](https://github.com/shashankshashank4023-cmyk/vexor-ai/commit/0b3fe0a9e708ecb2021d259f4b613a81912179c5) | style(ui): unify entire inside workbench and diff viewer in pure black and white monochrome |
<!-- ACTIVITY:END -->

<details>
  <summary><strong>More public systems (4 additional repositories)</strong></summary>
  <br />
  <a href="https://github.com/shashankshashank4023-cmyk/a3-overhead-book-scanner-software"><code>a3-overhead-book-scanner-software</code></a> (Python / OpenCV / Qt 6) ·
  <a href="https://github.com/shashankshashank4023-cmyk/sp-tech-mart"><code>sp-tech-mart</code></a> (Java / Spring Boot / Razorpay) ·
  <a href="https://github.com/shashankshashank4023-cmyk/mudra-clothing"><code>mudra-clothing</code></a> (Node / Vercel &amp; Render) ·
  <a href="https://github.com/shashankshashank4023-cmyk/infinity-universe"><code>infinity-universe</code></a> (Three.js / GLSL)
</details>

## Skills

| Group | Technologies |
| :--- | :--- |
| **Languages** | Java (17 / 21), SQL, TypeScript, JavaScript, HTML/CSS |
| **Backend** | Spring Boot 3, Spring Security (JWT / RBAC), Spring Data JPA / Hibernate, Flyway, REST, SSE, Maven |
| **AI** | Spring AI (`ChatClient`, `BeanOutputConverter`, `EmbeddingModel`), `pgvector` RAG, Anthropic Messages API, critic/judge passes |
| **Data** | PostgreSQL 16 (`pgvector`, triggers), Redis (Lua token bucket), MongoDB, H2, Caffeine |
| **Frontend** | React 18, TypeScript, Tailwind CSS, Vite, `react-diff-viewer-continued`, vanilla JS ES modules |
| **DevOps** | Docker, Docker Compose, GitHub Actions CI, JUnit 5, Mockito, Testcontainers, WireMock, Railway, Vercel, Render |

## Experience & Education

- **Java Full Stack with AI Intern — KodNest Technologies** *(Feb – Sep 2026, Bangalore)*  
  Built modular Spring Boot REST APIs with relational schemas, validation, and centralized exception handling; integrated Spring AI workflows inside sprint deliverables.
- **AI Intern — Unstop** *(Nov 2025 – Feb 2026, Remote)*  
  Built Python preprocessing pipelines and JSON-schema-enforced prompt orchestration workflows, iterating on output reliability and latency.
- **B.E. Electronics & Communication — Visvesvaraya Technological University (VTU)** *(Nov 2022 – Jun 2026 · CGPA 7.5)*  
  Focused self-study on DSA (250+ LeetCode solved), relational databases, and backend systems in Java.

## Currently Learning & Open To

- **Learning:** Multi-replica outbox claiming (`FOR UPDATE SKIP LOCKED`), reproducible RAG evaluation harnesses, and OpenTelemetry tracing in Spring Boot.
- **Open to:** Entry-level **Backend Engineer (Java / Spring Boot)** and **Applied AI Engineer** roles in Bangalore or remote — [shashankshashank4023@gmail.com](mailto:shashankshashank4023@gmail.com).
