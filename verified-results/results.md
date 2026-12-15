# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T05:47:35.556083+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49473436186
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4480a15bd965ea129d85b48c2ba9c44ff00b0106 (atomic ledger/results publication)
**Ledger generation:** 4212 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00766 | 62.561 | 66.370 | +5.36% | -0.39% | 0.81x | 26.1 | 2026-12-15T05:47:29.849970+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 2 | QNT/USD | 114.66 | 61.054 | 63.496 | +3.12% | -0.03% | 0.77x | 5.2 | 2026-12-15T05:47:29.849970+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 3 | TRUST/USD | 0.08467 | 52.231 | 56.661 | +4.12% | -1.01% | 1.06x | 9.5 | 2026-12-15T05:47:29.849970+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 4 | XAUT/USD | 3675.6 | 51.952 | 37.699 | +0.78% | -0.15% | 9.65x | 1.6 | 2026-12-15T05:47:29.849970+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.09302 | 51.117 | 53.517 | +2.22% | +0.17% | 0.67x | 10.8 | 2026-12-15T05:47:29.849970+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1004 | 49.793 | 44.776 | +0.90% | -0.30% | 1.65x | 10.0 | 2026-12-15T05:47:29.849970+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SAPIEN/USD | 0.03994 | 45.892 | 53.609 | +3.96% | -4.54% | 5.33x | 12.5 | 2026-12-15T05:47:29.849970+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | NIGHT/USD | 0.03461 | 45.829 | 49.648 | +0.58% | -0.09% | 0.66x | 2.9 | 2026-12-15T05:47:29.849970+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | FET/USD | 0.0827 | 24.698 | 29.311 | +0.98% | -0.24% | 0.66x | 24.2 | 2026-12-15T05:47:29.849970+00:00 | Not calibrated | WEAK 7/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 66.370 | 0.00766 | -0.39% | 0.81x |
| 2 | QNT/USD | 63.496 | 114.66 | -0.03% | 0.77x |
| 3 | TRUST/USD | 56.661 | 0.08467 | -1.01% | 1.06x |
| 4 | SAPIEN/USD | 53.609 | 0.03994 | -4.54% | 5.33x |
| 5 | ALGO/USD | 53.517 | 0.09302 | +0.17% | 0.67x |
| 6 | NIGHT/USD | 49.648 | 0.03461 | -0.09% | 0.66x |
| 7 | ENA/USD | 44.776 | 0.1004 | -0.30% | 1.65x |
| 8 | XAUT/USD | 37.699 | 3675.6 | -0.15% | 9.65x |
| 9 | FET/USD | 29.311 | 0.0827 | -0.24% | 0.66x |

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

- Persisted scans: 4212; predictions: 40481; observations: 2547970.
- Matured sampled outcomes across 1/6/24/48h: 120840; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 979 (sampled only; not a success-rate estimate).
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

**Writer:** 49473436186 · **Generation:** 4212 · **Legacy run:** 49473436186
**Main quote time:** 2026-12-15T05:47:35.556083+00:00 · **Legacy report time:** 2026-12-15T05:47:57.141067+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00766 | 62.56 | -0.39% | 0.81x | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing |
| 2 | QNT/USD | 114.66 | 61.05 | -0.03% | 0.77x | WEAK 36/100 | HIGH 68/100 | Watch |
| 3 | TRUST/USD | 0.08467 | 52.23 | -1.01% | 1.06x | WEAK 36/100 | VERY_HIGH 77/100 | Watch |
| 4 | XAUT/USD | 3675.6 | 51.95 | -0.15% | 9.65x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 5 | ALGO/USD | 0.09302 | 51.12 | +0.17% | 0.67x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 6 | ENA/USD | 0.1004 | 49.79 | -0.30% | 1.65x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 7 | SAPIEN/USD | 0.03994 | 45.89 | -4.54% | 5.33x | MODERATE 48/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | NIGHT/USD | 0.03461 | 45.83 | -0.09% | 0.66x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | FET/USD | 0.0827 | 24.70 | -0.24% | 0.66x | WEAK 7/100 | EXTREME 93/100 | Do nothing |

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
