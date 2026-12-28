<p align="center">
  <a href="https://www.ashmeet.tech/">
    <img src="./assets/github-header-bunny.gif" width="880" alt="Ashmeet Singh Sandhu · Software &amp; AI. An animated bunny types beside a cup of coffee.">
  </a>
</p>

[Portfolio](https://www.ashmeet.tech/) · [LinkedIn](https://www.linkedin.com/in/ashmeet555/) · [Email](mailto:sandhuashmeet40@gmail.com) · [Open source](#open-source) · [Achievements](#achievements) · [Projects](#selected-builds) · [Tech stack](#tech-stack)

I enjoy building software that takes a messy workflow and makes it easier to use. I like following an idea from the first prototype through to the API, the background jobs, and the screen where someone actually uses it.

I’m drawn to **backend systems, applied ML, and developer tools**. The questions I find most interesting are what happens when a job gets interrupted, how to explain a model’s decision, and where a small open-source fix can save the next developer hours.

## Profile views

[![Profile view counter](https://komarev.com/ghpvc/?username=ASHMEET555&label=Profile%20Views&color=d9480f&style=flat-square)](https://github.com/antonkomarev/github-profile-views-counter#faq)

[Public repository views and clones →](./traffic.md)

## Open source <img src="https://user-images.githubusercontent.com/74038190/216649426-0c2ee152-84d8-4707-85c4-27a378d2f78a.gif" width="42" alt="">

### Landed upstream

| Project | Pull requests |
| :-- | :-- |
| <img src="./assets/logos/google-deepmind.png" width="22" height="22" alt=""> **Google DeepMind · Concordia** | [**#433**](https://github.com/google-deepmind/concordia/pull/433) · Preserve model exceptions after retries ([commit](https://github.com/google-deepmind/concordia/commit/9ece639ac439f42811bc9cc1b073d5ebf1a432b4), [maintainer note](https://github.com/google-deepmind/concordia/pull/433#issuecomment-6603164419))<br>[**#434**](https://github.com/google-deepmind/concordia/pull/434) · Fix a deadlock when closing the measurements registry ([commit](https://github.com/google-deepmind/concordia/commit/853453af56cef5e812a5ea5c163506b1a8cfd00c), [maintainer note](https://github.com/google-deepmind/concordia/pull/434#issuecomment-6612611151)) |
| <img src="./assets/logos/aws-powertools.png" width="22" height="22" alt=""> **AWS Powertools** | [**#8703**](https://github.com/aws-powertools/powertools-lambda-python/pull/8703) · Track async circuit breaker failures<br>[**#8702**](https://github.com/aws-powertools/powertools-lambda-python/pull/8702) · Add Amazon Connect campaign events<br>[**#8698**](https://github.com/aws-powertools/powertools-lambda-python/pull/8698) · Preserve empty Kafka record keys |
| <img src="./assets/logos/nvidia.png" width="22" height="22" alt=""> **NVIDIA · garak** | [**#2402**](https://github.com/NVIDIA/garak/pull/2402) · Preserve detector settings across IntentProbe runs |
| <img src="./assets/logos/rocm.png" width="22" height="22" alt=""> **AMD ROCm · AITER** | [**#7283**](https://github.com/ROCm/aiter/pull/7283) · Validate tensor layout in the HIP kernel |
| <img src="./assets/logos/codegraphcontext.png" width="22" height="22" alt=""> **CodeGraphContext** | [**#1641**](https://github.com/CodeGraphContext/CodeGraphContext/pull/1641) · Guard context switches during indexing<br>[**#1638**](https://github.com/CodeGraphContext/CodeGraphContext/pull/1638) · Fix an MCP argument alias<br>[**#1627**](https://github.com/CodeGraphContext/CodeGraphContext/pull/1627) · Restore repo paths on graph import |
| **AI Dev Assistant** | [**#1744**](https://github.com/imDarshanGK/AI-dev-assistant/pull/1744) · Hybrid analysis endpoint · [**#1735**](https://github.com/imDarshanGK/AI-dev-assistant/pull/1735) · Structured output retries<br>[**#1734**](https://github.com/imDarshanGK/AI-dev-assistant/pull/1734) · History DB error handling · [**#1733**](https://github.com/imDarshanGK/AI-dev-assistant/pull/1733) · LLM regression tests |

The two Concordia fixes landed on `main`. Maintainers closed the PRs manually after an internal sync issue.

### Open pull requests and issues

| Project | Pull requests and issues |
| :-- | :-- |
| <img src="./assets/logos/linkedin.png" width="22" height="22" alt=""> **LinkedIn · Liger Kernel** | [**PR #1593**](https://github.com/linkedin/Liger-Kernel/pull/1593) · Validate loss targets · [**PR #1596**](https://github.com/linkedin/Liger-Kernel/pull/1596) · Warn about unsupported dispatcher arguments |
| <img src="./assets/logos/traceroot.png" width="22" height="22" alt=""> **TraceRoot** | [**PR #4071**](https://github.com/traceroot-ai/traceroot/pull/4071) · Start the local Celery Beat scheduler · [**PR #4095**](https://github.com/traceroot-ai/traceroot/pull/4095) · Fix Claude cost estimates |
| <img src="./assets/logos/kubeflow.png" width="22" height="22" alt=""> **Kubeflow · Trainer** | [**Issue #4739**](https://github.com/kubeflow/trainer/issues/4739) · Reported dropped model URI options · [**Issue #4742**](https://github.com/kubeflow/trainer/issues/4742) · Reported an invalid scheduling field path |
| <img src="./assets/logos/nvidia.png" width="22" height="22" alt=""> **NVIDIA · garak** | [**PR #2390**](https://github.com/NVIDIA/garak/pull/2390) · Fix rounding for single-tier results |

[All upstream PRs](https://github.com/search?q=author%3AASHMEET555+is%3Apr+is%3Apublic+-user%3AASHMEET555&type=pullrequests) · [Open PRs](https://github.com/search?q=author%3AASHMEET555+is%3Apr+is%3Aopen+is%3Apublic+-user%3AASHMEET555&type=pullrequests) · [Open issues](https://github.com/search?q=author%3AASHMEET555+is%3Aissue+is%3Aopen+is%3Apublic+-user%3AASHMEET555&type=issues)

## Achievements

**HackerRank Orchestrate · December 2026** · **Rank 536 of 4,448** · **70.3/100**

I built a Python agent that recommended how to spend the remaining ad budgets across **30 client campaigns**. It reconstructed performance metrics and A/B comparisons from SQLite records available at each decision date, then inspected ad copy, images, or video when the creative could change the recommendation. A separate evaluator checked the plans for budget and eligibility rules, secondary metric limits, and citations that matched the evidence. [Solution repository](https://github.com/ASHMEET555/hackerrank-orchestrate-december26) · [Agent entry point](https://github.com/ASHMEET555/hackerrank-orchestrate-december26/blob/main/code/main.py)

## Experience

**[QueueBuster](https://queuebuster.co/) · AI Agent Development Intern** · May–Jul 2026<br>
Built Go services for point-of-sale fraud and anomaly detection on a payment platform processing **100,000+ merchant transactions a day**. Shipped multi-tenant rule engines, role-protected APIs, database migrations, and analyst triage workflows. Validated a challenger model alongside the rules at **0.95 AUC, 1% false-positive rate and under 500 ms p95 latency**.

## Selected builds

### [BaraatDispatch](https://github.com/ASHMEET555/BaraatDispatch) · Dispatch that adapts to delays

Built a capacity-aware pickup planner for weddings that turns train and flight updates into revised vehicle schedules. My changes cover saved wedding workspaces, shared arrival lookups with rate limits, driving routes, and replayable tests for planner and driver updates. Coordinators can preview a delay or cancellation before changing the live plan.

<a href="https://github.com/ASHMEET555/BaraatDispatch#aws-architecture"><img src="./assets/dispatch.svg" width="880" alt="Train and flight updates feed a capacity-aware planner, which generates rosters, routes and pickup ETAs."></a>

**Python · TypeScript · React · AWS Lambda · DynamoDB · Leaflet · OSRM**<br>
[Try the staging app](https://staging.d3fh0i41stzxlu.amplifyapp.com/) · [Architecture](https://github.com/ASHMEET555/BaraatDispatch#aws-architecture) · [Workspace & routing PR](https://github.com/ASHMEET555/BaraatDispatch/pull/22) · [Simulator PR](https://github.com/ASHMEET555/BaraatDispatch/pull/7)

### [ReturnGuard](https://github.com/ASHMEET555/returnguard) · Explainable payment risk

Co-built a PayPal merchant prototype that scores return-abuse risk between payment authorization and capture. A LightGBM model and TreeSHAP produce a risk score and reason codes for merchant review. I shipped the TypeScript SDK client, embedded authentication, and the Phase G dashboard and React SDK.

**Python · LightGBM · SHAP · Next.js · TypeScript · PayPal APIs**<br>
[SDK PR](https://github.com/ASHMEET555/returnguard/pull/9) · [Dashboard & React SDK PR](https://github.com/ASHMEET555/returnguard/pull/10) · [Demo walkthrough](https://github.com/ASHMEET555/returnguard/blob/main/docs/DEMO_SCRIPT.md)

### [TransitOps](https://github.com/ASHMEET555/Transit-Trucks) · Fleet operations from dispatch to closeout

Worked on endpoint integrations for the original fleet platform, connecting its dispatch, tracking and operations workflows. The Go-based demo follows trips from assignment to closeout, with simulated GPS positions, route geometry, exception signals, and role-based access for fleet managers and admins.

**Go · Next.js · PostgreSQL · WebSockets · Docker Compose**<br>
[Original FastAPI team build](https://github.com/Reaper-ai/TransitOps_Odoo2026) · [Go demo walkthrough](https://github.com/ASHMEET555/Transit-Trucks/blob/transitops-interview-demo/docs/INTERVIEW_DEMO.md)

### [FlashPoint](https://github.com/ASHMEET555/FlashPoint) · Live news intelligence

Built a streaming pipeline that ingests and deduplicates events from **50+ sources**, including Telegram, Reddit and RSS. A FastAPI backend and Qdrant retrieval layer feed an SSE dashboard with a live map and a chat interface that uses the current event stream as context.

**Python · FastAPI · Pathway · LangChain · Qdrant · Celery · Redis · PostgreSQL · TimescaleDB**<br>
[Watch the demo](https://youtu.be/lqzr3LzJZWU) · [Team repository](https://github.com/Reaper-ai/FlashPoint)

<details>
<summary><b>More builds and design work</b></summary>

- **[Aagaz](https://github.com/ASHMEET555/proofr)** matches early-career engineers with Indian startup founders using sourced facts and explainable scoring. It persists profiles in SQLite and checks outreach drafts against saved evidence. [Live demo](https://aagaz-three.vercel.app) · [Architecture](https://github.com/ASHMEET555/proofr/blob/main/docs/architecture.md)
- **[Durable Agent](https://github.com/ASHMEET555/softworkerai-takehome)** is a FastAPI and PostgreSQL prototype for long-running tool workflows. It persists approvals, recovers interrupted jobs, and uses idempotent steps and an audit log. [Design & evaluation](https://github.com/ASHMEET555/softworkerai-takehome/blob/main/SUBMISSION.md)
- **[3D CBCT Tooth Segmentation](https://github.com/ASHMEET555/3D-CBCT-Tooth-Segmentation)** runs nnU-Net v2 on dental CT volumes and exports per-tooth masks, FDI labels, and an interactive 3D viewer. [Pipeline and demo](https://github.com/ASHMEET555/3D-CBCT-Tooth-Segmentation#pipeline-overview)
- **[Briqen Creator Studio](https://github.com/ASHMEET555/briqen-ai-backend-architecture)** is a system design exercise for asynchronous media generation, covering durable jobs, transactional outbox, webhook reconciliation, and credit accounting.

</details>

## Tech stack <img src="https://user-images.githubusercontent.com/74038190/216654095-6f6772e4-e433-4bba-9164-1ca6f463ac3f.gif" width="42" alt="">

**Languages and interfaces**

<img src="https://skillicons.dev/icons?i=py,go,cpp,c,ts,js,html,css,react,nextjs,vite,nodejs&perline=12" alt="Python, Go, C++, C, TypeScript, JavaScript, HTML, CSS, React, Next.js, Vite and Node.js">

**Services, data and infrastructure**

<img src="https://skillicons.dev/icons?i=fastapi,flask,postgres,redis,mongodb,mysql,sqlite,dynamodb&perline=8" alt="FastAPI, Flask, PostgreSQL, Redis, MongoDB, MySQL, SQLite and DynamoDB">
<img src="https://skillicons.dev/icons?i=aws,gcp,docker,linux,git,github,githubactions,jenkins&perline=8" alt="AWS, Google Cloud, Docker, Linux, Git, GitHub, GitHub Actions and Jenkins">

**ML and retrieval**

<p>
  <img src="https://img.shields.io/badge/PyTorch-1B2534?logo=pytorch" alt="PyTorch">
  <img src="https://img.shields.io/badge/scikit--learn-1B2534?logo=scikitlearn" alt="scikit-learn">
  <img src="https://img.shields.io/badge/Hugging%20Face-1B2534?logo=huggingface" alt="Hugging Face">
  <img src="https://img.shields.io/badge/NumPy-1B2534?logo=numpy" alt="NumPy">
  <img src="https://img.shields.io/badge/pandas-1B2534?logo=pandas" alt="pandas">
  <img src="https://img.shields.io/badge/LangChain-1B2534?logo=langchain" alt="LangChain">
  <img src="https://img.shields.io/badge/LangGraph-1B2534?logo=langgraph" alt="LangGraph">
  <img src="https://img.shields.io/badge/Streamlit-1B2534?logo=streamlit" alt="Streamlit">
  <img src="https://img.shields.io/badge/ClickHouse-1B2534?logo=clickhouse" alt="ClickHouse">
  <img src="https://img.shields.io/badge/Celery-1B2534?logo=celery" alt="Celery">
  <img src="https://img.shields.io/badge/Leaflet-1B2534?logo=leaflet" alt="Leaflet">
</p>

| Area | Tools and practices |
| :-- | :-- |
| **Languages & UI** | Python, Go, C++, C, SQL, TypeScript, JavaScript, HTML, CSS, React, Next.js, Vite, Streamlit |
| **Backend & systems** | FastAPI, Flask, Node.js, REST, WebSockets, SSE, microservices, async workers, Celery, RQ, RBAC, multi-tenancy, idempotency, distributed systems, API design, debugging and performance optimization |
| **ML & retrieval** | PyTorch, JAX, scikit-learn, NumPy, pandas, LightGBM, SHAP, Isolation Forest, autoencoders, Hugging Face Transformers, nnU-Net, spaCy, LangChain, LangGraph, RAG, tool calling, model training, evaluation and gradient checkpointing |
| **Storage & pipelines** | PostgreSQL, Alembic, SQLAlchemy, TimescaleDB, ClickHouse, Redis, SQLite, MongoDB, MySQL, DynamoDB, Qdrant, FAISS, Pathway |
| **Infrastructure & tooling** | AWS (EC2, S3, RDS, Lambda, API Gateway, EventBridge, Cognito, Amplify), GCP, Docker, Docker Compose, Linux, Git, GitHub Actions, Jenkins, Valgrind, Wireshark, Caddy |
| **CS fundamentals** | Data structures and algorithms, system design, OOP, operating systems, computer networks, databases and theory of computation |

**Competitive programming** · [Codeforces Specialist (1530)](https://codeforces.com/profile/sandhuashmeet555) · [CodeChef 4★](https://www.codechef.com/users/ashmeet555/) · [LeetCode](https://leetcode.com/u/Ashmeet555/)

<sub>Animations from <a href="https://github.com/Anmol-Baranwal/Cool-GIFs-For-GitHub">Cool GIFs for GitHub</a>.</sub>
