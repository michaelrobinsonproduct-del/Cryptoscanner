# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T14:38:11.670992+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52542581751
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 16adb3004549548ca8411b67f5a8ba827905b797 (atomic ledger/results publication)
**Ledger generation:** 5814 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PENGU/USD | 0.003468 | 98.347 | 75.783 | +9.37% | +2.62% | 1.95x | 11.5 | 2026-12-29T14:38:02.464118+00:00 | Not calibrated | STRONG 89/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 838.91 | 94.701 | 65.750 | +2.68% | +2.79% | 53.88x | 16.0 | 2026-12-29T14:38:02.464118+00:00 | Not calibrated | STRONG 97/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | CC/USD | 0.09411 | 93.087 | 89.285 | +6.34% | +0.54% | 1.11x | 2.1 | 2026-12-29T14:38:02.464118+00:00 | Not calibrated | STRONG 82/100 | HIGH 62/100 | Watch | WATCH |
| 4 | STRK/USD | 0.05774 | 75.518 | 73.501 | +5.95% | +1.90% | 0.25x | 19.0 | 2026-12-29T14:38:02.464118+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | LTC/USD | 40.05 | 68.999 | 55.290 | +0.58% | +1.01% | 1.87x | 7.5 | 2026-12-29T14:38:02.464118+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.2349 | 61.041 | 61.191 | +1.30% | +1.05% | 0.46x | 5.8 | 2026-12-29T14:38:02.464118+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | TRX/USD | 0.286426 | 56.397 | 41.044 | +0.75% | +0.07% | 3.30x | 3.1 | 2026-12-29T14:38:02.464118+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.769e-06 | 54.670 | 35.272 | +0.40% | +0.88% | 4.41x | 8.0 | 2026-12-29T14:38:02.464118+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 9 | VVV/USD | 37.551 | 52.332 | 61.858 | +2.27% | -1.37% | 0.73x | 18.1 | 2026-12-29T14:38:02.464118+00:00 | Not calibrated | WEAK 26/100 | EXTREME 86/100 | Do nothing | WATCH |
| 10 | AKT/USD | 0.3497 | 42.637 | 24.920 | +0.34% | +0.54% | 24.00x | 17.2 | 2026-12-29T14:38:02.464118+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | ICP/USD | 1.418 | 41.722 | 34.355 | +0.71% | +1.57% | 0.95x | 7.1 | 2026-12-29T14:38:02.464118+00:00 | Not calibrated | MODERATE 51/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 89.285 | 0.09411 | +0.54% | 1.11x |
| 2 | PENGU/USD | 75.783 | 0.003468 | +2.62% | 1.95x |
| 3 | STRK/USD | 73.501 | 0.05774 | +1.90% | 0.25x |
| 4 | ZEC/USD | 65.750 | 838.91 | +2.79% | 53.88x |
| 5 | VVV/USD | 61.858 | 37.551 | -1.37% | 0.73x |
| 6 | NEAR/USD | 61.191 | 2.2349 | +1.05% | 0.46x |
| 7 | LTC/USD | 55.290 | 40.05 | +1.01% | 1.87x |
| 8 | TRX/USD | 41.044 | 0.286426 | +0.07% | 3.30x |
| 9 | PEPE/USD | 35.272 | 3.769e-06 | +0.88% | 4.41x |
| 10 | ICP/USD | 34.355 | 1.418 | +1.57% | 0.95x |
| 11 | AKT/USD | 24.920 | 0.3497 | +0.54% | 24.00x |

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

- Persisted scans: 5814; predictions: 55843; observations: 3511085.
- Matured sampled outcomes across 1/6/24/48h: 169968; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52542581751 · **Generation:** 5814 · **Legacy run:** 52542581751
**Main quote time:** 2026-12-29T14:38:11.670992+00:00 · **Legacy report time:** 2026-12-29T14:38:43.356640+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD ⭐ | 0.003468 | 98.35 | +2.62% | 1.95x | STRONG 99/100 | HIGH 66/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 838.91 | 94.70 | +2.79% | 53.88x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.09411 | 93.09 | +0.54% | 1.11x | STRONG 92/100 | HIGH 62/100 | Watch |
| 4 | STRK/USD | 0.05774 | 75.52 | +1.90% | 0.25x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 5 | LTC/USD | 40.05 | 69.00 | +1.01% | 1.87x | STRONG 79/100 | HIGH 55/100 | Watch |
| 6 | NEAR/USD | 2.2349 | 61.04 | +1.05% | 0.46x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 7 | TRX/USD | 0.286426 | 56.40 | +0.07% | 3.30x | STRONG 73/100 | HIGH 55/100 | Watch |
| 8 | PEPE/USD | 3.769e-06 | 54.67 | +0.88% | 4.41x | STRONG 82/100 | HIGH 60/100 | Watch |
| 9 | VVV/USD | 37.551 | 52.33 | -1.37% | 0.73x | WEAK 26/100 | EXTREME 86/100 | Do nothing |
| 10 | AKT/USD | 0.3497 | 42.64 | +0.54% | 24.00x | STRONG 71/100 | VERY_HIGH 73/100 | Watch |
| 11 | ICP/USD | 1.418 | 41.72 | +1.57% | 0.95x | MODERATE 51/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09409 | 94.50 | +0.54% | 1.11x | 13527 | STRONG 92/100 | HIGH 62/100 | Watch |
| 2 | PENGU/USD ⭐ | 0.003473 | 85.59 | +2.62% | 1.95x | 4611 | STRONG 93/100 | HIGH 66/100 | Consider small entry |
| 3 | ZEC/USD ⭐ | 837.84 | 83.56 | +2.79% | 53.88x | 25326 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | CAP/USD | 0.104494 | 77.37 | +0.82% | 1.47x | 6337 | STRONG 79/100 | HIGH 66/100 | Watch |

**Same-run overlap:** PENGU/USD, ZEC/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
