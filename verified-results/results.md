# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T16:01:05.445565+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48586350778
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 81c4bccbb1b557116f3c77341561b52364426fda (atomic ledger/results publication)
**Ledger generation:** 3695 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 587; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.100086 | 81.016 | 76.181 | +7.46% | +0.61% | 1.18x | 29.8 | 2026-12-10T16:00:59.439709+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | BLESS/USD | 0.018057 | 78.555 | 67.726 | +9.92% | +1.58% | 1.30x | 41.4 | 2026-12-10T16:00:59.439709+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 3 | VVV/USD | 25.533 | 59.978 | 71.159 | +2.73% | -1.01% | 0.39x | 5.9 | 2026-12-10T16:00:59.439709+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 4 | APE/USD | 0.05266 | 54.763 | 57.443 | +8.26% | -3.54% | 5.27x | 39.8 | 2026-12-10T16:00:59.439709+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | PEARL/USD | 1.4573 | 41.908 | 28.273 | +1.30% | -0.27% | 5.31x | 26.8 | 2026-12-10T16:00:59.439709+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 6 | FET/USD | 0.0891 | 39.660 | 49.831 | +2.53% | -1.32% | 0.65x | 22.5 | 2026-12-10T16:00:59.439709+00:00 | Not calibrated | WEAK 15/100 | EXTREME 92/100 | Do nothing | WATCH |
| 7 | AAVE/USD | 92.98 | 35.724 | 45.764 | +0.35% | -0.58% | 0.28x | 6.5 | 2026-12-10T16:00:59.439709+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | WIF/USD | 0.119 | 30.862 | 38.443 | +2.85% | -0.25% | 0.37x | 25.4 | 2026-12-10T16:00:59.439709+00:00 | Not calibrated | WEAK 10/100 | EXTREME 100/100 | Do nothing | WATCH |
| 9 | XDC/USD | 0.02419 | 27.602 | 34.443 | +1.09% | +0.04% | 0.30x | 12.4 | 2026-12-10T16:00:59.439709+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | ZBCN/USD | 0.001361 | 23.033 | 29.894 | +2.48% | +0.07% | 0.28x | 36.9 | 2026-12-10T16:00:59.439709+00:00 | Not calibrated | WEAK 17/100 | EXTREME 94/100 | Do nothing | WATCH |
| 11 | MORPHO/USD | 1.28992 | 22.289 | 29.662 | +0.57% | -0.87% | 0.70x | 11.9 | 2026-12-10T16:00:59.439709+00:00 | Not calibrated | WEAK 11/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 76.181 | 0.100086 | +0.61% | 1.18x |
| 2 | VVV/USD | 71.159 | 25.533 | -1.01% | 0.39x |
| 3 | BLESS/USD | 67.726 | 0.018057 | +1.58% | 1.30x |
| 4 | APE/USD | 57.443 | 0.05266 | -3.54% | 5.27x |
| 5 | FET/USD | 49.831 | 0.0891 | -1.32% | 0.65x |
| 6 | AAVE/USD | 45.764 | 92.98 | -0.58% | 0.28x |
| 7 | WIF/USD | 38.443 | 0.119 | -0.25% | 0.37x |
| 8 | XDC/USD | 34.443 | 0.02419 | +0.04% | 0.30x |
| 9 | ZBCN/USD | 29.894 | 0.001361 | +0.07% | 0.28x |
| 10 | MORPHO/USD | 29.662 | 1.28992 | -0.87% | 0.70x |
| 11 | PEARL/USD | 28.273 | 1.4573 | -0.27% | 5.31x |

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

- Persisted scans: 3695; predictions: 34725; observations: 2237750.
- Matured sampled outcomes across 1/6/24/48h: 97930; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48586350778 · **Generation:** 3695 · **Legacy run:** 48586350778
**Main quote time:** 2026-12-10T16:01:05.445565+00:00 · **Legacy report time:** 2026-12-10T16:01:47.021842+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.100086 | 81.02 | +0.61% | 1.18x | STRONG 76/100 | VERY_HIGH 74/100 | Watch |
| 2 | BLESS/USD | 0.018057 | 78.56 | +1.58% | 1.30x | MODERATE 59/100 | VERY_HIGH 77/100 | Watch |
| 3 | VVV/USD | 25.533 | 59.98 | -1.01% | 0.39x | WEAK 35/100 | VERY_HIGH 80/100 | Watch |
| 4 | APE/USD | 0.05266 | 54.76 | -3.54% | 5.27x | WEAK 42/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | PEARL/USD | 1.4573 | 41.91 | -0.27% | 5.31x | WEAK 41/100 | VERY_HIGH 78/100 | Watch |
| 6 | FET/USD | 0.0891 | 39.66 | -1.32% | 0.65x | WEAK 15/100 | EXTREME 92/100 | Do nothing |
| 7 | AAVE/USD | 92.98 | 35.72 | -0.58% | 0.28x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | WIF/USD | 0.119 | 30.86 | -0.25% | 0.37x | WEAK 10/100 | EXTREME 100/100 | Do nothing |
| 9 | XDC/USD | 0.02419 | 27.60 | +0.04% | 0.30x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | ZBCN/USD | 0.001361 | 23.03 | +0.07% | 0.28x | WEAK 17/100 | EXTREME 94/100 | Do nothing |
| 11 | MORPHO/USD | 1.28992 | 22.29 | -0.87% | 0.70x | WEAK 11/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD | 0.03168 | 82.69 | +6.71% | 1.49x | 3679 | STRONG 71/100 | EXTREME 92/100 | Do nothing |
| 2 | CAP/USD ⭐ | 0.099984 | 82.19 | +0.61% | 1.18x | 18024 | STRONG 81/100 | HIGH 68/100 | Watch |

**Same-run overlap:** CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
