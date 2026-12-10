# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T18:29:44.510667+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48615841289
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 30086a17cb08fe6732702b63e93185f70adccbe7 (atomic ledger/results publication)
**Ledger generation:** 3706 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 589; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GRASS/USD | 0.2985 | 86.053 | 67.709 | +5.40% | +0.67% | 3.92x | 10.1 | 2026-12-10T18:29:35.202257+00:00 | Not calibrated | STRONG 93/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | XTEN/USD | 0.1591 | 76.493 | 73.737 | +11.03% | -0.31% | 1.43x | 6.3 | 2026-12-10T18:29:35.202257+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 3 | CAP/USD | 0.098616 | 65.523 | 75.138 | +5.88% | -0.55% | 0.31x | 18.1 | 2026-12-10T18:29:35.202257+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 4 | APE/USD | 0.05106 | 59.116 | 56.901 | +4.98% | -2.25% | 2.35x | 21.5 | 2026-12-10T18:29:35.202257+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | ALGO/USD | 0.09655 | 58.101 | 64.143 | +2.64% | +0.12% | 0.33x | 4.1 | 2026-12-10T18:29:35.202257+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PIEVERSE/USD | 4.4351 | 57.233 | 42.549 | +2.35% | -0.06% | 16.10x | 13.1 | 2026-12-10T18:29:35.202257+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | STRK/USD | 0.04441 | 49.732 | 57.913 | +3.09% | -0.68% | 0.52x | 13.5 | 2026-12-10T18:29:35.202257+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | FET/USD | 0.0896 | 48.631 | 53.735 | +3.11% | +0.45% | 0.27x | 22.4 | 2026-12-10T18:29:35.202257+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | JTO/USD | 0.15918 | 46.387 | 52.585 | +3.63% | +0.38% | 0.19x | 7.6 | 2026-12-10T18:29:35.202257+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | XPL/USD | 0.02517 | 42.904 | 46.628 | +2.44% | -0.60% | 0.93x | 8.0 | 2026-12-10T18:29:35.202257+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 11 | PEARL/USD | 1.4604 | 39.952 | 31.788 | +1.52% | +0.27% | 1.68x | 23.3 | 2026-12-10T18:29:35.202257+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 12 | AAVE/USD | 93.21 | 39.558 | 45.806 | +0.59% | +0.06% | 0.34x | 4.3 | 2026-12-10T18:29:35.202257+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 75.138 | 0.098616 | -0.55% | 0.31x |
| 2 | XTEN/USD | 73.737 | 0.1591 | -0.31% | 1.43x |
| 3 | GRASS/USD | 67.709 | 0.2985 | +0.67% | 3.92x |
| 4 | ALGO/USD | 64.143 | 0.09655 | +0.12% | 0.33x |
| 5 | STRK/USD | 57.913 | 0.04441 | -0.68% | 0.52x |
| 6 | APE/USD | 56.901 | 0.05106 | -2.25% | 2.35x |
| 7 | FET/USD | 53.735 | 0.0896 | +0.45% | 0.27x |
| 8 | JTO/USD | 52.585 | 0.15918 | +0.38% | 0.19x |
| 9 | XPL/USD | 46.628 | 0.02517 | -0.60% | 0.93x |
| 10 | AAVE/USD | 45.806 | 93.21 | +0.06% | 0.34x |
| 11 | PIEVERSE/USD | 42.549 | 4.4351 | -0.06% | 16.10x |
| 12 | PEARL/USD | 31.788 | 1.4604 | +0.27% | 1.68x |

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

- Persisted scans: 3706; predictions: 34857; observations: 2244222.
- Matured sampled outcomes across 1/6/24/48h: 98337; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 649 (sampled only; not a success-rate estimate).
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

**Writer:** 48615841289 · **Generation:** 3706 · **Legacy run:** 48615841289
**Main quote time:** 2026-12-10T18:29:44.510667+00:00 · **Legacy report time:** 2026-12-10T18:30:25.523587+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD | 0.2985 | 86.05 | +0.67% | 3.92x | STRONG 93/100 | HIGH 66/100 | Consider small entry |
| 2 | XTEN/USD | 0.1591 | 76.49 | -0.31% | 1.43x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 3 | CAP/USD | 0.098616 | 65.52 | -0.55% | 0.31x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 4 | APE/USD | 0.05106 | 59.12 | -2.25% | 2.35x | MODERATE 50/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | ALGO/USD | 0.09655 | 58.10 | +0.12% | 0.33x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 6 | PIEVERSE/USD | 4.4351 | 57.23 | -0.06% | 16.10x | MODERATE 54/100 | VERY_HIGH 72/100 | Watch |
| 7 | STRK/USD | 0.04441 | 49.73 | -0.68% | 0.52x | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | FET/USD | 0.0896 | 48.63 | +0.45% | 0.27x | WEAK 44/100 | VERY_HIGH 82/100 | Watch |
| 9 | JTO/USD | 0.15918 | 46.39 | +0.38% | 0.19x | MODERATE 53/100 | VERY_HIGH 82/100 | Watch |
| 10 | XPL/USD | 0.02517 | 42.90 | -0.60% | 0.93x | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing |
| 11 | PEARL/USD | 1.4604 | 39.95 | +0.27% | 1.68x | MODERATE 55/100 | VERY_HIGH 72/100 | Watch |
| 12 | AAVE/USD | 93.21 | 39.56 | +0.06% | 0.34x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |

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
