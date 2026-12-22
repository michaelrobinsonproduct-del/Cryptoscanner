# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T02:07:40.339391+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50950478781
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2ad2f9f55f73751b3f640980d70e953367f73b2f (atomic ledger/results publication)
**Ledger generation:** 4956 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.1547 | 84.560 | 82.778 | +4.75% | +1.43% | 0.47x | 11.0 | 2026-12-22T02:07:34.115004+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | LTC/USD | 41.92 | 71.579 | 56.699 | +0.62% | -0.02% | 4.35x | 2.4 | 2026-12-22T02:07:34.115004+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09666 | 70.518 | 53.340 | +0.28% | +0.44% | 8.12x | 7.2 | 2026-12-22T02:07:34.115004+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | BCH/USD | 180 | 53.898 | 45.124 | +2.01% | -1.25% | 5.56x | 11.1 | 2026-12-22T02:07:34.115004+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | FET/USD | 0.0801 | 46.026 | 32.270 | +1.39% | -0.25% | 9.18x | 24.9 | 2026-12-22T02:07:34.115004+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 6 | INJ/USD | 4.923 | 43.768 | 34.649 | +0.37% | +0.35% | 1.74x | 6.1 | 2026-12-22T02:07:34.115004+00:00 | Not calibrated | MODERATE 67/100 | HIGH 60/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.002601 | 34.113 | 31.713 | +0.42% | -0.04% | 1.26x | 7.7 | 2026-12-22T02:07:34.115004+00:00 | Not calibrated | WEAK 27/100 | HIGH 66/100 | Do nothing | WATCH |
| 8 | GEN/USD | 0.03399 | 32.756 | 62.151 | +11.15% | -6.04% | 0.56x | 38.2 | 2026-12-22T02:07:34.115004+00:00 | Not calibrated | WEAK 6/100 | EXTREME 97/100 | Do nothing | WATCH |
| 9 | ZBCN/USD | 0.001411 | 19.240 | 29.131 | +0.28% | -0.28% | 0.15x | 7.1 | 2026-12-22T02:07:34.115004+00:00 | Not calibrated | WEAK 15/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 82.778 | 0.1547 | +1.43% | 0.47x |
| 2 | GEN/USD | 62.151 | 0.03399 | -6.04% | 0.56x |
| 3 | LTC/USD | 56.699 | 41.92 | -0.02% | 4.35x |
| 4 | ALGO/USD | 53.340 | 0.09666 | +0.44% | 8.12x |
| 5 | BCH/USD | 45.124 | 180 | -1.25% | 5.56x |
| 6 | INJ/USD | 34.649 | 4.923 | +0.35% | 1.74x |
| 7 | FET/USD | 32.270 | 0.0801 | -0.25% | 9.18x |
| 8 | PUMP/USD | 31.713 | 0.002601 | -0.04% | 1.26x |
| 9 | ZBCN/USD | 29.131 | 0.001411 | -0.28% | 0.15x |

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

- Persisted scans: 4956; predictions: 48190; observations: 2994540.
- Matured sampled outcomes across 1/6/24/48h: 141759; gap abstentions: 48552. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50950478781 · **Generation:** 4956 · **Legacy run:** 50950478781
**Main quote time:** 2026-12-22T02:07:40.339391+00:00 · **Legacy report time:** 2026-12-22T02:08:20.514089+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD | 0.1547 | 84.56 | +1.43% | 0.47x | MODERATE 67/100 | VERY_HIGH 76/100 | Watch |
| 2 | LTC/USD | 41.92 | 71.58 | -0.02% | 4.35x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.09666 | 70.52 | +0.44% | 8.12x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | BCH/USD | 180 | 53.90 | -1.25% | 5.56x | MODERATE 52/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | FET/USD | 0.0801 | 46.03 | -0.25% | 9.18x | WEAK 43/100 | VERY_HIGH 78/100 | Watch |
| 6 | INJ/USD ⭐ | 4.923 | 43.77 | +0.35% | 1.74x | STRONG 77/100 | HIGH 60/100 | Consider small entry |
| 7 | PUMP/USD | 0.002601 | 34.11 | -0.04% | 1.26x | WEAK 27/100 | HIGH 66/100 | Do nothing |
| 8 | GEN/USD | 0.03399 | 32.76 | -6.04% | 0.56x | WEAK 6/100 | EXTREME 97/100 | Do nothing |
| 9 | ZBCN/USD | 0.001411 | 19.24 | -0.28% | 0.15x | WEAK 15/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09656 | 53.07 | +0.44% | 8.12x | 9906 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 2 | INJ/USD ⭐ | 4.923 | 33.48 | +0.35% | 1.74x | 2983 | STRONG 72/100 | HIGH 60/100 | Watch |
| 3 | DGAI/USD | 0.70585 | 32.35 | +0.06% | 1.03x | 41801 | WEAK 26/100 | VERY_HIGH 84/100 | Do nothing |

**Same-run overlap:** ALGO/USD, INJ/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
