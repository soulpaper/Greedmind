# Technology Stack: GreedMind

**Project:** GreedMind
**Researched:** 2025-05-22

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

```bash
# Python Analysis Engine
pip install fastapi uvicorn pandas ta-lib scipy redis

# Node.js Collector
npm install ws redis dotenv
```

## Sources

- [Korea Investment & Securities API Official Docs](https://apiportal.koreainvestment.com/)
- [TA-Lib Documentation](https://ta-lib.org/)
- [Redis Pub/Sub Documentation](https://redis.io/docs/manual/pubsub/)
