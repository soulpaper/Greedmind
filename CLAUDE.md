<!-- GSD:project-start source:PROJECT.md -->
## Project

**GreedMind**

한국투자증권 Open Trading API를 활용하여 실시간으로 주식 매수 및 매도 추천을 제공하는 서비스입니다. 컵 앤 핸들 패턴, 이동평균선 정배열, 볼린저 밴드 스퀴즈, 일목균형표 등 다양한 기술적 지표를 종합적으로 분석하여 사용자에게 실시간 투자 신호를 전달합니다.

**Core Value:** 한국투자증권 API와 연동된 정교한 기술적 분석을 통해 신뢰도 높은 실시간 매매 신호를 제공함으로써 사용자의 투자 의사결정을 돕는 것입니다.

### Constraints

- **API**: 한국투자증권 Open Trading API의 속도 제한 및 사용 규정 준수
- **Performance**: 실시간 분석을 위한 지연 시간 최소화
- **Accuracy**: 기술적 분석 지표의 정확한 계산 및 검증
<!-- GSD:project-end -->

<!-- GSD:stack-start source:research/STACK.md -->
## Technology Stack

## Recommended Stack
### Core Frameworks
| Technology | Version | Purpose | Why |
|------------|---------|---------|-----|
| **Python** | 3.11+ | Analysis Engine | Superior libraries for technical analysis (Pandas, TA-Lib, SciPy). |
| **Node.js** | 20+ | KIS Collector | High concurrency and efficient non-blocking I/O for multiple WebSocket sessions. |
| **FastAPI** | Latest | API Layer | High performance, async support, and excellent documentation for internal services. |
### Database & State
| Technology | Version | Purpose | Why |
|------------|---------|---------|-----|
| **Redis** | 7+ | Message Broker & State Store | Sub-millisecond latency for Pub/Sub and caching rolling window OHLCV data. |
| **PostgreSQL**| 15+ | Persistent Storage | Storing user data, historical signals, and audit logs. |
| **TimescaleDB**| (Optional) | Time-series Storage | Optimized for storing and querying long-term historical price data. |
### Infrastructure
| Technology | Version | Purpose | Why |
|------------|---------|---------|-----|
| **Docker** | Latest | Containerization | Consistent environment for workers (Collector, Analyzer). |
| **FCM** | Latest | Notifications | Industry standard for mobile/web push notifications. |
### Supporting Libraries
| Library | Purpose | When to Use |
|---------|---------|-------------|
| **TA-Lib** | Technical Analysis | Standard calculations (MA, Bollinger, RSI). |
| **technicalindicators** | TA (Node.js) | Light calculations in the Collector/Frontend. |
| **scipy.signal**| Pattern Detection | Finding local peaks/troughs for Cup and Handle. |
| **websockets** | WS Client | Connecting to KIS API. |
## Alternatives Considered
| Category | Recommended | Alternative | Why Not |
|----------|-------------|-------------|---------|
| Language | Python | Go | Python has a richer ecosystem for complex pattern detection (SciPy). |
| Broker | Redis | Kafka | Kafka is overkill for initial scale; Redis Pub/Sub is easier to manage and faster for hot data. |
| Data Store | Redis | In-memory Object | In-memory object makes horizontal scaling difficult; Redis allows multiple workers to share state. |
## Installation (Preliminary)
# Python Analysis Engine
# Node.js Collector
## Sources
- [Korea Investment & Securities API Official Docs](https://apiportal.koreainvestment.com/)
- [TA-Lib Documentation](https://ta-lib.org/)
- [Redis Pub/Sub Documentation](https://redis.io/docs/manual/pubsub/)
<!-- GSD:stack-end -->

<!-- GSD:conventions-start source:CONVENTIONS.md -->
## Conventions

Conventions not yet established. Will populate as patterns emerge during development.
<!-- GSD:conventions-end -->

<!-- GSD:architecture-start source:ARCHITECTURE.md -->
## Architecture

Architecture not yet mapped. Follow existing patterns found in the codebase.
<!-- GSD:architecture-end -->

<!-- GSD:skills-start source:skills/ -->
## Project Skills

No project skills found. Add skills to any of: `.claude/skills/`, `.agents/skills/`, `.cursor/skills/`, or `.github/skills/` with a `SKILL.md` index file.
<!-- GSD:skills-end -->

<!-- GSD:workflow-start source:GSD defaults -->
## GSD Workflow Enforcement

Before using Edit, Write, or other file-changing tools, start work through a GSD command so planning artifacts and execution context stay in sync.

Use these entry points:
- `/gsd-quick` for small fixes, doc updates, and ad-hoc tasks
- `/gsd-debug` for investigation and bug fixing
- `/gsd-execute-phase` for planned phase work

Do not make direct repo edits outside a GSD workflow unless the user explicitly asks to bypass it.
<!-- GSD:workflow-end -->



<!-- GSD:profile-start -->
## Developer Profile

> Profile not yet configured. Run `/gsd-profile-user` to generate your developer profile.
> This section is managed by `generate-claude-profile` -- do not edit manually.
<!-- GSD:profile-end -->
