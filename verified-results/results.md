# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T14:19:27.922198+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48565403198
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f03cc3c1aaebc109b42d8956103a98441425ac72 (atomic ledger/results publication)
**Ledger generation:** 3687 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 585; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.965 | 73.411 | 81.075 | +4.47% | -0.72% | 0.59x | 10.4 | 2026-12-10T14:19:19.408295+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | APE/USD | 0.05117 | 72.004 | 57.294 | +5.20% | +2.82% | 1.06x | 21.4 | 2026-12-10T14:19:19.408295+00:00 | Not calibrated | MODERATE 61/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | FET/USD | 0.0915 | 67.355 | 70.032 | +5.29% | -0.43% | 0.95x | 21.9 | 2026-12-10T14:19:19.408295+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 4 | SUSHI/USD | 0.1309 | 62.170 | 53.931 | +4.22% | -1.35% | 2.97x | 15.3 | 2026-12-10T14:19:19.408295+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | AAVE/USD | 93.95 | 50.407 | 58.205 | +1.39% | -0.14% | 0.29x | 4.3 | 2026-12-10T14:19:19.408295+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | PEARL/USD | 1.4584 | 49.442 | 41.878 | +1.38% | -1.49% | 6.11x | 0.7 | 2026-12-10T14:19:19.408295+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 7 | BLESS/USD | 0.017094 | 48.468 | 53.970 | +4.05% | -1.60% | 1.25x | 32.4 | 2026-12-10T14:19:19.408295+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 8 | DOT/USD | 0.5403 | 43.238 | 46.502 | +0.33% | -0.15% | 0.75x | 1.9 | 2026-12-10T14:19:19.408295+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | MORPHO/USD | 1.30534 | 41.344 | 39.931 | +1.77% | +0.22% | 1.03x | 8.8 | 2026-12-10T14:19:19.408295+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 10 | XDC/USD | 0.0244 | 34.922 | 38.599 | +1.96% | -0.12% | 0.69x | 16.4 | 2026-12-10T14:19:19.408295+00:00 | Not calibrated | WEAK 17/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | DGAI/USD | 0.76797 | 29.422 | 31.745 | +0.45% | -0.06% | 0.80x | 31.2 | 2026-12-10T14:19:19.408295+00:00 | Not calibrated | WEAK 10/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 12 | TIA/USD | 0.2504 | 22.590 | 34.023 | +0.97% | -0.83% | 0.27x | 8.0 | 2026-12-10T14:19:19.408295+00:00 | Not calibrated | WEAK 16/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 81.075 | 25.965 | -0.72% | 0.59x |
| 2 | FET/USD | 70.032 | 0.0915 | -0.43% | 0.95x |
| 3 | AAVE/USD | 58.205 | 93.95 | -0.14% | 0.29x |
| 4 | APE/USD | 57.294 | 0.05117 | +2.82% | 1.06x |
| 5 | BLESS/USD | 53.970 | 0.017094 | -1.60% | 1.25x |
| 6 | SUSHI/USD | 53.931 | 0.1309 | -1.35% | 2.97x |
| 7 | DOT/USD | 46.502 | 0.5403 | -0.15% | 0.75x |
| 8 | PEARL/USD | 41.878 | 1.4584 | -1.49% | 6.11x |
| 9 | MORPHO/USD | 39.931 | 1.30534 | +0.22% | 1.03x |
| 10 | XDC/USD | 38.599 | 0.0244 | -0.12% | 0.69x |
| 11 | TIA/USD | 34.023 | 0.2504 | -0.83% | 0.27x |
| 12 | DGAI/USD | 31.745 | 0.76797 | -0.06% | 0.80x |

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

- Persisted scans: 3687; predictions: 34630; observations: 2233065.
- Matured sampled outcomes across 1/6/24/48h: 97654; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48565403198 · **Generation:** 3687 · **Legacy run:** 48565403198
**Main quote time:** 2026-12-10T14:19:27.922198+00:00 · **Legacy report time:** 2026-12-10T14:20:08.367935+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 25.965 | 73.41 | -0.72% | 0.59x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |
| 2 | APE/USD ⭐ | 0.05117 | 72.00 | +2.82% | 1.06x | STRONG 71/100 | EXTREME 86/100 | Do nothing |
| 3 | FET/USD | 0.0915 | 67.36 | -0.43% | 0.95x | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing |
| 4 | SUSHI/USD | 0.1309 | 62.17 | -1.35% | 2.97x | MODERATE 56/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | AAVE/USD | 93.95 | 50.41 | -0.14% | 0.29x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | PEARL/USD | 1.4584 | 49.44 | -1.49% | 6.11x | MODERATE 55/100 | VERY_HIGH 70/100 | Do nothing |
| 7 | BLESS/USD | 0.017094 | 48.47 | -1.60% | 1.25x | WEAK 24/100 | VERY_HIGH 84/100 | Do nothing |
| 8 | DOT/USD | 0.5403 | 43.24 | -0.15% | 0.75x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | MORPHO/USD | 1.30534 | 41.34 | +0.22% | 1.03x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 10 | XDC/USD | 0.0244 | 34.92 | -0.12% | 0.69x | WEAK 17/100 | EXTREME 87/100 | Do nothing |
| 11 | DGAI/USD | 0.76797 | 29.42 | -0.06% | 0.80x | WEAK 10/100 | VERY_HIGH 80/100 | Do nothing |
| 12 | TIA/USD | 0.2504 | 22.59 | -0.83% | 0.27x | WEAK 16/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.0519 | 76.22 | +1.37% | 1.29x | 5373 | STRONG 73/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** APE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
