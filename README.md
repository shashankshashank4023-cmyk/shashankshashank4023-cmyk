<div align="center">
  <img src="./assets/header.svg" alt="Shashank Gowda — Backend, Distributed Systems & Applied AI Engineer" width="100%" />

  <br />

  <p>
    <a href="https://www.linkedin.com/in/shashank-gowda-37241927b"><img src="https://img.shields.io/badge/LinkedIn-0F172A?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
    <a href="https://x.com/Shashanknj"><img src="https://img.shields.io/badge/X-@Shashanknj-0F172A?style=flat-square&logo=x&logoColor=white" alt="X / Twitter" /></a>
    <a href="mailto:shashankshashank4023@gmail.com"><img src="https://img.shields.io/badge/Email-Contact-0F172A?style=flat-square&logo=gmail&logoColor=white" alt="Email" /></a>
    <a href="https://github.com/shashankshashank4023-cmyk?tab=repositories"><img src="https://img.shields.io/badge/Repositories-6_Shipped-0F172A?style=flat-square&logo=github&logoColor=white" alt="Repositories" /></a>
  </p>
</div>

<br />

I design and ship **fault-tolerant backend systems**, **low-latency Applied AI & RAG pipelines**, and **high-throughput developer and imaging software** — from database concurrency control and transactional outbox relays to custom GLSL shaders and 4K OpenCV capture pipelines.

My default engineering bar: **deterministic core first, measurable accuracy over guesswork, strict failure boundaries, and clean operability in production.**

---

## Featured Systems

Every project below is public, architecturally documented, and engineered for real failure modes rather than tutorial happy paths.

| System | Engineering Highlights | Stack | Live & Source |
| :--- | :--- | :--- | :--- |
| **[Vexor AI](https://github.com/shashankshashank4023-cmyk/vexor-ai)**<br /><sub>Autonomous PR Security, Performance & Architecture Reviewer</sub> | Event-driven webhook ingestion (`HMAC-SHA256`, Redis Lua/Bucket4j rate limiting, force-push fencing) → **zero-latency deterministic static analysis** → **PostgreSQL `pgvector` RAG** + self-correcting **Spring AI Critic Loop** → **Transactional Outbox** on Java 21 Virtual Threads + live SSE workbench with `git apply` Fix Simulator. | `Java 21` `Spring Boot 3.4` `Spring AI` `pgvector` `Redis` `React 18` `TypeScript` | [![CI](https://github.com/shashankshashank4023-cmyk/vexor-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/shashankshashank4023-cmyk/vexor-ai/actions/workflows/ci.yml)<br />[Live UI](https://vexor-ui.vercel.app/) · [API](https://vexor-ai-production.up.railway.app/) · [Repo](https://github.com/shashankshashank4023-cmyk/vexor-ai) |
| **[TechNova AI](https://github.com/shashankshashank4023-cmyk/technova-ai)**<br /><sub>Live-Data-Grounded AI Assistant</sub> | Continuously ingests live market, crypto, weather, and news feeds into SQL to eliminate stale training-weight hallucinations. Combines live web search, **dual-solver + reviewer verification**, inline source citations, file reading, project generation, and self-measured answer accuracy. | `Java 17` `Spring Boot 3.3` `SQL` `JavaScript` `Docker` | [![CI](https://github.com/shashankshashank4023-cmyk/technova-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/shashankshashank4023-cmyk/technova-ai/actions/workflows/ci.yml)<br />[Live App](https://technova-ai-production.up.railway.app) · [Repo](https://github.com/shashankshashank4023-cmyk/technova-ai) |
| **[A3 Overhead Book Scanner](https://github.com/shashankshashank4023-cmyk/a3-overhead-book-scanner-software)**<br /><sub>Archival 4K Ledger Digitization Workstation</sub> | Lock-free 30 FPS `3840×2160` `MJPG` UVC capture in `QThread`. Multi-stage **CIE `LAB` flat-field normalization**, ruled gridline suppression, 4-point homography (`INTER_CUBIC`), spine gutter splitting, vectorized **Sauvola thresholding**, and lossless **300 DPI PDF** export. | `Python 3.11+` `PySide6 / Qt 6` `OpenCV 4.10+` | [Repo](https://github.com/shashankshashank4023-cmyk/a3-overhead-book-scanner-software) |
| **[SP Tech Mart](https://github.com/shashankshashank4023-cmyk/sp-tech-mart)**<br /><sub>PC Hardware & Custom Rig E-Commerce</sub> | Stateless **JWT + RBAC** Spring Security API, **pessimistic-locked inventory checkout**, **Razorpay** signature/capture verification, 7-step interactive PC builder, and zero-friction dual persistence (**H2** demo mode / **MySQL 8** production). | `Java 17` `Spring Boot 3` `MySQL 8` `React 19` `Vite 8` `Docker` | [Live Store](https://sp-tech-mart-store.onrender.com/) · [Repo](https://github.com/shashankshashank4023-cmyk/sp-tech-mart) |
| **[INFINITY UNIVERSE](https://github.com/shashankshashank4023-cmyk/infinity-universe)**<br /><sub>Interactive 3D Astrophysics Observatory</sub> | Custom **GLSL raymarched Schwarzschild black hole** with bounded lensing intersection (`rBound = 12.0`), photon-sphere ring & relativistic **Doppler beaming**, **SGP4 orbital propagation**, and fault-tolerant live **NASA telemetry** across desktop and mobile GPUs. | `Three.js` `GLSL` `React Three Fiber` `Express` `NASA API` | [![CI](https://github.com/shashankshashank4023-cmyk/infinity-universe/actions/workflows/ci.yml/badge.svg)](https://github.com/shashankshashank4023-cmyk/infinity-universe/actions/workflows/ci.yml)<br />[Live App](https://infinity-universe-dun.vercel.app/) · [Repo](https://github.com/shashankshashank4023-cmyk/infinity-universe) |
| **[MUDRA Atelier](https://github.com/shashankshashank4023-cmyk/mudra-clothing)**<br /><sub>Bespoke Luxury Commerce & Concierge</sub> | Clean core/adapter split (`server/app.js` decoupled from HTTP listener & serverless handler) with a **dual-runtime portable persistence engine** deploying unchanged to both **Render** containers and **Vercel** serverless functions. | `Node.js` `Express 5` `React 18` `Vite 5` | [![CI](https://github.com/shashankshashank4023-cmyk/mudra-clothing/actions/workflows/ci.yml/badge.svg)](https://github.com/shashankshashank4023-cmyk/mudra-clothing/actions/workflows/ci.yml)<br />[Live Store](https://mudra-clothing.vercel.app/) · [Repo](https://github.com/shashankshashank4023-cmyk/mudra-clothing) |

---

## Engineering Focus & Architecture Map

```mermaid
flowchart LR
    subgraph Core["Backend & Distributed Systems"]
        J["Java 21 Virtual Threads · Spring Boot"]
        C["ACID Transactions · Transactional Outbox"]
        R["Redis Rate Limiting · Pessimistic Locking"]
    end

    subgraph AI["Applied AI & Data Grounding"]
        D["Deterministic Static Analysis First"]
        V["PostgreSQL pgvector RAG & SQL Grounding"]
        E["Critic / Dual-Solver Verification Loops"]
    end

    subgraph Edge["Real-Time Compute & Interfaces"]
        CV["4K UVC · OpenCV · CIE LAB · PySide6"]
        GL["WebGL · Three.js · GLSL Raymarching"]
        FE["React · TypeScript · SSE Streaming"]
    end

    Core --> AI
    AI --> Edge
```

### Design Principles I Follow

- **Determinism before LLMs:** Handle parsing, static rules, signatures, and locking deterministically; reserve models for synthesis and reasoning — then verify their output with critic/reviewer loops and measurable checks.
- **Explicit correctness under concurrency:** Design for duplicate deliveries, force-pushes, race conditions, and partial failures using HMAC verification, idempotency keys, transactional outboxes, and DB-level locking.
- **Latency & resource discipline:** Use Java 21 virtual threads, lock-free capture threads, bounded shader ray integration, and cache/rate-limit boundaries so systems remain responsive under load.
- **Zero-surprise operability:** Ship with CI pipelines, health endpoints, Dockerized local/cloud parity, clear architecture diagrams, and honest docs — no magic setup steps.

---

## Technical Stack

| Domain | Technologies |
| :--- | :--- |
| **Languages** | `Java (17 / 21)` · `Python (3.11+)` · `SQL / PL/pgSQL` · `TypeScript` · `JavaScript` · `GLSL` |
| **Backend & Systems** | `Spring Boot 3` · `Spring Security (JWT / RBAC)` · `REST & SSE` · `Express 5` · `Node.js` · `Distributed Systems` · `Data Structures & Algorithms` |
| **Data, Caching & AI** | `PostgreSQL 16` · `pgvector (RAG)` · `MySQL 8` · `H2` · `Redis (Lua / Bucket4j)` · `Spring AI` · `LLM Evaluation` |
| **Computer Vision & 3D** | `OpenCV` · `PySide6 / Qt 6` · `UVC 4K Capture` · `Three.js` · `React Three Fiber` · `WebGL / GLSL` |
| **Frontend** | `React (18 / 19)` · `Vite` · `Tailwind CSS` · `Accessible Monochrome / Technical UI` |
| **Cloud & Delivery** | `Docker` · `GitHub Actions CI` · `Railway` · `Vercel` · `Render` · `Linux / Windows` |

---

## Collaborate & Connect

Always happy to discuss **distributed backend architecture**, **production RAG / AI evaluation**, **Java 21 concurrency**, **OpenCV imaging pipelines**, or **open-source collaborations**.

If any architecture pattern or implementation detail in these repositories is useful—or if you spot a better trade-off—feel free to **open an issue, start a discussion, or send a PR**.

- **LinkedIn:** [linkedin.com/in/shashank-gowda-37241927b](https://www.linkedin.com/in/shashank-gowda-37241927b)
- **X / Twitter:** [@Shashanknj](https://x.com/Shashanknj)
- **Email:** [shashankshashank4023@gmail.com](mailto:shashankshashank4023@gmail.com)
- **Location:** Bangalore, Karnataka, India

<div align="center">
  <sub>Built for clarity, verifiability, and real-world scale.</sub>
</div>
