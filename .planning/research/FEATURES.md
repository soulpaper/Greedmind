# Feature Landscape: GreedMind

**Domain:** Stock Recommendation Service
**Researched:** 2025-05-22

## Table Stakes

Features users expect in a trading recommendation app.

| Feature | Why Expected | Complexity | Notes |
|---------|--------------|------------|-------|
| **Real-time Ticker** | Basic price updates are essential for trust. | Low | KIS WS provides this. |
| **Common Indicators** | MA, Bollinger, RSI are standard for any TA app. | Medium | Requires windowed calculations. |
| **Buy/Sell Signals** | The core value proposition of the product. | High | Requires logic engine. |
| **Push Notifications** | Users can't watch the screen 24/7. | Medium | FCM/WebPush. |

## Differentiators

Features that set GreedMind apart.

| Feature | Value Proposition | Complexity | Notes |
|---------|-------------------|------------|-------|
| **Cup & Handle Detection** | A complex geometric pattern that is hard to scan manually. | High | Requires local extrema analysis. |
| **Bollinger Squeeze Alert** | Predicts high-volatility breakouts before they happen. | Medium | Based on bandwidth and standard deviation. |
| **Ichimoku Kinko Hyo** | Provides a comprehensive "at-a-glance" trend view. | Medium | Multi-line indicator. |
| **Signal Explanation** | Tells the user *why* a signal was generated (e.g., "Cup & Handle + MA Cross"). | Medium | Logic tracing. |

## Anti-Features

Features to explicitly NOT build (in Phase 1).

| Anti-Feature | Why Avoid | What to Do Instead |
|--------------|-----------|-------------------|
| **Auto-Trading** | High risk, regulatory hurdles, requires complex order management. | Provide clear "Buy" signals for manual execution. |
| **Social Trading** | Distracts from the core analysis focus. | Focus on signal accuracy first. |
| **Portfolio Management** | High overlap with broker apps. | Stick to "Alpha" generation (signals). |

## Feature Dependencies

```
KIS WS Integration -> OHLCV Aggregator -> Indicator Engine (MA/BB) -> Pattern Engine (Cup & Handle) -> Signal Dispatcher
```

## MVP Recommendation

Prioritize:
1. **Reliable Real-time Ingestion**: Without stable data, no signal is trustworthy.
2. **Indicator Suite**: MA (Trend), Bollinger (Volatility), Ichimoku (Context).
3. **Cup and Handle Detection**: The primary differentiator.
4. **Basic Notification**: Direct signal to user.

Defer:
- Detailed Charting: Let the broker app handle the visuals for now.
- Multi-broker support: Stick to KIS API for the MVP.

## Sources

- [Technical Analysis Patterns (Investopedia)](https://www.investopedia.com/terms/c/cupandhandle.asp)
- [TradingView Feature Set Analysis](https://www.tradingview.com/features/)
