# ROADMAP

## Phases

- [x] **Phase 1: Foundation & Data Ingestion** - Secure KIS API connection and raw data persistence.
- [x] **Phase 2: Real-time State & Basic Analysis** - OHLCV aggregation and basic technical indicator engine.
- [ ] **Phase 3: Advanced Pattern Detection** - Complex geometric and volatility pattern recognition (Cup & Handle, etc.).
- [ ] **Phase 4: Signal Intelligence & Filtering** - Multi-indicator confluence and natural language explanation generation.
- [ ] **Phase 5: Real-time Delivery & Reliability** - Low-latency notification delivery with deduplication and cooldown.

## Phase Details

### Phase 1: Foundation & Data Ingestion
**Goal**: Secure and stable real-time data flow from KIS to internal storage.
...
- [x] 01-01-PLAN.md — Environment setup and KIS OAuth2 implementation.
- [x] 01-02-PLAN.md — QuestDB persistence and sharded WebSocket manager.
- [x] 01-03-PLAN.md — End-to-end integration and verification.

### Phase 2: Real-time State & Basic Analysis
**Goal**: Transform raw ticker data into actionable time-series windows and basic technical indicators.
**Depends on**: Phase 1
**Requirements**: CORE-03, ANALYZE-01
**Success Criteria** (what must be TRUE):
  1. 1-minute OHLCV candles are generated from ticker stream in Redis with <100ms latency.
  2. Basic indicators (MA20, RSI14) are calculated for every new candle.
  3. Python analysis engine can access 200-period windows for any tracked stock.
**Plans**: 3 plans
- [x] 02-01-PLAN.md — Redis integration for buffering in main ingestion pipeline.
- [x] 02-02-PLAN.md — Polars-based OHLCV aggregation and technical indicator engine.
- [x] 02-03-PLAN.md — Analysis worker implementation and end-to-end verification.

### Phase 3: Advanced Pattern Detection
...

## Progress Table

| Phase | Plans Complete | Status | Completed |
|-------|----------------|--------|-----------|
| 1. Foundation & Data Ingestion | 3/3 | Completed | 2026-04-21 |
| 2. Real-time State & Basic Analysis | 3/3 | Completed | 2026-04-21 |
| 3. Advanced Pattern Detection | 0/1 | Not started | - |
| 4. Signal Intelligence & Filtering | 0/1 | Not started | - |
| 5. Real-time Delivery & Reliability | 0/1 | Not started | - |
