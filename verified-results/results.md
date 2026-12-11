# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T16:42:07.499692+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48826494399
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4d7587ad3126638527abb89ee925d4ff3077ce7c (atomic ledger/results publication)
**Ledger generation:** 3811 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 38.18 | 99.425 | 94.151 | +5.97% | +0.40% | 1.33x | 5.2 | 2026-12-11T16:41:59.232732+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10228 | 88.626 | 91.082 | +5.92% | -1.00% | 1.25x | 10.8 | 2026-12-11T16:41:59.232732+00:00 | Not calibrated | MODERATE 49/100 | HIGH 67/100 | Watch | WATCH |
| 3 | SENT/USD | 0.025466 | 76.734 | 71.445 | +9.72% | +0.99% | 1.03x | 9.0 | 2026-12-11T16:41:59.232732+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | XLM/USD | 0.120749 | 60.344 | 65.528 | +2.95% | -0.04% | 0.50x | 6.0 | 2026-12-11T16:41:59.232732+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XAUT/USD | 3692.5 | 54.389 | 40.538 | +0.97% | -0.23% | 19.23x | 1.1 | 2026-12-11T16:41:59.232732+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 6 | PIEVERSE/USD | 4.6001 | 53.437 | 60.361 | +4.98% | -1.11% | 0.86x | 15.5 | 2026-12-11T16:41:59.232732+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 7 | TRUST/USD | 0.07879 | 52.619 | 66.583 | +5.29% | -1.55% | 0.38x | 16.5 | 2026-12-11T16:41:59.232732+00:00 | Not calibrated | WEAK 26/100 | EXTREME 86/100 | Do nothing | WATCH |
| 8 | SUI/USD | 0.5726 | 49.640 | 56.200 | +0.42% | -0.50% | 0.60x | 3.5 | 2026-12-11T16:41:59.232732+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | GRASS/USD | 0.3206 | 47.572 | 70.964 | +5.50% | -3.21% | 0.26x | 15.6 | 2026-12-11T16:41:59.232732+00:00 | Not calibrated | WEAK 24/100 | EXTREME 86/100 | Do nothing | WATCH |
| 10 | QNT/USD | 114.89 | 47.018 | 34.311 | +0.31% | -0.46% | 4.99x | 10.5 | 2026-12-11T16:41:59.232732+00:00 | Not calibrated | MODERATE 49/100 | HIGH 67/100 | Watch | WATCH |
| 11 | TON/USD | 0.771 | 45.878 | 51.909 | +3.77% | -0.13% | 0.46x | 13.0 | 2026-12-11T16:41:59.232732+00:00 | Not calibrated | WEAK 23/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | DOT/USD | 0.547 | 45.356 | 51.433 | +2.61% | -0.60% | 0.69x | 1.8 | 2026-12-11T16:41:59.232732+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 94.151 | 38.18 | +0.40% | 1.33x |
| 2 | ALGO/USD | 91.082 | 0.10228 | -1.00% | 1.25x |
| 3 | SENT/USD | 71.445 | 0.025466 | +0.99% | 1.03x |
| 4 | GRASS/USD | 70.964 | 0.3206 | -3.21% | 0.26x |
| 5 | TRUST/USD | 66.583 | 0.07879 | -1.55% | 0.38x |
| 6 | XLM/USD | 65.528 | 0.120749 | -0.04% | 0.50x |
| 7 | PIEVERSE/USD | 60.361 | 4.6001 | -1.11% | 0.86x |
| 8 | SUI/USD | 56.200 | 0.5726 | -0.50% | 0.60x |
| 9 | TON/USD | 51.909 | 0.771 | -0.13% | 0.46x |
| 10 | DOT/USD | 51.433 | 0.547 | -0.60% | 0.69x |
| 11 | XAUT/USD | 40.538 | 3692.5 | -0.23% | 19.23x |
| 12 | QNT/USD | 34.311 | 114.89 | -0.46% | 4.99x |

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

- Persisted scans: 3811; predictions: 35983; observations: 2306735.
- Matured sampled outcomes across 1/6/24/48h: 103099; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 704 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48826494399 · **Generation:** 3811 · **Legacy run:** 48826494399
**Main quote time:** 2026-12-11T16:42:07.499692+00:00 · **Legacy report time:** 2026-12-11T16:42:58.414030+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 38.18 | 99.42 | +0.40% | 1.33x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ALGO/USD | 0.10228 | 88.63 | -1.00% | 1.25x | MODERATE 49/100 | HIGH 67/100 | Watch |
| 3 | SENT/USD ⭐ | 0.025466 | 76.73 | +0.99% | 1.03x | STRONG 83/100 | VERY_HIGH 74/100 | Watch |
| 4 | XLM/USD | 0.120749 | 60.34 | -0.04% | 0.50x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 5 | XAUT/USD | 3692.5 | 54.39 | -0.23% | 19.23x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 6 | PIEVERSE/USD | 4.6001 | 53.44 | -1.11% | 0.86x | WEAK 27/100 | VERY_HIGH 83/100 | Do nothing |
| 7 | TRUST/USD | 0.07879 | 52.62 | -1.55% | 0.38x | WEAK 26/100 | EXTREME 86/100 | Do nothing |
| 8 | SUI/USD | 0.5726 | 49.64 | -0.50% | 0.60x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | GRASS/USD | 0.3206 | 47.57 | -3.21% | 0.26x | WEAK 24/100 | EXTREME 86/100 | Do nothing |
| 10 | QNT/USD | 114.89 | 47.02 | -0.46% | 4.99x | MODERATE 49/100 | HIGH 67/100 | Watch |
| 11 | TON/USD | 0.771 | 45.88 | -0.13% | 0.46x | WEAK 23/100 | EXTREME 87/100 | Do nothing |
| 12 | DOT/USD | 0.547 | 45.36 | -0.60% | 0.69x | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 38.13 | 92.01 | +0.40% | 1.33x | 16488 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | SENT/USD ⭐ | 0.025466 | 80.84 | +0.99% | 1.03x | 4776 | STRONG 85/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** LTC/USD, SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
