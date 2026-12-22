# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T13:24:15.100731+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51067704836
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3253e80676f626055487caf9a02e49b5118d2bd8 (atomic ledger/results publication)
**Ledger generation:** 5022 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 588; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10217 | 106.598 | 93.056 | +6.00% | -0.29% | 10.69x | 7.8 | 2026-12-22T13:24:08.489163+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15269 | 79.295 | 71.209 | +3.39% | +0.34% | 1.64x | 15.1 | 2026-12-22T13:24:08.489163+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | DGAI/USD | 0.73394 | 63.231 | 67.113 | +4.18% | -0.57% | 0.90x | 11.5 | 2026-12-22T13:24:08.489163+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 4 | DCR/USD | 7.442 | 56.288 | 40.615 | +1.95% | +0.13% | 3.19x | 8.1 | 2026-12-22T13:24:08.489163+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 5 | GBP/USD | 1.28072 | 56.133 | 56.669 | +0.26% | +0.10% | 0.90x | 0.2 | 2026-12-22T13:24:08.489163+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XBT/USD | 45150.2 | 55.070 | 57.360 | +0.34% | +0.06% | 0.74x | 0.0 | 2026-12-22T13:24:08.489163+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | LTC/USD | 41.85 | 52.389 | 50.577 | +0.46% | -0.02% | 1.19x | 4.8 | 2026-12-22T13:24:08.489163+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.4349 | 49.989 | 40.358 | +1.11% | +0.98% | 1.48x | 7.0 | 2026-12-22T13:24:08.489163+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 9 | WLD/USD | 0.2429 | 39.147 | 46.498 | +1.59% | -0.94% | 0.73x | 8.2 | 2026-12-22T13:24:08.489163+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | CC/USD | 0.08137 | 32.913 | 43.884 | +1.38% | -0.70% | 0.25x | 8.6 | 2026-12-22T13:24:08.489163+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.056 | 0.10217 | -0.29% | 10.69x |
| 2 | ONDO/USD | 71.209 | 0.15269 | +0.34% | 1.64x |
| 3 | DGAI/USD | 67.113 | 0.73394 | -0.57% | 0.90x |
| 4 | XBT/USD | 57.360 | 45150.2 | +0.06% | 0.74x |
| 5 | GBP/USD | 56.669 | 1.28072 | +0.10% | 0.90x |
| 6 | LTC/USD | 50.577 | 41.85 | -0.02% | 1.19x |
| 7 | WLD/USD | 46.498 | 0.2429 | -0.94% | 0.73x |
| 8 | CC/USD | 43.884 | 0.08137 | -0.70% | 0.25x |
| 9 | DCR/USD | 40.615 | 7.442 | +0.13% | 3.19x |
| 10 | PEARL/USD | 40.358 | 1.4349 | +0.98% | 1.48x |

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

- Persisted scans: 5022; predictions: 48915; observations: 3033966.
- Matured sampled outcomes across 1/6/24/48h: 143166; gap abstentions: 48917. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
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

**Writer:** 51067704836 · **Generation:** 5022 · **Legacy run:** 51067704836
**Main quote time:** 2026-12-22T13:24:15.100731+00:00 · **Legacy report time:** 2026-12-22T13:25:08.504650+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10217 | 106.60 | -0.29% | 10.69x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | ONDO/USD ⭐ | 0.15269 | 79.29 | +0.34% | 1.64x | STRONG 90/100 | HIGH 61/100 | Consider small entry |
| 3 | DGAI/USD | 0.73394 | 63.23 | -0.57% | 0.90x | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing |
| 4 | DCR/USD ⭐ | 7.442 | 56.29 | +0.13% | 3.19x | STRONG 83/100 | HIGH 67/100 | Watch |
| 5 | GBP/USD ⭐ | 1.28072 | 56.13 | +0.10% | 0.90x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 6 | XBT/USD | 45150.2 | 55.07 | +0.06% | 0.74x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 7 | LTC/USD | 41.85 | 52.39 | -0.02% | 1.19x | WEAK 36/100 | HIGH 68/100 | Watch |
| 8 | PEARL/USD ⭐ | 1.4349 | 49.99 | +0.98% | 1.48x | STRONG 80/100 | HIGH 60/100 | Watch |
| 9 | WLD/USD | 0.2429 | 39.15 | -0.94% | 0.73x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | CC/USD | 0.08137 | 32.91 | -0.70% | 0.25x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.15269 | 84.49 | +1.24% | 1.76x | 30033 | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 2 | GBP/USD ⭐ | 1.28068 | 63.26 | +0.18% | 3.43x | 27399 | STRONG 87/100 | HIGH 55/100 | Watch |
| 3 | DCR/USD ⭐ | 7.445 | 56.54 | +0.17% | 3.11x | 3107 | STRONG 83/100 | HIGH 67/100 | Watch |
| 4 | AUD/USD | 0.64995 | 48.43 | +0.06% | 4.76x | 4518 | MODERATE 69/100 | HIGH 55/100 | Watch |
| 5 | PEARL/USD ⭐ | 1.4357 | 47.38 | +0.94% | 1.27x | 6290 | MODERATE 69/100 | HIGH 60/100 | Watch |

**Same-run overlap:** ONDO/USD, DCR/USD, GBP/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
