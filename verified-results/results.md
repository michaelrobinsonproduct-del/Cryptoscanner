# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T21:40:55.747995+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48652885941
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7a2f68301fb66ec8c9c71d4c1e48daec5de184b5 (atomic ledger/results publication)
**Ledger generation:** 3723 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10146 | 106.554 | 97.103 | +7.86% | -1.11% | 4.04x | 3.9 | 2026-12-10T21:40:51.364843+00:00 | Not calibrated | STRONG 80/100 | HIGH 65/100 | Watch | WATCH |
| 2 | CAP/USD | 0.100325 | 98.558 | 83.617 | +7.72% | -0.01% | 3.74x | 3.7 | 2026-12-10T21:40:51.364843+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 3 | GRASS/USD | 0.3088 | 69.813 | 67.891 | +9.04% | +0.79% | 0.80x | 25.9 | 2026-12-10T21:40:51.364843+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | WIF/USD | 0.117 | 51.243 | 34.527 | +1.12% | +0.34% | 3.37x | 8.5 | 2026-12-10T21:40:51.364843+00:00 | Not calibrated | STRONG 81/100 | HIGH 67/100 | Watch | WATCH |
| 5 | LCX/USD | 0.0275 | 51.136 | 51.197 | +5.77% | +0.55% | 0.72x | 40.1 | 2026-12-10T21:40:51.364843+00:00 | Not calibrated | WEAK 41/100 | EXTREME 100/100 | Do nothing | WATCH |
| 6 | APE/USD | 0.05126 | 50.520 | 62.632 | +5.39% | -0.58% | 0.08x | 15.6 | 2026-12-10T21:40:51.364843+00:00 | Not calibrated | WEAK 25/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | LTC/USD | 35.99 | 49.392 | 55.366 | +0.25% | -0.17% | 0.49x | 2.8 | 2026-12-10T21:40:51.364843+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | PEARL/USD | 1.454 | 41.871 | 31.429 | +1.07% | +1.21% | 1.44x | 17.2 | 2026-12-10T21:40:51.364843+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |
| 9 | FET/USD | 0.0891 | 38.859 | 47.959 | +2.53% | -0.22% | 0.20x | 22.4 | 2026-12-10T21:40:51.364843+00:00 | Not calibrated | WEAK 14/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 97.103 | 0.10146 | -1.11% | 4.04x |
| 2 | CAP/USD | 83.617 | 0.100325 | -0.01% | 3.74x |
| 3 | GRASS/USD | 67.891 | 0.3088 | +0.79% | 0.80x |
| 4 | APE/USD | 62.632 | 0.05126 | -0.58% | 0.08x |
| 5 | LTC/USD | 55.366 | 35.99 | -0.17% | 0.49x |
| 6 | LCX/USD | 51.197 | 0.0275 | +0.55% | 0.72x |
| 7 | FET/USD | 47.959 | 0.0891 | -0.22% | 0.20x |
| 8 | WIF/USD | 34.527 | 0.117 | +0.34% | 3.37x |
| 9 | PEARL/USD | 31.429 | 1.454 | +1.21% | 1.44x |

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

- Persisted scans: 3723; predictions: 35021; observations: 2254298.
- Matured sampled outcomes across 1/6/24/48h: 99156; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 652 (sampled only; not a success-rate estimate).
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

**Writer:** 48652885941 · **Generation:** 3723 · **Legacy run:** 48652885941
**Main quote time:** 2026-12-10T21:40:55.747995+00:00 · **Legacy report time:** 2026-12-10T21:41:45.890052+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10146 | 106.55 | -1.11% | 4.04x | STRONG 80/100 | HIGH 65/100 | Watch |
| 2 | CAP/USD | 0.100325 | 98.56 | -0.01% | 3.74x | STRONG 79/100 | HIGH 61/100 | Watch |
| 3 | GRASS/USD | 0.3088 | 69.81 | +0.79% | 0.80x | MODERATE 55/100 | VERY_HIGH 79/100 | Watch |
| 4 | WIF/USD ⭐ | 0.117 | 51.24 | +0.34% | 3.37x | STRONG 91/100 | HIGH 67/100 | Consider small entry |
| 5 | LCX/USD | 0.0275 | 51.14 | +0.55% | 0.72x | WEAK 41/100 | EXTREME 100/100 | Do nothing |
| 6 | APE/USD | 0.05126 | 50.52 | -0.58% | 0.08x | WEAK 25/100 | EXTREME 87/100 | Do nothing |
| 7 | LTC/USD | 35.99 | 49.39 | -0.17% | 0.49x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | PEARL/USD ⭐ | 1.454 | 41.87 | +1.21% | 1.44x | STRONG 71/100 | HIGH 66/100 | Watch |
| 9 | FET/USD | 0.0891 | 38.86 | -0.22% | 0.20x | WEAK 14/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.4531 | 41.01 | +1.21% | 1.44x | 3244 | STRONG 76/100 | HIGH 60/100 | Watch |
| 2 | WIF/USD ⭐ | 0.117 | 30.71 | +0.34% | 3.37x | 916 | STRONG 75/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** WIF/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
