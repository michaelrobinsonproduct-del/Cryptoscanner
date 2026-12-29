# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T17:13:23.925390+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52571517419
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 324b13ab91447f88de69d59ab05bffa73f880213 (atomic ledger/results publication)
**Ledger generation:** 5829 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 863.95 | 87.604 | 92.536 | +5.74% | -0.05% | 0.53x | 5.3 | 2026-12-29T17:13:17.156762+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | CAP/USD | 0.104395 | 75.089 | 65.413 | +4.62% | +0.02% | 1.96x | 0.1 | 2026-12-29T17:13:17.156762+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 3 | ZAMA/USD | 0.02999 | 72.550 | 55.035 | +3.63% | +0.50% | 5.36x | 3.3 | 2026-12-29T17:13:17.156762+00:00 | Not calibrated | STRONG 91/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | CC/USD | 0.09331 | 71.932 | 82.243 | +5.43% | -0.96% | 0.45x | 2.1 | 2026-12-29T17:13:17.156762+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.2614 | 66.729 | 69.417 | +2.50% | +0.04% | 0.71x | 6.2 | 2026-12-29T17:13:17.156762+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | STRK/USD | 0.05879 | 64.416 | 78.478 | +7.87% | -0.99% | 0.09x | 20.5 | 2026-12-29T17:13:17.156762+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | ALGO/USD | 0.10996 | 63.886 | 66.396 | +3.14% | -0.34% | 0.92x | 9.1 | 2026-12-29T17:13:17.156762+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ZEREBRO/USD | 0.02244 | 62.428 | 67.015 | +7.42% | -0.57% | 0.83x | 17.8 | 2026-12-29T17:13:17.156762+00:00 | Not calibrated | WEAK 31/100 | EXTREME 86/100 | Do nothing | WATCH |
| 9 | PENGU/USD | 0.00332 | 59.623 | 69.358 | +4.70% | -2.52% | 1.28x | 6.0 | 2026-12-29T17:13:17.156762+00:00 | Not calibrated | WEAK 40/100 | HIGH 65/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.286348 | 52.262 | 41.267 | +0.72% | +0.02% | 2.09x | 2.1 | 2026-12-29T17:13:17.156762+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 11 | LTC/USD | 40.11 | 50.493 | 56.683 | +0.73% | +0.07% | 0.34x | 5.0 | 2026-12-29T17:13:17.156762+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | USELESS/USD | 0.1109 | 45.521 | 34.882 | +0.34% | +0.36% | 1.88x | 19.9 | 2026-12-29T17:13:17.156762+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 92.536 | 863.95 | -0.05% | 0.53x |
| 2 | CC/USD | 82.243 | 0.09331 | -0.96% | 0.45x |
| 3 | STRK/USD | 78.478 | 0.05879 | -0.99% | 0.09x |
| 4 | NEAR/USD | 69.417 | 2.2614 | +0.04% | 0.71x |
| 5 | PENGU/USD | 69.358 | 0.00332 | -2.52% | 1.28x |
| 6 | ZEREBRO/USD | 67.015 | 0.02244 | -0.57% | 0.83x |
| 7 | ALGO/USD | 66.396 | 0.10996 | -0.34% | 0.92x |
| 8 | CAP/USD | 65.413 | 0.104395 | +0.02% | 1.96x |
| 9 | LTC/USD | 56.683 | 40.11 | +0.07% | 0.34x |
| 10 | ZAMA/USD | 55.035 | 0.02999 | +0.50% | 5.36x |
| 11 | TRX/USD | 41.267 | 0.286348 | +0.02% | 2.09x |
| 12 | USELESS/USD | 34.882 | 0.1109 | +0.36% | 1.88x |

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

- Persisted scans: 5829; predictions: 56019; observations: 3520155.
- Matured sampled outcomes across 1/6/24/48h: 170538; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52571517419 · **Generation:** 5829 · **Legacy run:** 52571517419
**Main quote time:** 2026-12-29T17:13:23.925390+00:00 · **Legacy report time:** 2026-12-29T17:14:00.508171+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 863.95 | 87.60 | -0.05% | 0.53x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 2 | CAP/USD | 0.104395 | 75.09 | +0.02% | 1.96x | STRONG 73/100 | HIGH 60/100 | Watch |
| 3 | ZAMA/USD ⭐ | 0.02999 | 72.55 | +0.50% | 5.36x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 4 | CC/USD | 0.09331 | 71.93 | -0.96% | 0.45x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 5 | NEAR/USD | 2.2614 | 66.73 | +0.04% | 0.71x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 6 | STRK/USD | 0.05879 | 64.42 | -0.99% | 0.09x | WEAK 27/100 | EXTREME 88/100 | Do nothing |
| 7 | ALGO/USD | 0.10996 | 63.89 | -0.34% | 0.92x | WEAK 37/100 | HIGH 68/100 | Watch |
| 8 | ZEREBRO/USD | 0.02244 | 62.43 | -0.57% | 0.83x | WEAK 31/100 | EXTREME 86/100 | Do nothing |
| 9 | PENGU/USD | 0.00332 | 59.62 | -2.52% | 1.28x | WEAK 40/100 | HIGH 65/100 | Do nothing |
| 10 | TRX/USD | 0.286348 | 52.26 | +0.02% | 2.09x | STRONG 71/100 | HIGH 55/100 | Watch |
| 11 | LTC/USD | 40.11 | 50.49 | +0.07% | 0.34x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 12 | USELESS/USD | 0.1109 | 45.52 | +0.36% | 1.88x | MODERATE 63/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZAMA/USD ⭐ | 0.02999 | 79.56 | +0.50% | 5.36x | 2087 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | PIEVERSE/USD | 4.9725 | 71.60 | +0.68% | 4.27x | 1444 | STRONG 81/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** ZAMA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
