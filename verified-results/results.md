# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T01:49:39.839073+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47246032467
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 63a0c7bd02abf87f03e12c31a7ef8a063e09e494 (atomic ledger/results publication)
**Ledger generation:** 2935 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 958.85 | 68.506 | 65.080 | +1.65% | +0.91% | 0.89x | 2.9 | 2026-12-04T01:49:33.235477+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 2 | XDG/USD | 0.0568517 | 67.788 | 60.249 | +0.91% | +0.22% | 1.64x | 2.3 | 2026-12-04T01:49:33.235477+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SUI/USD | 0.6583 | 62.385 | 62.419 | +1.28% | +0.35% | 0.82x | 3.0 | 2026-12-04T01:49:33.235477+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 4 | CLOUD/USD | 0.0634 | 59.688 | 60.089 | +9.88% | +1.27% | 0.33x | 31.5 | 2026-12-04T01:49:33.235477+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 94/100 | Do nothing | WATCH |
| 5 | ADA/USD | 0.141548 | 59.614 | 56.051 | +0.66% | +0.34% | 1.18x | 7.1 | 2026-12-04T01:49:33.235477+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 6 | DASH/USD | 32.458 | 58.605 | 60.251 | +0.99% | +0.06% | 0.81x | 3.4 | 2026-12-04T01:49:33.235477+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.09727 | 58.595 | 72.894 | +3.51% | -1.55% | 0.34x | 13.4 | 2026-12-04T01:49:33.235477+00:00 | Not calibrated | WEAK 29/100 | EXTREME 86/100 | Do nothing | WATCH |
| 8 | XRP/USD | 0.8557 | 57.012 | 59.943 | +0.71% | -0.27% | 0.84x | 0.1 | 2026-12-04T01:49:33.235477+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | HBAR/USD | 0.0505 | 56.681 | 56.464 | +1.02% | +0.08% | 0.98x | 4.0 | 2026-12-04T01:49:33.235477+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.338e-06 | 56.157 | 58.356 | +0.69% | +0.18% | 0.69x | 3.0 | 2026-12-04T01:49:33.235477+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | FIL/USD | 0.5015 | 55.983 | 40.684 | +0.82% | +0.06% | 4.95x | 6.0 | 2026-12-04T01:49:33.235477+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 12 | LINK/USD | 8.65931 | 55.385 | 58.370 | +0.86% | +0.01% | 0.70x | 5.3 | 2026-12-04T01:49:33.235477+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 72.894 | 0.09727 | -1.55% | 0.34x |
| 2 | ZEC/USD | 65.080 | 958.85 | +0.91% | 0.89x |
| 3 | SUI/USD | 62.419 | 0.6583 | +0.35% | 0.82x |
| 4 | DASH/USD | 60.251 | 32.458 | +0.06% | 0.81x |
| 5 | XDG/USD | 60.249 | 0.0568517 | +0.22% | 1.64x |
| 6 | CLOUD/USD | 60.089 | 0.0634 | +1.27% | 0.33x |
| 7 | XRP/USD | 59.943 | 0.8557 | -0.27% | 0.84x |
| 8 | LINK/USD | 58.370 | 8.65931 | +0.01% | 0.70x |
| 9 | PEPE/USD | 58.356 | 3.338e-06 | +0.18% | 0.69x |
| 10 | HBAR/USD | 56.464 | 0.0505 | +0.08% | 0.98x |
| 11 | ADA/USD | 56.051 | 0.141548 | +0.34% | 1.18x |
| 12 | FIL/USD | 40.684 | 0.5015 | +0.06% | 4.95x |

The baseline ordering is over this same confirmed WATCH pool, not an independent full-market baseline scan.
The separate legacy-inspired scanner publishes its own WATCH signals in a later, read-only GitHub artifact linked by this paper run ID.

**30%+ in 48h probability:** NOT CALIBRATED. The separate signal-confidence index (0–100) expresses current setup strength, NOT odds of a gain. Risk varies by spread, momentum and volume; every candidate remains speculative. The action is a research consideration, not an executed or authorized trade. A more substantial entry requires independently qualified held-out calibration.

## Learning and coverage

| Forward horizon | Evidence status | Verified matured / hits |
|---|---|---|
| 1h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 6h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 24h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 48h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |

- Persisted scans: 2935; predictions: 26897; observations: 1780376.
- Matured sampled outcomes across 1/6/24/48h: 74031; gap abstentions: 28931. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47246032467 · **Generation:** 2935 · **Legacy run:** 47246032467
**Main quote time:** 2026-12-04T01:49:39.839073+00:00 · **Legacy report time:** 2026-12-04T01:50:40.193241+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 958.85 | 68.51 | +0.91% | 0.89x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 2 | XDG/USD ⭐ | 0.0568517 | 67.79 | +0.22% | 1.64x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD | 0.6583 | 62.38 | +0.35% | 0.82x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 4 | CLOUD/USD | 0.0634 | 59.69 | +1.27% | 0.33x | MODERATE 50/100 | EXTREME 94/100 | Do nothing |
| 5 | ADA/USD ⭐ | 0.141548 | 59.61 | +0.34% | 1.18x | STRONG 75/100 | HIGH 62/100 | Watch |
| 6 | DASH/USD | 32.458 | 58.60 | +0.06% | 0.81x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 7 | ALGO/USD | 0.09727 | 58.60 | -1.55% | 0.34x | WEAK 29/100 | EXTREME 86/100 | Do nothing |
| 8 | XRP/USD | 0.8557 | 57.01 | -0.27% | 0.84x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 9 | HBAR/USD | 0.0505 | 56.68 | +0.08% | 0.98x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 10 | PEPE/USD | 3.338e-06 | 56.16 | +0.18% | 0.69x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 11 | FIL/USD | 0.5015 | 55.98 | +0.06% | 4.95x | STRONG 73/100 | HIGH 55/100 | Watch |
| 12 | LINK/USD | 8.65931 | 55.38 | +0.01% | 0.70x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.056848 | 66.68 | +0.52% | 2.05x | 21459 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 2 | TRIA/USD | 0.002577 | 62.48 | +1.86% | 1.49x | 2756 | MODERATE 66/100 | VERY_HIGH 79/100 | Watch |
| 3 | FET/USD | 0.1199 | 58.79 | +0.67% | 10.68x | 4602 | STRONG 79/100 | HIGH 61/100 | Watch |
| 4 | ADA/USD ⭐ | 0.141548 | 53.63 | +0.58% | 1.96x | 19992 | STRONG 82/100 | HIGH 55/100 | Consider small entry |
| 5 | LTC/USD | 40.16 | 52.17 | +0.30% | 1.46x | 21081 | STRONG 71/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XDG/USD, ADA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
