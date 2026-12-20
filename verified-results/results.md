# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T10:17:09.008371+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50611592183
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f0d7b532febb24b1952caefc167e2dab32a9dd0a (atomic ledger/results publication)
**Ledger generation:** 4772 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.482 | 58.968 | 67.362 | +3.17% | +0.28% | 0.02x | 8.8 | 2026-12-20T10:17:03.025587+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10894 | 58.341 | 65.559 | +4.27% | -0.57% | 0.56x | 11.9 | 2026-12-20T10:17:03.025587+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 3 | EIGEN/USD | 0.0884 | 56.879 | 53.383 | +4.62% | +0.68% | 1.01x | 22.7 | 2026-12-20T10:17:03.025587+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | PROS/USD | 0.6289 | 56.211 | 54.733 | +4.75% | -0.67% | 1.48x | 20.7 | 2026-12-20T10:17:03.025587+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 5 | USELESS/USD | 0.11732 | 44.711 | 49.806 | +3.49% | +0.04% | 0.47x | 18.8 | 2026-12-20T10:17:03.025587+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | RIVER/USD | 1.2325 | 44.577 | 30.788 | +2.91% | -0.24% | 3.67x | 44.5 | 2026-12-20T10:17:03.025587+00:00 | Not calibrated | WEAK 37/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | NIGHT/USD | 0.03927 | 41.181 | 42.251 | +0.67% | -0.05% | 0.92x | 2.5 | 2026-12-20T10:17:03.025587+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | MORPHO/USD | 1.76478 | 41.081 | 46.111 | +2.86% | -0.06% | 0.53x | 12.0 | 2026-12-20T10:17:03.025587+00:00 | Not calibrated | WEAK 21/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | PEARL/USD | 1.4772 | 38.014 | 33.078 | +1.01% | +0.24% | 1.37x | 20.4 | 2026-12-20T10:17:03.025587+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 10 | PIEVERSE/USD | 3.6388 | 34.532 | 33.232 | +1.20% | +1.77% | 0.25x | 18.1 | 2026-12-20T10:17:03.025587+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | PONS/USD | 0.1566 | 33.818 | 37.409 | +1.82% | -0.25% | 0.77x | 12.8 | 2026-12-20T10:17:03.025587+00:00 | Not calibrated | WEAK 17/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 67.362 | 29.482 | +0.28% | 0.02x |
| 2 | ALGO/USD | 65.559 | 0.10894 | -0.57% | 0.56x |
| 3 | PROS/USD | 54.733 | 0.6289 | -0.67% | 1.48x |
| 4 | EIGEN/USD | 53.383 | 0.0884 | +0.68% | 1.01x |
| 5 | USELESS/USD | 49.806 | 0.11732 | +0.04% | 0.47x |
| 6 | MORPHO/USD | 46.111 | 1.76478 | -0.06% | 0.53x |
| 7 | NIGHT/USD | 42.251 | 0.03927 | -0.05% | 0.92x |
| 8 | PONS/USD | 37.409 | 0.1566 | -0.25% | 0.77x |
| 9 | PIEVERSE/USD | 33.232 | 3.6388 | +1.77% | 0.25x |
| 10 | PEARL/USD | 33.078 | 1.4772 | +0.24% | 1.37x |
| 11 | RIVER/USD | 30.788 | 1.2325 | -0.24% | 3.67x |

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

- Persisted scans: 4772; predictions: 46924; observations: 2883462.
- Matured sampled outcomes across 1/6/24/48h: 138595; gap abstentions: 45611. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50611592183 · **Generation:** 4772 · **Legacy run:** 50611592183
**Main quote time:** 2026-12-20T10:17:09.008371+00:00 · **Legacy report time:** 2026-12-20T10:17:44.277759+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 29.482 | 58.97 | +0.28% | 0.02x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 2 | ALGO/USD | 0.10894 | 58.34 | -0.57% | 0.56x | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing |
| 3 | EIGEN/USD ⭐ | 0.0884 | 56.88 | +0.68% | 1.01x | MODERATE 63/100 | VERY_HIGH 79/100 | Watch |
| 4 | PROS/USD | 0.6289 | 56.21 | -0.67% | 1.48x | WEAK 38/100 | VERY_HIGH 78/100 | Watch |
| 5 | USELESS/USD | 0.11732 | 44.71 | +0.04% | 0.47x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |
| 6 | RIVER/USD | 1.2325 | 44.58 | -0.24% | 3.67x | WEAK 37/100 | EXTREME 88/100 | Do nothing |
| 7 | NIGHT/USD | 0.03927 | 41.18 | -0.05% | 0.92x | WEAK 26/100 | HIGH 68/100 | Do nothing |
| 8 | MORPHO/USD | 1.76478 | 41.08 | -0.06% | 0.53x | WEAK 21/100 | EXTREME 87/100 | Do nothing |
| 9 | PEARL/USD ⭐ | 1.4772 | 38.01 | +0.24% | 1.37x | MODERATE 64/100 | VERY_HIGH 72/100 | Watch |
| 10 | PIEVERSE/USD | 3.6388 | 34.53 | +1.77% | 0.25x | WEAK 42/100 | VERY_HIGH 81/100 | Watch |
| 11 | PONS/USD | 0.1566 | 33.82 | -0.25% | 0.77x | WEAK 17/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | EIGEN/USD ⭐ | 0.0884 | 73.53 | +0.68% | 1.01x | 3017 | STRONG 72/100 | VERY_HIGH 79/100 | Watch |
| 2 | PEARL/USD ⭐ | 1.4772 | 40.00 | +0.24% | 1.37x | 7828 | STRONG 70/100 | HIGH 66/100 | Watch |

**Same-run overlap:** EIGEN/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
