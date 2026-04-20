# REQUIREMENTS

## v1 Requirements (GreedMind MVP)

### [CORE] Core Infrastructure
- [x] **CORE-01**: 한국투자증권 Open Trading API (KIS) OAuth2 인증 및 토큰 관리 시스템 구축
- [ ] **CORE-02**: 실시간 시세 수집을 위한 웹소켓(WebSocket) 매니저 구현 (자동 재연결 및 하트비트 포함)
- [ ] **CORE-03**: Redis 기반 실시간 데이터 버퍼링 및 OHLCV 데이터 애그리게이션 시스템 구축
- [ ] **CORE-04**: QuestDB를 활용한 고성능 시계열 데이터 저장소 구축 (백테스팅 및 분석용)

### [ANALYZE] Technical Analysis Engine
- [ ] **ANALYZE-01**: Polars 기반 고성능 기술적 지표 계산 엔진 구현 (이동평균선, RSI 등 기본 지표)
- [ ] **ANALYZE-02**: 컵 앤 핸들(Cup and Handle) 패턴 자동 감지 알고리즘 구현 (U자형 바닥 및 핸들 조정 분석)
- [ ] **ANALYZE-03**: 볼린저 밴드 스퀴즈(Bollinger Band Squeeze) 및 변동성 돌파 신호 구현
- [ ] **ANALYZE-04**: 일목균형표(Ichimoku Cloud) 계산 및 구름대 돌파/지지 신호 구현
- [ ] **ANALYZE-05**: 다중 지표 합치(Confluence) 분석을 통한 매수/매도 신호 필터링 엔진

### [SIGNAL] Notification & Delivery
- [ ] **SIGNAL-01**: 탐지된 매매 신호의 실시간 푸시 알림 시스템 구축 (NATS 또는 Redis Pub/Sub 활용)
- [ ] **SIGNAL-02**: 신호 발생 사유(기술적 근거) 및 추천 가격대(진입/손절/목표가) 생성 로직 구현
- [ ] **SIGNAL-03**: 알림 피로도 방지를 위한 동일 종목 신호 중복 제거 및 간격 제한 로직

## v2 Requirements (Deferred)
- [ ] **EXT-01**: 자동 매매 실행 엔진 (KIS 주문 API 연동)
- [ ] **EXT-02**: 사용자 맞춤형 알림 필터링 및 대시보드 웹 UI
- [ ] **EXT-03**: 멀티 계정 지원 및 분산 데이터 수집 노드 확장

## Out of Scope
- **직접 투자 자문**: 법적 규제 준수를 위해 분석 정보만 제공하며 직접적인 자문 서비스는 배제
- **해외 주식 지원**: v1에서는 KOSPI/KOSDAQ 종목에 집중

## Traceability

| Requirement | Phase | Status |
|-------------|-------|--------|
| CORE-01 | Phase 1 | Complete |
| CORE-02 | Phase 1 | Pending |
| CORE-03 | Phase 2 | Pending |
| CORE-04 | Phase 1 | Pending |
| ANALYZE-01 | Phase 2 | Pending |
| ANALYZE-02 | Phase 3 | Pending |
| ANALYZE-03 | Phase 3 | Pending |
| ANALYZE-04 | Phase 3 | Pending |
| ANALYZE-05 | Phase 4 | Pending |
| SIGNAL-01 | Phase 5 | Pending |
| SIGNAL-02 | Phase 4 | Pending |
| SIGNAL-03 | Phase 5 | Pending |

---
*Last updated: 2026-04-20 after initialization*
