# Research Summary: GreedMind

**Project:** GreedMind
**Domain:** Real-time Stock Recommendation Service
**Date:** 2025-05-22

## Executive Summary

GreedMind is a high-performance stock recommendation engine designed to provide real-time signals based on complex technical analysis patterns, specifically focusing on the **Cup and Handle**, **Bollinger Squeeze**, and **Ichimoku Kinko Hyo**. To achieve the necessary low-latency response times required for competitive trading, the system utilizes the Korea Investment & Securities (KIS) API and an event-driven microservices architecture. The design decouples data collection (Node.js) from intensive mathematical analysis (Python/TA-Lib/SciPy), using Redis as a high-speed messaging and state backbone.

The research confirms that the primary differentiator for GreedMind will be its ability to detect and explain geometric patterns like the Cup and Handle, which are difficult for retail traders to scan manually. However, the system must navigate significant technical hurdles, including strict KIS API rate limits (15-20 req/s), WebSocket stability issues, and the need for robust "signal echo" prevention to avoid overwhelming users with redundant notifications.

The recommended approach is a phased rollout starting with a reliable data ingestion foundation, followed by a robust indicator engine, and culminating in the proprietary pattern detection logic and notification delivery system. This ensures that the complex analysis is built upon a stable, trustworthy data stream.

## Key Findings

### Technology Stack (from STACK.md)
*   **Analysis Engine**: Python 3.11+ using Pandas, TA-Lib, and SciPy for complex geometric pattern detection.
*   **Data Collector**: Node.js 20+ for managing high-concurrency KIS WebSocket sessions (41 stocks per session).
*   **Infrastructure**: Redis 7+ for Pub/Sub (ticker streams) and state storage (sliding window OHLCV); PostgreSQL 15+ for user data and signal audit logs.
*   **Delivery**: FastAPI for the internal API layer and FCM (Firebase Cloud Messaging) for mobile/web push notifications.

### Feature Landscape (from FEATURES.md)
*   **Table Stakes**: Real-time ticker updates, common indicators (MA, BB, RSI), and basic Buy/Sell push notifications.
*   **Differentiators**: Cup & Handle detection (geometric search), Bollinger Squeeze alerts (volatility prediction), Ichimoku Kinko Hyo (trend context), and human-readable signal explanations.
*   **Anti-Features**: Auto-trading and social features are explicitly deferred to Phase 2+ to minimize regulatory risk and maintain focus on signal accuracy.

### Architecture Patterns (from ARCHITECTURE.md)
*   **Event-Driven Flow**: KIS WS -> Node.js Collector -> Redis Pub/Sub -> Python Indicator Engine -> Redis State -> Pattern Engine -> Signal Dispatcher.
*   **Scalability**: Collector workers scale horizontally to handle KIS session limits (40 stocks/worker).
*   **Performance**: Uses windowed state in Redis Sorted Sets and C-optimized libraries (TA-Lib) for indicator calculations.

### Critical Pitfalls (from PITFALLS.md)
*   **Rate Limiting**: KIS API will ban IPs if requests exceed ~15-20 req/s; requires a central token-bucket limiter.
*   **Warmup Issues**: Indicators calculated with incomplete windows (e.g., at market open) will produce false signals; requires historical backfill or warmup flags.
*   **Signal Echo**: Price oscillations can trigger repetitive notifications; requires cooldown logic and signal state management.

## Implications for Roadmap

### Suggested Phase Structure

1.  **Phase 1: Foundation (Data Ingestion)**
    *   **Rationale**: Analysis is only as good as the data. This phase establishes the pipe from KIS to the internal system.
    *   **Delivers**: KIS Auth, WebSocket Collector, Redis Pub/Sub, and Raw Data Normalization.
    *   **Pitfalls to Avoid**: Rate limit blindness and WebSocket silent death.

2.  **Phase 2: Indicator & State Engine**
    *   **Rationale**: Establishes the mathematical baseline (MA, BB, Ichimoku) used by all signals.
    *   **Delivers**: OHLCV Aggregator, TA-Lib integration, and Redis-based sliding window state.
    *   **Pitfalls to Avoid**: Windowing errors (warmup state management).

3.  **Phase 3: Pattern Detection (The Differentiator)**
    *   **Rationale**: Implements the core unique selling point (Cup and Handle).
    *   **Delivers**: SciPy-based geometric pattern search and multi-indicator signal logic.
    *   **Research Flag**: Likely needs deep-dive research into peak/trough detection algorithms.

4.  **Phase 4: Signal Dispatch & Notification**
    *   **Rationale**: Connects the logic to the end user with high reliability and low noise.
    *   **Delivers**: FCM integration, signal deduplication/cooldown, and "why" explanation engine.
    *   **Pitfalls to Avoid**: Signal echo (redundant alerts).

## Confidence Assessment

| Area | Confidence | Notes |
|------|------------|-------|
| **Stack** | HIGH | Based on industry standards for high-frequency/real-time analysis. |
| **Features** | HIGH | Based on established technical analysis patterns and TradingView parity. |
| **Architecture** | HIGH | Standard event-driven pattern for decoupling ingestion and analysis. |
| **Pitfalls** | HIGH | Specific KIS API limitations are well-documented in the community. |

**Gaps to Address:**
*   Specific mathematical thresholds for the Cup and Handle pattern (need validation against historical Korean market data).
*   Scaling strategy for more than 400 stocks (KIS session limits).

## Sources
*   [Korea Investment & Securities API Official Docs](https://apiportal.koreainvestment.com/)
*   [Technical Analysis Patterns (Investopedia)](https://www.investopedia.com/terms/c/cupandhandle.asp)
*   [Redis Pub/Sub Documentation](https://redis.io/docs/manual/pubsub/)
*   [Event-Driven Architecture for Trading Systems (AWS/Confluent)](https://www.confluent.io/blog/event-driven-trading-system-with-apache-kafka/)
*   [TA-Lib Documentation](https://ta-lib.org/)
