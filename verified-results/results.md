# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T21:20:34.934928+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51668171532
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 19e93ae737495332d4a81801c34c032714e038c5 (atomic ledger/results publication)
**Ledger generation:** 5312 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 756.31 | 109.994 | 96.398 | +6.26% | -0.28% | 6.19x | 4.9 | 2026-12-24T21:20:27.108877+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 48445.6 | 90.909 | 76.449 | +3.07% | -0.11% | 2.58x | 0.0 | 2026-12-24T21:20:27.108877+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XRP/USD | 0.79739 | 89.560 | 75.024 | +2.99% | -0.09% | 2.87x | 1.8 | 2026-12-24T21:20:27.108877+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 4 | VVV/USD | 33.424 | 79.796 | 73.202 | +3.16% | -0.46% | 1.89x | 5.7 | 2026-12-24T21:20:27.108877+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XLM/USD | 0.117984 | 77.677 | 64.169 | +2.41% | -0.30% | 2.94x | 3.7 | 2026-12-24T21:20:27.108877+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 6 | HYPE/USD | 68.91 | 75.769 | 62.288 | +1.14% | -0.30% | 4.56x | 1.5 | 2026-12-24T21:20:27.108877+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 7 | BMT/USD | 0.01616 | 74.612 | 66.929 | +10.61% | -1.46% | 9.23x | 18.7 | 2026-12-24T21:20:27.108877+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 8 | PUMP/USD | 0.003015 | 73.629 | 82.383 | +7.99% | -0.46% | 0.36x | 10.0 | 2026-12-24T21:20:27.108877+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | BABY/USD | 0.005086 | 71.754 | 71.527 | +9.61% | -0.02% | 1.03x | 11.8 | 2026-12-24T21:20:27.108877+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 10 | MON/USD | 0.00885 | 69.763 | 69.968 | +5.86% | +0.34% | 0.81x | 11.3 | 2026-12-24T21:20:27.108877+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | GBP/USD | 1.27879 | 63.124 | 56.990 | +0.31% | +0.01% | 1.61x | 0.4 | 2026-12-24T21:20:27.108877+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 12 | SOL/USD | 60.12 | 61.268 | 64.695 | +1.62% | -0.20% | 0.76x | 3.3 | 2026-12-24T21:20:27.108877+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 96.398 | 756.31 | -0.28% | 6.19x |
| 2 | PUMP/USD | 82.383 | 0.003015 | -0.46% | 0.36x |
| 3 | XBT/USD | 76.449 | 48445.6 | -0.11% | 2.58x |
| 4 | XRP/USD | 75.024 | 0.79739 | -0.09% | 2.87x |
| 5 | VVV/USD | 73.202 | 33.424 | -0.46% | 1.89x |
| 6 | BABY/USD | 71.527 | 0.005086 | -0.02% | 1.03x |
| 7 | MON/USD | 69.968 | 0.00885 | +0.34% | 0.81x |
| 8 | BMT/USD | 66.929 | 0.01616 | -1.46% | 9.23x |
| 9 | SOL/USD | 64.695 | 60.12 | -0.20% | 0.76x |
| 10 | XLM/USD | 64.169 | 0.117984 | -0.30% | 2.94x |
| 11 | HYPE/USD | 62.288 | 68.91 | -0.30% | 4.56x |
| 12 | GBP/USD | 56.990 | 1.27879 | +0.01% | 1.61x |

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

- Persisted scans: 5312; predictions: 51486; observations: 3207948.
- Matured sampled outcomes across 1/6/24/48h: 152684; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1128 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51668171532 · **Generation:** 5312 · **Legacy run:** 51668171532
**Main quote time:** 2026-12-24T21:20:34.934928+00:00 · **Legacy report time:** 2026-12-24T21:20:57.845743+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 756.31 | 109.99 | -0.28% | 6.19x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD | 48445.6 | 90.91 | -0.11% | 2.58x | STRONG 75/100 | HIGH 61/100 | Watch |
| 3 | XRP/USD | 0.79739 | 89.56 | -0.09% | 2.87x | STRONG 75/100 | HIGH 61/100 | Watch |
| 4 | VVV/USD | 33.424 | 79.80 | -0.46% | 1.89x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 5 | XLM/USD | 0.117984 | 77.68 | -0.30% | 2.94x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 6 | HYPE/USD | 68.91 | 75.77 | -0.30% | 4.56x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 7 | BMT/USD | 0.01616 | 74.61 | -1.46% | 9.23x | MODERATE 62/100 | VERY_HIGH 83/100 | Do nothing |
| 8 | PUMP/USD | 0.003015 | 73.63 | -0.46% | 0.36x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 9 | BABY/USD | 0.005086 | 71.75 | -0.02% | 1.03x | WEAK 41/100 | VERY_HIGH 79/100 | Watch |
| 10 | MON/USD | 0.00885 | 69.76 | +0.34% | 0.81x | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |
| 11 | GBP/USD | 1.27879 | 63.12 | +0.01% | 1.61x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 12 | SOL/USD | 60.12 | 61.27 | -0.20% | 0.76x | WEAK 36/100 | HIGH 68/100 | Watch |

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
