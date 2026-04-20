# Architecture Patterns: Real-time Trading Analysis

**Domain:** Fintech / Real-time Stock Analysis
**Researched:** 2025-05-22
**Confidence:** HIGH

## Recommended Architecture: Event-Driven Microservices

For a real-time trading recommendation system using the KIS (Korea Investment & Securities) API, a decoupled, event-driven architecture is critical to handle high-throughput market data without losing ticks or delaying analysis.

### Component Boundaries

| Component | Responsibility | Communicates With |
|-----------|---------------|-------------------|
| **KIS Collector** | Manages KIS WebSocket sessions (41 stocks/session), heartbeats, and re-authentication. | KIS API (WS/REST), Redis (Pub/Sub) |
| **Ingestion Pipeline** | Parses KIS raw string data (`|`, `^` delimiters) into JSON and normalizes fields. | KIS Collector, Redis |
| **Indicator Engine** | Aggregates ticks into candles (OHLCV). Calculates MA, Bollinger Bands, and Ichimoku. | Redis (Pub/Sub), Redis (State Store) |
| **Pattern Engine** | Identifies geometric patterns like "Cup and Handle" using historical and real-time indicators. | Redis (State Store), Signal Dispatcher |
| **Signal Dispatcher** | Aggregates multiple indicators into a single "Buy/Sell" signal. Handles deduplication and delivery. | Pattern Engine, Push Service (FCM/Socket.io) |

### Data Flow

1.  **Ingestion**: `KIS WebSocket` → `KIS Collector` (Raw String) → `Ingestion Pipeline` (JSON).
2.  **Buffering**: `Ingestion Pipeline` → `Redis Pub/Sub` (Channel: `ticker:{symbol}`).
3.  **Calculation**: `Indicator Engine` subscribes to `ticker:*` → Aggregates to candles → Calculates Technical Indicators → Updates `Redis State Store`.
4.  **Detection**: `Pattern Engine` scans `Redis State Store` (sliding window) → Identifies "Cup and Handle" or "Squeeze" → Triggers Signal.
5.  **Delivery**: `Signal Dispatcher` → `Postgres` (Log) → `WebSocket/FCM` → `End User UI`.

## Technical Strategies

### 1. Efficient WebSocket Handling
- **Multi-session Management**: KIS limits one session to 41 stocks. The `Collector` should be designed as a worker that can scale horizontally (1 worker per 40 stocks).
- **Throttling**: Subscription requests must be throttled to ~15 requests/sec to avoid KIS rate limits.
- **Auto-reconnect**: Implement exponential backoff for reconnection and use REST API snapshot requests to fill data gaps during downtime.

### 2. High-Performance TA Calculations
- **Windowed State**: Store the last N candles for each stock in Redis (using `Sorted Sets` or `Lists`) to allow fast sliding window calculations.
- **Pre-calculation**: Do not calculate indicators on the UI thread. Use a dedicated `Indicator Engine` (ideally in Python with `TA-Lib` or `Numba` for speed, or Node.js with `technicalindicators` for lower overhead).
- **Delta-updates**: For Moving Averages, use incremental calculation formulas instead of re-calculating the entire window on every tick.

### 3. Cup and Handle Pattern Detection
- **Geometric Search**: Use local extrema (peaks/troughs) detection. 
- **Criteria**:
    - Left rim and Right rim within 5% price difference.
    - Cup depth 15-33% from rims.
    - Handle depth < 50% of cup depth.
    - Breakout above right rim with volume confirmation.

## Suggested Build Order

1.  **Phase 1: Foundation (Data Ingestion)**
    - KIS REST API Auth & WebSocket Collector.
    - Redis Pub/Sub integration.
    - Basic OHLCV candle aggregator.

2.  **Phase 2: Core Analysis (Indicators)**
    - MA, Bollinger Bands, and Ichimoku implementation.
    - Redis State Store for windowed data.
    - Real-time indicator dashboard (Internal).

3.  **Phase 3: Pattern & Logic (Signal Engine)**
    - Cup and Handle detection algorithm.
    - Multi-indicator signal logic (e.g., MA Cross + Bollinger Squeeze).
    - Signal Dispatcher with deduplication.

4.  **Phase 4: User Experience (Notification)**
    - Push notification service (FCM).
    - Client-side WebSocket integration for live signals.

## Sources

- [KIS Open Trading API Official Docs](https://apiportal.koreainvestment.com/)
- [Real-time Pattern Detection Algorithms (Medium/GitHub)](https://medium.com/trading-technical-analysis)
- [Event-Driven Architecture for Trading Systems (AWS/Confluent)](https://www.confluent.io/blog/event-driven-trading-system-with-apache-kafka/)
