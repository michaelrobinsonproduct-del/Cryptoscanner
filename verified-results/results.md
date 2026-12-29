# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T18:13:42.840065+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52582471919
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 37d3e471efd8c9ec491a1ea208fbc34e22c96b37 (atomic ledger/results publication)
**Ledger generation:** 5835 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11447 | 107.619 | 94.756 | +7.37% | -0.43% | 7.86x | 10.5 | 2026-12-29T18:13:36.116742+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ZEC/USD | 860.4 | 94.215 | 89.309 | +5.31% | -0.60% | 1.79x | 5.7 | 2026-12-29T18:13:36.116742+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | GENIUS/USD | 0.206 | 82.794 | 66.086 | +8.82% | +0.34% | 3.01x | 19.5 | 2026-12-29T18:13:36.116742+00:00 | Not calibrated | STRONG 91/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | STRK/USD | 0.06083 | 73.437 | 78.754 | +11.61% | -0.97% | 0.95x | 23.0 | 2026-12-29T18:13:36.116742+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | PEARL/USD | 1.3916 | 67.623 | 53.621 | +2.47% | +0.72% | 2.04x | 0.7 | 2026-12-29T18:13:36.116742+00:00 | Not calibrated | STRONG 89/100 | HIGH 60/100 | Watch | WATCH |
| 6 | ZRX/USD | 0.06494 | 66.272 | 62.205 | +7.07% | -0.14% | 1.48x | 30.8 | 2026-12-29T18:13:36.116742+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.2713 | 65.871 | 72.344 | +2.95% | -0.25% | 0.48x | 6.6 | 2026-12-29T18:13:36.116742+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | CC/USD | 0.09096 | 55.733 | 64.587 | +2.78% | -0.93% | 0.58x | 1.1 | 2026-12-29T18:13:36.116742+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | CAP/USD | 0.104295 | 55.689 | 63.144 | +4.52% | +0.19% | 0.16x | 3.0 | 2026-12-29T18:13:36.116742+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | XMR/USD | 394.84 | 50.388 | 47.213 | +0.41% | -0.02% | 1.32x | 3.8 | 2026-12-29T18:13:36.116742+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 11 | PENGU/USD | 0.003261 | 49.268 | 56.475 | +2.84% | -0.34% | 0.45x | 6.1 | 2026-12-29T18:13:36.116742+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | WIF/USD | 0.1114 | 42.911 | 34.568 | +1.83% | -1.24% | 2.45x | 18.0 | 2026-12-29T18:13:36.116742+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 83/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.756 | 0.11447 | -0.43% | 7.86x |
| 2 | ZEC/USD | 89.309 | 860.4 | -0.60% | 1.79x |
| 3 | STRK/USD | 78.754 | 0.06083 | -0.97% | 0.95x |
| 4 | NEAR/USD | 72.344 | 2.2713 | -0.25% | 0.48x |
| 5 | GENIUS/USD | 66.086 | 0.206 | +0.34% | 3.01x |
| 6 | CC/USD | 64.587 | 0.09096 | -0.93% | 0.58x |
| 7 | CAP/USD | 63.144 | 0.104295 | +0.19% | 0.16x |
| 8 | ZRX/USD | 62.205 | 0.06494 | -0.14% | 1.48x |
| 9 | PENGU/USD | 56.475 | 0.003261 | -0.34% | 0.45x |
| 10 | PEARL/USD | 53.621 | 1.3916 | +0.72% | 2.04x |
| 11 | XMR/USD | 47.213 | 394.84 | -0.02% | 1.32x |
| 12 | WIF/USD | 34.568 | 0.1114 | -1.24% | 2.45x |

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

- Persisted scans: 5835; predictions: 56091; observations: 3523785.
- Matured sampled outcomes across 1/6/24/48h: 170769; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52582471919 · **Generation:** 5835 · **Legacy run:** 52582471919
**Main quote time:** 2026-12-29T18:13:42.840065+00:00 · **Legacy report time:** 2026-12-29T18:14:25.671360+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.11447 | 107.62 | -0.43% | 7.86x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | ZEC/USD | 860.4 | 94.21 | -0.60% | 1.79x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | GENIUS/USD | 0.206 | 82.79 | +0.34% | 3.01x | STRONG 91/100 | VERY_HIGH 73/100 | Watch |
| 4 | STRK/USD | 0.06083 | 73.44 | -0.97% | 0.95x | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | PEARL/USD ⭐ | 1.3916 | 67.62 | +0.72% | 2.04x | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 6 | ZRX/USD | 0.06494 | 66.27 | -0.14% | 1.48x | WEAK 43/100 | VERY_HIGH 78/100 | Watch |
| 7 | NEAR/USD | 2.2713 | 65.87 | -0.25% | 0.48x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 8 | CC/USD | 0.09096 | 55.73 | -0.93% | 0.58x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | CAP/USD | 0.104295 | 55.69 | +0.19% | 0.16x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |
| 10 | XMR/USD | 394.84 | 50.39 | -0.02% | 1.32x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 11 | PENGU/USD | 0.003261 | 49.27 | -0.34% | 0.45x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | WIF/USD | 0.1114 | 42.91 | -1.24% | 2.45x | MODERATE 46/100 | VERY_HIGH 83/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.3931 | 76.90 | +0.72% | 2.04x | 13185 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
