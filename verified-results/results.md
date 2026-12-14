# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T11:42:27.733574+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49277721634
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 75fa3c92d9f00e2a44244e6495be94fc3cf8e55b (atomic ledger/results publication)
**Ledger generation:** 4103 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00725 | 77.436 | 76.741 | +7.25% | +0.28% | 0.93x | 13.8 | 2026-12-14T11:42:21.000339+00:00 | Not calibrated | MODERATE 64/100 | HIGH 68/100 | Watch | WATCH |
| 2 | TAO/USD | 150.8602 | 58.857 | 54.432 | +1.75% | +1.03% | 0.93x | 9.4 | 2026-12-14T11:42:21.000339+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 3 | HYPE/USD | 61.84 | 57.006 | 58.634 | +0.63% | -0.27% | 0.97x | 1.6 | 2026-12-14T11:42:21.000339+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | TRX/USD | 0.278183 | 53.644 | 40.044 | +0.72% | +0.18% | 2.27x | 0.5 | 2026-12-14T11:42:21.000339+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 5 | MOG/USD | 6.024e-08 | 50.787 | 58.898 | +9.09% | -0.77% | 0.58x | 37.6 | 2026-12-14T11:42:21.000339+00:00 | Not calibrated | WEAK 15/100 | EXTREME 93/100 | Do nothing | WATCH |
| 6 | CC/USD | 0.07195 | 48.227 | 48.559 | +2.60% | +0.10% | 0.92x | 5.6 | 2026-12-14T11:42:21.000339+00:00 | Not calibrated | WEAK 44/100 | HIGH 67/100 | Watch | WATCH |
| 7 | STRK/USD | 0.03984 | 47.892 | 53.626 | +3.72% | -0.15% | 0.50x | 20.1 | 2026-12-14T11:42:21.000339+00:00 | Not calibrated | WEAK 19/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | UNI/USD | 4.0157 | 45.976 | 47.390 | +1.51% | +0.11% | 0.81x | 4.2 | 2026-12-14T11:42:21.000339+00:00 | Not calibrated | WEAK 43/100 | HIGH 62/100 | Watch | WATCH |
| 9 | HBAR/USD | 0.04763 | 45.605 | 37.711 | +0.89% | +0.06% | 1.76x | 2.1 | 2026-12-14T11:42:21.000339+00:00 | Not calibrated | MODERATE 58/100 | HIGH 60/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5587 | 30.529 | 32.846 | +0.43% | +0.25% | 0.64x | 5.4 | 2026-12-14T11:42:21.000339+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 76.741 | 0.00725 | +0.28% | 0.93x |
| 2 | MOG/USD | 58.898 | 6.024e-08 | -0.77% | 0.58x |
| 3 | HYPE/USD | 58.634 | 61.84 | -0.27% | 0.97x |
| 4 | TAO/USD | 54.432 | 150.8602 | +1.03% | 0.93x |
| 5 | STRK/USD | 53.626 | 0.03984 | -0.15% | 0.50x |
| 6 | CC/USD | 48.559 | 0.07195 | +0.10% | 0.92x |
| 7 | UNI/USD | 47.390 | 4.0157 | +0.11% | 0.81x |
| 8 | TRX/USD | 40.044 | 0.278183 | +0.18% | 2.27x |
| 9 | HBAR/USD | 37.711 | 0.04763 | +0.06% | 1.76x |
| 10 | DOT/USD | 32.846 | 0.5587 | +0.25% | 0.64x |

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

- Persisted scans: 4103; predictions: 39410; observations: 2482362.
- Matured sampled outcomes across 1/6/24/48h: 116943; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49277721634 · **Generation:** 4103 · **Legacy run:** 49277721634
**Main quote time:** 2026-12-14T11:42:27.733574+00:00 · **Legacy report time:** 2026-12-14T11:43:23.251592+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00725 | 77.44 | +0.28% | 0.93x | MODERATE 64/100 | HIGH 68/100 | Watch |
| 2 | TAO/USD | 150.8602 | 58.86 | +1.03% | 0.93x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 3 | HYPE/USD | 61.84 | 57.01 | -0.27% | 0.97x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 4 | TRX/USD | 0.278183 | 53.64 | +0.18% | 2.27x | STRONG 72/100 | HIGH 60/100 | Watch |
| 5 | MOG/USD | 6.024e-08 | 50.79 | -0.77% | 0.58x | WEAK 15/100 | EXTREME 93/100 | Do nothing |
| 6 | CC/USD | 0.07195 | 48.23 | +0.10% | 0.92x | WEAK 44/100 | HIGH 67/100 | Watch |
| 7 | STRK/USD | 0.03984 | 47.89 | -0.15% | 0.50x | WEAK 19/100 | EXTREME 88/100 | Do nothing |
| 8 | UNI/USD | 4.0157 | 45.98 | +0.11% | 0.81x | WEAK 43/100 | HIGH 62/100 | Watch |
| 9 | HBAR/USD | 0.04763 | 45.61 | +0.06% | 1.76x | MODERATE 58/100 | HIGH 60/100 | Watch |
| 10 | DOT/USD | 0.5587 | 30.53 | +0.25% | 0.64x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
