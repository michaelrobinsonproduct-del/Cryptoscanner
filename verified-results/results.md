# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T13:59:47.337373+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49812977105
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 71c5c43144d0439b212dea57cb9a82f841f6c843 (atomic ledger/results publication)
**Ledger generation:** 4388 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SENT/USD | 0.02415 | 99.428 | 72.380 | +6.50% | +2.41% | 50.31x | 6.6 | 2026-12-16T13:59:38.579537+00:00 | Not calibrated | STRONG 100/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 149.34 | 70.605 | 76.325 | +3.41% | -0.61% | 0.73x | 5.1 | 2026-12-16T13:59:38.579537+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | AVAX/USD | 5.601 | 68.892 | 54.249 | +2.02% | -0.07% | 36.42x | 1.8 | 2026-12-16T13:59:38.579537+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 55.01 | 68.375 | 56.517 | +0.35% | +0.04% | 2.17x | 1.8 | 2026-12-16T13:59:38.579537+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.8169 | 68.341 | 68.277 | +7.77% | +0.40% | 0.81x | 23.3 | 2026-12-16T13:59:38.579537+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | VVV/USD | 23.721 | 67.686 | 70.322 | +3.05% | -0.07% | 0.77x | 5.9 | 2026-12-16T13:59:38.579537+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 7 | TRX/USD | 0.281084 | 60.682 | 45.798 | +0.84% | -0.02% | 3.27x | 0.3 | 2026-12-16T13:59:38.579537+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.599e-06 | 60.656 | 69.688 | +4.11% | -0.11% | 0.15x | 5.6 | 2026-12-16T13:59:38.579537+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ENA/USD | 0.0998 | 55.095 | 63.942 | +3.53% | -0.20% | 0.22x | 10.0 | 2026-12-16T13:59:38.579537+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | LTC/USD | 40.93 | 54.430 | 59.294 | +0.79% | +0.29% | 0.37x | 2.4 | 2026-12-16T13:59:38.579537+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ZBCN/USD | 0.001522 | 54.056 | 62.441 | +9.18% | -0.26% | 0.29x | 32.9 | 2026-12-16T13:59:38.579537+00:00 | Not calibrated | WEAK 22/100 | EXTREME 93/100 | Do nothing | WATCH |
| 12 | INJ/USD | 4.761 | 45.277 | 44.514 | +1.82% | +0.34% | 0.91x | 6.3 | 2026-12-16T13:59:38.579537+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 76.325 | 149.34 | -0.61% | 0.73x |
| 2 | SENT/USD | 72.380 | 0.02415 | +2.41% | 50.31x |
| 3 | VVV/USD | 70.322 | 23.721 | -0.07% | 0.77x |
| 4 | PEPE/USD | 69.688 | 3.599e-06 | -0.11% | 0.15x |
| 5 | TRUMP/USD | 68.277 | 0.8169 | +0.40% | 0.81x |
| 6 | ENA/USD | 63.942 | 0.0998 | -0.20% | 0.22x |
| 7 | ZBCN/USD | 62.441 | 0.001522 | -0.26% | 0.29x |
| 8 | LTC/USD | 59.294 | 40.93 | +0.29% | 0.37x |
| 9 | SOL/USD | 56.517 | 55.01 | +0.04% | 2.17x |
| 10 | AVAX/USD | 54.249 | 5.601 | -0.07% | 36.42x |
| 11 | TRX/USD | 45.798 | 0.281084 | -0.02% | 3.27x |
| 12 | INJ/USD | 44.514 | 4.761 | +0.34% | 0.91x |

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

- Persisted scans: 4388; predictions: 42550; observations: 2652841.
- Matured sampled outcomes across 1/6/24/48h: 125057; gap abstentions: 39884. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49812977105 · **Generation:** 4388 · **Legacy run:** 49812977105
**Main quote time:** 2026-12-16T13:59:47.337373+00:00 · **Legacy report time:** 2026-12-16T14:00:19.871179+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.02415 | 99.43 | +2.41% | 50.31x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | TAO/USD | 149.34 | 70.60 | -0.61% | 0.73x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 3 | AVAX/USD | 5.601 | 68.89 | -0.07% | 36.42x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD | 55.01 | 68.38 | +0.04% | 2.17x | STRONG 79/100 | HIGH 55/100 | Watch |
| 5 | TRUMP/USD ⭐ | 0.8169 | 68.34 | +0.40% | 0.81x | MODERATE 64/100 | VERY_HIGH 79/100 | Watch |
| 6 | VVV/USD ⭐ | 23.721 | 67.69 | -0.07% | 0.77x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 7 | TRX/USD | 0.281084 | 60.68 | -0.02% | 3.27x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 8 | PEPE/USD | 3.599e-06 | 60.66 | -0.11% | 0.15x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 9 | ENA/USD | 0.0998 | 55.09 | -0.20% | 0.22x | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | LTC/USD | 40.93 | 54.43 | +0.29% | 0.37x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 11 | ZBCN/USD | 0.001522 | 54.06 | -0.26% | 0.29x | WEAK 22/100 | EXTREME 93/100 | Do nothing |
| 12 | INJ/USD | 4.761 | 45.28 | +0.34% | 0.91x | MODERATE 53/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.8162 | 79.86 | +0.99% | 1.91x | 5700 | STRONG 95/100 | HIGH 60/100 | Consider small entry |
| 2 | SENT/USD ⭐ | 0.023941 | 76.80 | +2.03% | 31.67x | 1716 | STRONG 93/100 | VERY_HIGH 79/100 | Watch |
| 3 | VVV/USD ⭐ | 23.663 | 72.79 | +0.45% | 1.67x | 11626 | STRONG 86/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** SENT/USD, TRUMP/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
