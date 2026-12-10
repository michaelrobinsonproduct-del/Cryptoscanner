# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T16:30:41.913476+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48592352566
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d70988a5f8c992c5ad6e36d7583cadded3fc693f (atomic ledger/results publication)
**Ledger generation:** 3696 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 588; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.100264 | 81.848 | 75.931 | +7.65% | +0.87% | 1.16x | 29.3 | 2026-12-10T16:30:36.101301+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | VVV/USD | 25.484 | 66.867 | 68.007 | +2.53% | -0.40% | 1.09x | 9.4 | 2026-12-10T16:30:36.101301+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 3 | APE/USD | 0.05349 | 65.845 | 55.403 | +9.97% | +1.62% | 1.23x | 44.9 | 2026-12-10T16:30:36.101301+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 89/100 | Do nothing | WATCH |
| 4 | AAVE/USD | 93.17 | 61.008 | 47.975 | +0.55% | +0.10% | 2.25x | 5.4 | 2026-12-10T16:30:36.101301+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 5 | FET/USD | 0.089 | 54.161 | 54.444 | +2.42% | -0.45% | 1.20x | 11.2 | 2026-12-10T16:30:36.101301+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | STRK/USD | 0.044 | 50.182 | 44.087 | +2.14% | +1.34% | 0.94x | 27.3 | 2026-12-10T16:30:36.101301+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | PIEVERSE/USD | 4.3993 | 44.123 | 38.715 | +1.53% | -0.77% | 1.93x | 9.3 | 2026-12-10T16:30:36.101301+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.4567 | 39.435 | 32.494 | +1.26% | -0.60% | 1.99x | 17.9 | 2026-12-10T16:30:36.101301+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | MORPHO/USD | 1.3016 | 34.855 | 39.542 | +1.48% | -0.43% | 0.74x | 4.6 | 2026-12-10T16:30:36.101301+00:00 | Not calibrated | WEAK 22/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | GRASS/USD | 0.2862 | 31.280 | 28.843 | +1.06% | -1.00% | 1.75x | 24.4 | 2026-12-10T16:30:36.101301+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | XDC/USD | 0.02417 | 30.686 | 29.701 | +1.00% | -0.04% | 1.12x | 20.7 | 2026-12-10T16:30:36.101301+00:00 | Not calibrated | WEAK 15/100 | EXTREME 85/100 | Do nothing | WATCH |
| 12 | ZBCN/USD | 0.001375 | 30.480 | 33.785 | +3.54% | +0.81% | 0.27x | 43.8 | 2026-12-10T16:30:36.101301+00:00 | Not calibrated | WEAK 30/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 75.931 | 0.100264 | +0.87% | 1.16x |
| 2 | VVV/USD | 68.007 | 25.484 | -0.40% | 1.09x |
| 3 | APE/USD | 55.403 | 0.05349 | +1.62% | 1.23x |
| 4 | FET/USD | 54.444 | 0.089 | -0.45% | 1.20x |
| 5 | AAVE/USD | 47.975 | 93.17 | +0.10% | 2.25x |
| 6 | STRK/USD | 44.087 | 0.044 | +1.34% | 0.94x |
| 7 | MORPHO/USD | 39.542 | 1.3016 | -0.43% | 0.74x |
| 8 | PIEVERSE/USD | 38.715 | 4.3993 | -0.77% | 1.93x |
| 9 | ZBCN/USD | 33.785 | 0.001375 | +0.81% | 0.27x |
| 10 | PEARL/USD | 32.494 | 1.4567 | -0.60% | 1.99x |
| 11 | XDC/USD | 29.701 | 0.02417 | -0.04% | 1.12x |
| 12 | GRASS/USD | 28.843 | 0.2862 | -1.00% | 1.75x |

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

- Persisted scans: 3696; predictions: 34737; observations: 2238338.
- Matured sampled outcomes across 1/6/24/48h: 97996; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48592352566 · **Generation:** 3696 · **Legacy run:** 48592352566
**Main quote time:** 2026-12-10T16:30:41.913476+00:00 · **Legacy report time:** 2026-12-10T16:31:31.106742+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.100264 | 81.85 | +0.87% | 1.16x | STRONG 76/100 | VERY_HIGH 74/100 | Watch |
| 2 | VVV/USD | 25.484 | 66.87 | -0.40% | 1.09x | WEAK 43/100 | HIGH 68/100 | Watch |
| 3 | APE/USD ⭐ | 0.05349 | 65.85 | +1.62% | 1.23x | MODERATE 63/100 | EXTREME 89/100 | Do nothing |
| 4 | AAVE/USD ⭐ | 93.17 | 61.01 | +0.10% | 2.25x | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | FET/USD | 0.089 | 54.16 | -0.45% | 1.20x | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | STRK/USD | 0.044 | 50.18 | +1.34% | 0.94x | MODERATE 45/100 | VERY_HIGH 74/100 | Watch |
| 7 | PIEVERSE/USD | 4.3993 | 44.12 | -0.77% | 1.93x | WEAK 42/100 | HIGH 66/100 | Watch |
| 8 | PEARL/USD | 1.4567 | 39.44 | -0.60% | 1.99x | WEAK 35/100 | VERY_HIGH 72/100 | Watch |
| 9 | MORPHO/USD | 1.3016 | 34.85 | -0.43% | 0.74x | WEAK 22/100 | EXTREME 88/100 | Do nothing |
| 10 | GRASS/USD | 0.2862 | 31.28 | -1.00% | 1.75x | WEAK 26/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | XDC/USD | 0.02417 | 30.69 | -0.04% | 1.12x | WEAK 15/100 | EXTREME 85/100 | Do nothing |
| 12 | ZBCN/USD | 0.001375 | 30.48 | +0.81% | 0.27x | WEAK 30/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.100481 | 91.43 | +0.87% | 1.16x | 17091 | STRONG 91/100 | HIGH 62/100 | Watch |
| 2 | APE/USD ⭐ | 0.05349 | 77.50 | +1.62% | 1.23x | 6826 | STRONG 74/100 | VERY_HIGH 79/100 | Watch |
| 3 | AAVE/USD ⭐ | 93.1 | 45.22 | +0.10% | 2.25x | 6083 | STRONG 78/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CAP/USD, APE/USD, AAVE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
