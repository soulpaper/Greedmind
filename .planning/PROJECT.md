# GreedMind

## What This Is

한국투자증권 Open Trading API를 활용하여 실시간으로 주식 매수 및 매도 추천을 제공하는 서비스입니다. 컵 앤 핸들 패턴, 이동평균선 정배열, 볼린저 밴드 스퀴즈, 일목균형표 등 다양한 기술적 지표를 종합적으로 분석하여 사용자에게 실시간 투자 신호를 전달합니다.

## Core Value

한국투자증권 API와 연동된 정교한 기술적 분석을 통해 신뢰도 높은 실시간 매매 신호를 제공함으로써 사용자의 투자 의사결정을 돕는 것입니다.

## Requirements

### Validated

(None yet ??ship to validate)

### Active

- [ ] 한국투자증권 Open Trading API 연동 및 실시간 시세 데이터 수집
- [ ] 컵 앤 핸들(Cup and Handle) 패턴 분석 엔진 구현
- [ ] 이동평균선(MA) 정배열 및 기술적 분석 알고리즘 구현
- [ ] 볼린저 밴드 스퀴즈(Bollinger Band Squeeze) 분석 구현
- [ ] 일목균형표 계산 및 신호 분석 엔진 구현
- [ ] 실시간 매수/매도 추천 알림 시스템 구축

### Out of Scope

- [직접 주문 체결] ??초기 단계에서는 추천 신호 제공에 집중하며, 자동 매매 기능은 안정성 확보 후 고려
- [해외 주식 분석] ??국내 주식(한국투자증권 API 기반)에 집중

## Context

- 한국투자증권 Open Trading API (https://github.com/koreainvestment/open-trading-api) 활용
- 실시간 데이터 처리를 위한 고성능 분석 엔진 필요
- 기술적 지표의 복합적인 활용을 통한 신호 정확도 향상

## Constraints

- **API**: 한국투자증권 Open Trading API의 속도 제한 및 사용 규정 준수
- **Performance**: 실시간 분석을 위한 지연 시간 최소화
- **Accuracy**: 기술적 분석 지표의 정확한 계산 및 검증

## Key Decisions

| Decision | Rationale | Outcome |
|----------|-----------|---------|
| 한국투자증권 API 선정 | 국내 주식 거래를 위한 표준화된 공식 API 제공 | ??Pending |

## Evolution

This document evolves at phase transitions and milestone boundaries.

**After each phase transition** (via `/gsd-transition`):
1. Requirements invalidated? ??Move to Out of Scope with reason
2. Requirements validated? ??Move to Validated with phase reference
3. New requirements emerged? ??Add to Active
4. Decisions to log? ??Add to Key Decisions
5. "What This Is" still accurate? ??Update if drifted

**After each milestone** (via `/gsd-complete-milestone`):
1. Full review of all sections
2. Core Value check ??still the right priority?
3. Audit Out of Scope ??reasons still valid?
4. Update Context with current state

---
*Last updated: 2026-04-20 after initialization*
