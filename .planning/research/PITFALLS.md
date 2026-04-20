# Domain Pitfalls: Stock Trading Recommendation

**Domain:** Fintech / Real-time Trading
**Researched:** 2025-05-22

## Critical Pitfalls

Mistakes that cause system failure or significant financial loss (trust loss).

### Pitfall 1: Rate Limit Blindness (KIS API)
**What goes wrong:** Subscribing to 100 stocks at once or hammering the REST API for historical data causes immediate IP bans or account locks.
**Prevention:** Implement a token-bucket or leaky-bucket rate limiter. Queue all KIS requests and process them at exactly 15-20 req/s.
**Detection:** Monitor HTTP 429 status codes and WebSocket "Closed by remote" events.

### Pitfall 2: Windowing Errors in TA
**What goes wrong:** Calculating Moving Averages with incomplete data (e.g., at market open before enough candles exist).
**Prevention:** Flag indicators as "WARMUP" until the window is full. Use historical data backfill on startup to populate the state.
**Detection:** Inconsistent indicator values compared to official charts (e.g., TradingView).

### Pitfall 3: Signal Echo (Redundant Alerts)
**What goes wrong:** Sending 10 push notifications for the same stock as price oscillates across a threshold.
**Prevention:** Implement "Cool-down" periods or "Debounce" logic for signals. A stock that triggers a signal cannot trigger it again for N minutes unless a clear exit/reset occurs.
**Detection:** User complaints about spam.

## Moderate Pitfalls

### Pitfall 4: WebSocket Silent Death
**What goes wrong:** KIS server drops the connection, but the client doesn't notice (stale data).
**Prevention:** Implement strict 30s Heartbeat (PING/PONG). Reset the connection if PONG is missed twice.
**Detection:** Price updates stop coming in for all stocks simultaneously.

### Pitfall 5: Memory Leaks in State Store
**What goes wrong:** Keeping thousands of ticks in RAM without pruning.
**Prevention:** Use Redis `Sorted Sets` with a capped size (e.g., `ZREMRANGEBYRANK`) to ensure only the last N ticks/candles are kept.

## Phase-Specific Warnings

| Phase Topic | Likely Pitfall | Mitigation |
|-------------|---------------|------------|
| **Ingestion** | Session Overflow | Ensure only 41 stocks per WS worker. |
| **Analysis** | Calculation Lag | Use `TA-Lib` (C-optimized) instead of pure Python loops. |
| **Notification** | Latency | Send signals directly from the logic engine, don't wait for DB writes. |

## Sources

- [KIS API Community FAQ](https://apiportal.koreainvestment.com/community/faq)
- [Post-mortem: Low Latency Trading Systems (Medium)](https://medium.com/engineering-trading-systems)
