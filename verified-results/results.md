# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T19:17:16.975820+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52594014453
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f6eac94786e79834e6ea35c01bb3c6de0eeafad1 (atomic ledger/results publication)
**Ledger generation:** 5841 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.1138 | 95.204 | 94.725 | +6.74% | +0.73% | 0.68x | 10.5 | 2026-12-29T19:17:09.628264+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | ZRX/USD | 0.06599 | 78.366 | 66.335 | +8.80% | +0.21% | 2.10x | 22.7 | 2026-12-29T19:17:09.628264+00:00 | Not calibrated | STRONG 84/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | ZEC/USD | 846.62 | 73.096 | 77.572 | +3.62% | -0.19% | 0.65x | 5.6 | 2026-12-29T19:17:09.628264+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | STRK/USD | 0.05979 | 70.948 | 80.434 | +9.71% | -0.73% | 0.42x | 20.1 | 2026-12-29T19:17:09.628264+00:00 | Not calibrated | WEAK 30/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | NEAR/USD | 2.2661 | 65.006 | 70.471 | +2.72% | -0.11% | 0.51x | 7.1 | 2026-12-29T19:17:09.628264+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | GENIUS/USD | 0.2067 | 64.039 | 66.216 | +9.19% | +0.49% | 0.54x | 19.4 | 2026-12-29T19:17:09.628264+00:00 | Not calibrated | MODERATE 57/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | CC/USD | 0.09007 | 63.069 | 57.622 | +1.77% | +0.12% | 1.48x | 1.1 | 2026-12-29T19:17:09.628264+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.3951 | 49.761 | 52.261 | +2.73% | -0.04% | 0.77x | 6.5 | 2026-12-29T19:17:09.628264+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 9 | PENGU/USD | 0.003203 | 42.604 | 42.412 | +1.01% | -2.10% | 2.07x | 9.4 | 2026-12-29T19:17:09.628264+00:00 | Not calibrated | MODERATE 51/100 | HIGH 65/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.286396 | 39.348 | 41.769 | +0.74% | +0.02% | 0.75x | 1.4 | 2026-12-29T19:17:09.628264+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.725 | 0.1138 | +0.73% | 0.68x |
| 2 | STRK/USD | 80.434 | 0.05979 | -0.73% | 0.42x |
| 3 | ZEC/USD | 77.572 | 846.62 | -0.19% | 0.65x |
| 4 | NEAR/USD | 70.471 | 2.2661 | -0.11% | 0.51x |
| 5 | ZRX/USD | 66.335 | 0.06599 | +0.21% | 2.10x |
| 6 | GENIUS/USD | 66.216 | 0.2067 | +0.49% | 0.54x |
| 7 | CC/USD | 57.622 | 0.09007 | +0.12% | 1.48x |
| 8 | PEARL/USD | 52.261 | 1.3951 | -0.04% | 0.77x |
| 9 | PENGU/USD | 42.412 | 0.003203 | -2.10% | 2.07x |
| 10 | TRX/USD | 41.769 | 0.286396 | +0.02% | 0.75x |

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

- Persisted scans: 5841; predictions: 56159; observations: 3527413.
- Matured sampled outcomes across 1/6/24/48h: 170993; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1147 (sampled only; not a success-rate estimate).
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

**Writer:** 52594014453 · **Generation:** 5841 · **Legacy run:** 52594014453
**Main quote time:** 2026-12-29T19:17:16.975820+00:00 · **Legacy report time:** 2026-12-29T19:17:47.667583+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.1138 | 95.20 | +0.73% | 0.68x | STRONG 73/100 | VERY_HIGH 76/100 | Watch |
| 2 | ZRX/USD ⭐ | 0.06599 | 78.37 | +0.21% | 2.10x | STRONG 94/100 | VERY_HIGH 72/100 | Watch |
| 3 | ZEC/USD | 846.62 | 73.10 | -0.19% | 0.65x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 4 | STRK/USD | 0.05979 | 70.95 | -0.73% | 0.42x | WEAK 30/100 | EXTREME 88/100 | Do nothing |
| 5 | NEAR/USD | 2.2661 | 65.01 | -0.11% | 0.51x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 6 | GENIUS/USD | 0.2067 | 64.04 | +0.49% | 0.54x | MODERATE 57/100 | EXTREME 88/100 | Do nothing |
| 7 | CC/USD ⭐ | 0.09007 | 63.07 | +0.12% | 1.48x | STRONG 77/100 | HIGH 55/100 | Watch |
| 8 | PEARL/USD | 1.3951 | 49.76 | -0.04% | 0.77x | WEAK 30/100 | VERY_HIGH 73/100 | Do nothing |
| 9 | PENGU/USD | 0.003203 | 42.60 | -2.10% | 2.07x | MODERATE 51/100 | HIGH 65/100 | Do nothing |
| 10 | TRX/USD | 0.286396 | 39.35 | +0.02% | 0.75x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD | 0.3363 | 81.32 | +0.39% | 2.83x | 2644 | STRONG 91/100 | HIGH 66/100 | Consider small entry |
| 2 | ZRX/USD ⭐ | 0.06599 | 76.64 | +0.21% | 2.10x | 4111 | STRONG 93/100 | VERY_HIGH 72/100 | Watch |
| 3 | CC/USD ⭐ | 0.09007 | 63.38 | +0.12% | 1.48x | 13439 | STRONG 77/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZRX/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
