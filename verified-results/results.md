# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T05:30:10.728162+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51731576960
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a78665b48505606f538fcf64eed320769eb26645 (atomic ledger/results publication)
**Ledger generation:** 5347 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03845 | 87.955 | 89.311 | +5.89% | +0.42% | 0.66x | 2.6 | 2026-12-25T05:30:03.422814+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1349 | 83.783 | 69.523 | +3.13% | -0.15% | 7.53x | 14.8 | 2026-12-25T05:30:03.422814+00:00 | Not calibrated | MODERATE 67/100 | HIGH 67/100 | Watch | WATCH |
| 3 | ANTS/USD | 0.5339 | 82.054 | 74.947 | +7.49% | +1.64% | 0.89x | 5.6 | 2026-12-25T05:30:03.422814+00:00 | Not calibrated | STRONG 71/100 | HIGH 67/100 | Watch | WATCH |
| 4 | XBT/USD | 49694 | 67.261 | 62.263 | +1.04% | +0.34% | 1.33x | 0.0 | 2026-12-25T05:30:03.422814+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ADA/USD | 0.1321 | 67.176 | 53.874 | +0.84% | +0.23% | 2.21x | 0.1 | 2026-12-25T05:30:03.422814+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XLM/USD | 0.120195 | 63.744 | 52.730 | +0.28% | +0.17% | 2.01x | 0.2 | 2026-12-25T05:30:03.422814+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1571.48 | 60.291 | 59.934 | +0.71% | +0.22% | 0.93x | 0.1 | 2026-12-25T05:30:03.422814+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XMR/USD | 388.63 | 56.727 | 59.290 | +1.16% | +0.06% | 0.71x | 7.7 | 2026-12-25T05:30:03.422814+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SOL/USD | 61.61 | 55.070 | 58.993 | +0.69% | +0.18% | 0.52x | 1.6 | 2026-12-25T05:30:03.422814+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XRP/USD | 0.81588 | 54.367 | 59.637 | +0.67% | +0.27% | 0.34x | 0.1 | 2026-12-25T05:30:03.422814+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0503132 | 53.089 | 56.917 | +0.28% | +0.33% | 0.45x | 0.0 | 2026-12-25T05:30:03.422814+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ZEC/USD | 811.47 | 47.873 | 55.579 | +0.41% | -0.06% | 0.26x | 4.6 | 2026-12-25T05:30:03.422814+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 89.311 | 0.03845 | +0.42% | 0.66x |
| 2 | ANTS/USD | 74.947 | 0.5339 | +1.64% | 0.89x |
| 3 | ENA/USD | 69.523 | 0.1349 | -0.15% | 7.53x |
| 4 | XBT/USD | 62.263 | 49694 | +0.34% | 1.33x |
| 5 | ETH/USD | 59.934 | 1571.48 | +0.22% | 0.93x |
| 6 | XRP/USD | 59.637 | 0.81588 | +0.27% | 0.34x |
| 7 | XMR/USD | 59.290 | 388.63 | +0.06% | 0.71x |
| 8 | SOL/USD | 58.993 | 61.61 | +0.18% | 0.52x |
| 9 | XDG/USD | 56.917 | 0.0503132 | +0.33% | 0.45x |
| 10 | ZEC/USD | 55.579 | 811.47 | -0.06% | 0.26x |
| 11 | ADA/USD | 53.874 | 0.1321 | +0.23% | 2.21x |
| 12 | XLM/USD | 52.730 | 0.120195 | +0.17% | 2.01x |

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

- Persisted scans: 5347; predictions: 51862; observations: 3229051.
- Matured sampled outcomes across 1/6/24/48h: 154173; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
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

**Writer:** 51731576960 · **Generation:** 5347 · **Legacy run:** 51731576960
**Main quote time:** 2026-12-25T05:30:10.728162+00:00 · **Legacy report time:** 2026-12-25T05:30:31.650994+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03845 | 87.95 | +0.42% | 0.66x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 2 | ENA/USD | 0.1349 | 83.78 | -0.15% | 7.53x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 3 | ANTS/USD | 0.5339 | 82.05 | +1.64% | 0.89x | STRONG 71/100 | HIGH 67/100 | Watch |
| 4 | XBT/USD ⭐ | 49694 | 67.26 | +0.34% | 1.33x | STRONG 89/100 | HIGH 55/100 | Watch |
| 5 | ADA/USD | 0.1321 | 67.18 | +0.23% | 2.21x | STRONG 89/100 | HIGH 55/100 | Watch |
| 6 | XLM/USD | 0.120195 | 63.74 | +0.17% | 2.01x | STRONG 77/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD | 1571.48 | 60.29 | +0.22% | 0.93x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 8 | XMR/USD | 388.63 | 56.73 | +0.06% | 0.71x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 9 | SOL/USD | 61.61 | 55.07 | +0.18% | 0.52x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 10 | XRP/USD | 0.81588 | 54.37 | +0.27% | 0.34x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 11 | XDG/USD | 0.0503132 | 53.09 | +0.33% | 0.45x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | ZEC/USD | 811.47 | 47.87 | -0.06% | 0.26x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.08492 | 75.53 | +0.46% | 1.24x | 6550 | STRONG 73/100 | HIGH 67/100 | Watch |
| 2 | XBT/USD ⭐ | 49706.3 | 67.07 | +0.34% | 1.33x | 170893 | STRONG 89/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
