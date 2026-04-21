# ROADMAP

## Phases

- [x] **Phase 1: Foundation & Data Ingestion** - Secure KIS API connection and raw data persistence.
- [ ] **Phase 2: Real-time State & Basic Analysis** - OHLCV aggregation and basic technical indicator engine.
- [ ] **Phase 3: Advanced Pattern Detection** - Complex geometric and volatility pattern recognition (Cup & Handle, etc.).
- [ ] **Phase 4: Signal Intelligence & Filtering** - Multi-indicator confluence and natural language explanation generation.
- [ ] **Phase 5: Real-time Delivery & Reliability** - Low-latency notification delivery with deduplication and cooldown.

## Phase Details

### Phase 1: Foundation & Data Ingestion
**Goal**: Secure and stable real-time data flow from KIS to internal storage.
**Depends on**: Nothing
**Requirements**: CORE-01, CORE-02, CORE-04
**Success Criteria** (what must be TRUE):
  1. System automatically refreshes KIS OAuth tokens before expiry.
  2. WebSocket maintains connection for 24+ hours or recovers within 5 seconds of failure.
  3. Raw trade data is persisted to QuestDB and retrievable via SQL.
**Plans**: 3 plans
- [x] 01-01-PLAN.md — Environment setup and KIS OAuth2 implementation.
- [ ] 01-02-PLAN.md — QuestDB persistence and sharded WebSocket manager.
- [ ] 01-03-PLAN.md — End-to-end integration and verification.

### Phase 2: Real-time State & Basic Analysis
**Goal**: Transform raw ticker data into actionable time-series windows and basic technical indicators.
**Depends on**: Phase 1
**Requirements**: CORE-03, ANALYZE-01
**Success Criteria** (what must be TRUE):
  1. 1-minute OHLCV candles are generated from ticker stream in Redis with <100ms latency.
  2. Basic indicators (MA20, RSI14) are calculated for every new candle.
  3. Python analysis engine can access 200-period windows for any tracked stock.
**Plans**: 3 plans
- [ ] 02-01-PLAN.md — Redis integration for buffering in main ingestion pipeline.
- [ ] 02-02-PLAN.md — Polars-based OHLCV aggregation and technical indicator engine.
- [ ] 02-03-PLAN.md — Analysis worker implementation and end-to-end verification.

### Phase 3: Advanced Pattern Detection
**Goal**: Detection of complex technical signals that differentiate the service.
**Depends on**: Phase 2
**Requirements**: ANALYZE-02, ANALYZE-03, ANALYZE-04
**Success Criteria** (what must be TRUE):
  1. System identifies "Cup and Handle" patterns on historical and live data using geometric analysis.
  2. Bollinger Band "Squeeze" states are correctly flagged during low volatility periods.
  3. Ichimoku Cloud (Kumo) crossovers and breakouts are detected in real-time.
**Plans**: TBD

### Phase 4: Signal Intelligence & Filtering
**Goal**: Refine raw signals into high-confidence recommendations with clear rationale.
**Depends on**: Phase 3
**Requirements**: ANALYZE-05, SIGNAL-02
**Success Criteria** (what must be TRUE):
  1. Signals are generated only when multiple technical criteria (Confluence) are met.
  2. Every signal includes a generated rationale (e.g., "Cup and Handle breakout confirmed by RSI > 60").
  3. System calculates specific Entry, Stop-Loss, and Take-Profit levels for each signal.
**Plans**: TBD

### Phase 5: Real-time Delivery & Reliability
**Goal**: Deliver signals to users without delay while preventing notification fatigue.
**Depends on**: Phase 4
**Requirements**: SIGNAL-01, SIGNAL-03
**Success Criteria** (what must be TRUE):
  1. Signals are published to delivery channels (NATS/Redis) within 50ms of detection.
  2. Duplicate signals for the same stock are blocked within a 30-minute cooldown window.
  3. End-to-end latency from KIS price update to signal delivery is under 500ms.
**Plans**: TBD

## Progress Table

| Phase | Plans Complete | Status | Completed |
|-------|----------------|--------|-----------|
| 1. Foundation & Data Ingestion | 1/3 | In Progress | - |
| 2. Real-time State & Basic Analysis | 0/3 | Not started | - |
| 3. Advanced Pattern Detection | 0/1 | Not started | - |
| 4. Signal Intelligence & Filtering | 0/1 | Not started | - |
| 5. Real-time Delivery & Reliability | 0/1 | Not started | - |
