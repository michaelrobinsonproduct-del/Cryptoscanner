# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T18:00:08.710091+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48609834800
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1cb8608a26f1825fc6e5615d3cf4b03091e57992 (atomic ledger/results publication)
**Ledger generation:** 3703 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 589; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.04575 | 81.821 | 71.255 | +6.20% | -0.89% | 2.66x | 30.6 | 2026-12-10T18:00:02.551050+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | CAP/USD | 0.099251 | 71.866 | 76.864 | +6.57% | +0.19% | 0.41x | 23.8 | 2026-12-10T18:00:02.551050+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | APE/USD | 0.05215 | 67.882 | 65.311 | +7.22% | +0.75% | 0.88x | 25.1 | 2026-12-10T18:00:02.551050+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | XTEN/USD | 0.159 | 66.426 | 73.784 | +10.96% | -0.06% | 0.30x | 6.3 | 2026-12-10T18:00:02.551050+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | GRASS/USD | 0.2965 | 60.948 | 60.738 | +4.70% | +0.03% | 1.00x | 13.5 | 2026-12-10T18:00:02.551050+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | JTO/USD | 0.1596 | 52.960 | 52.021 | +3.91% | +0.27% | 0.96x | 12.5 | 2026-12-10T18:00:02.551050+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.09562 | 52.415 | 55.841 | +1.65% | -0.23% | 0.77x | 6.3 | 2026-12-10T18:00:02.551050+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | FET/USD | 0.0894 | 45.061 | 52.117 | +2.88% | -0.78% | 0.68x | 22.4 | 2026-12-10T18:00:02.551050+00:00 | Not calibrated | WEAK 18/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | AAVE/USD | 93.08 | 40.674 | 45.071 | +0.45% | +0.38% | 0.37x | 4.3 | 2026-12-10T18:00:02.551050+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.4616 | 38.734 | 40.174 | +1.60% | -0.03% | 0.87x | 7.5 | 2026-12-10T18:00:02.551050+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 11 | DGAI/USD | 0.77348 | 36.030 | 35.139 | +1.17% | -0.03% | 1.11x | 34.6 | 2026-12-10T18:00:02.551050+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 12 | LIGHTER/USD | 1.989 | 35.531 | 29.459 | +0.56% | +0.20% | 1.51x | 15.1 | 2026-12-10T18:00:02.551050+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 76.864 | 0.099251 | +0.19% | 0.41x |
| 2 | XTEN/USD | 73.784 | 0.159 | -0.06% | 0.30x |
| 3 | STRK/USD | 71.255 | 0.04575 | -0.89% | 2.66x |
| 4 | APE/USD | 65.311 | 0.05215 | +0.75% | 0.88x |
| 5 | GRASS/USD | 60.738 | 0.2965 | +0.03% | 1.00x |
| 6 | ALGO/USD | 55.841 | 0.09562 | -0.23% | 0.77x |
| 7 | FET/USD | 52.117 | 0.0894 | -0.78% | 0.68x |
| 8 | JTO/USD | 52.021 | 0.1596 | +0.27% | 0.96x |
| 9 | AAVE/USD | 45.071 | 93.08 | +0.38% | 0.37x |
| 10 | PEARL/USD | 40.174 | 1.4616 | -0.03% | 0.87x |
| 11 | DGAI/USD | 35.139 | 0.77348 | -0.03% | 1.11x |
| 12 | LIGHTER/USD | 29.459 | 1.989 | +0.20% | 1.51x |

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

- Persisted scans: 3703; predictions: 34821; observations: 2242455.
- Matured sampled outcomes across 1/6/24/48h: 98240; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 649 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48609834800 · **Generation:** 3703 · **Legacy run:** 48609834800
**Main quote time:** 2026-12-10T18:00:08.710091+00:00 · **Legacy report time:** 2026-12-10T18:00:49.871405+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.04575 | 81.82 | -0.89% | 2.66x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |
| 2 | CAP/USD | 0.099251 | 71.87 | +0.19% | 0.41x | MODERATE 46/100 | VERY_HIGH 82/100 | Watch |
| 3 | APE/USD | 0.05215 | 67.88 | +0.75% | 0.88x | MODERATE 54/100 | VERY_HIGH 79/100 | Watch |
| 4 | XTEN/USD | 0.159 | 66.43 | -0.06% | 0.30x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |
| 5 | GRASS/USD | 0.2965 | 60.95 | +0.03% | 1.00x | MODERATE 50/100 | VERY_HIGH 73/100 | Watch |
| 6 | JTO/USD | 0.1596 | 52.96 | +0.27% | 0.96x | MODERATE 51/100 | VERY_HIGH 80/100 | Watch |
| 7 | ALGO/USD | 0.09562 | 52.42 | -0.23% | 0.77x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 8 | FET/USD | 0.0894 | 45.06 | -0.78% | 0.68x | WEAK 18/100 | EXTREME 88/100 | Do nothing |
| 9 | AAVE/USD | 93.08 | 40.67 | +0.38% | 0.37x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 10 | PEARL/USD | 1.4616 | 38.73 | -0.03% | 0.87x | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing |
| 11 | DGAI/USD | 0.77348 | 36.03 | -0.03% | 1.11x | WEAK 18/100 | VERY_HIGH 80/100 | Do nothing |
| 12 | LIGHTER/USD | 1.989 | 35.53 | +0.20% | 1.51x | MODERATE 58/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
