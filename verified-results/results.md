# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T19:16:13.534891+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47405338698
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 4e87dfe8e02f1bf09d3804f36e6866da7af8afe9 (atomic ledger/results publication)
**Ledger generation:** 3034 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 601; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 22.97 | 83.460 | 48.436 | +1.33% | +4.00% | 3.29x | 24.4 | 2026-12-04T19:16:09.317091+00:00 | Not calibrated | STRONG 87/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | ARB/USD | 0.1234 | 79.757 | 58.130 | +2.83% | +2.39% | 1.97x | 8.1 | 2026-12-04T19:16:09.317091+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XDC/USD | 0.0257 | 73.078 | 78.507 | +7.08% | +0.63% | 0.14x | 15.6 | 2026-12-04T19:16:09.317091+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 2.8415 | 70.988 | 68.696 | +10.82% | -0.10% | 1.28x | 19.7 | 2026-12-04T19:16:09.317091+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | XAUT/USD | 3758.4 | 70.784 | 53.647 | +1.38% | +0.43% | 6.92x | 0.3 | 2026-12-04T19:16:09.317091+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ZEC/USD | 948.89 | 66.511 | 56.300 | +0.59% | +2.17% | 0.93x | 5.7 | 2026-12-04T19:16:09.317091+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 7 | PAXG/USD | 3754.8 | 58.170 | 58.743 | +1.24% | +0.47% | 0.71x | 1.3 | 2026-12-04T19:16:09.317091+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | WIF/USD | 0.1377 | 43.087 | 38.725 | +2.00% | +2.15% | 0.36x | 14.6 | 2026-12-04T19:16:09.317091+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | MEGA/USD | 0.03816 | 35.346 | 34.108 | +3.61% | +1.68% | 0.28x | 44.7 | 2026-12-04T19:16:09.317091+00:00 | Not calibrated | WEAK 33/100 | EXTREME 100/100 | Do nothing | WATCH |
| 10 | MORPHO/USD | 1.62683 | 29.309 | 25.631 | +0.76% | +2.17% | 0.28x | 28.0 | 2026-12-04T19:16:09.317091+00:00 | Not calibrated | WEAK 35/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 78.507 | 0.0257 | +0.63% | 0.14x |
| 2 | PIEVERSE/USD | 68.696 | 2.8415 | -0.10% | 1.28x |
| 3 | PAXG/USD | 58.743 | 3754.8 | +0.47% | 0.71x |
| 4 | ARB/USD | 58.130 | 0.1234 | +2.39% | 1.97x |
| 5 | ZEC/USD | 56.300 | 948.89 | +2.17% | 0.93x |
| 6 | XAUT/USD | 53.647 | 3758.4 | +0.43% | 6.92x |
| 7 | VVV/USD | 48.436 | 22.97 | +4.00% | 3.29x |
| 8 | WIF/USD | 38.725 | 0.1377 | +2.15% | 0.36x |
| 9 | MEGA/USD | 34.108 | 0.03816 | +1.68% | 0.28x |
| 10 | MORPHO/USD | 25.631 | 1.62683 | +2.17% | 0.28x |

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

- Persisted scans: 3034; predictions: 27616; observations: 1840164.
- Matured sampled outcomes across 1/6/24/48h: 76145; gap abstentions: 30366. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47405338698 · **Generation:** 3034 · **Legacy run:** 47405338698
**Main quote time:** 2026-12-04T19:16:13.534891+00:00 · **Legacy report time:** 2026-12-04T19:16:45.218490+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 22.97 | 83.46 | +4.00% | 3.29x | STRONG 97/100 | VERY_HIGH 77/100 | Watch |
| 2 | ARB/USD ⭐ | 0.1234 | 79.76 | +2.39% | 1.97x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | XDC/USD | 0.0257 | 73.08 | +0.63% | 0.14x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 4 | PIEVERSE/USD | 2.8415 | 70.99 | -0.10% | 1.28x | WEAK 40/100 | VERY_HIGH 72/100 | Watch |
| 5 | XAUT/USD ⭐ | 3758.4 | 70.78 | +0.43% | 6.92x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ZEC/USD | 948.89 | 66.51 | +2.17% | 0.93x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 7 | PAXG/USD | 3754.8 | 58.17 | +0.47% | 0.71x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 8 | WIF/USD | 0.1377 | 43.09 | +2.15% | 0.36x | MODERATE 47/100 | VERY_HIGH 81/100 | Watch |
| 9 | MEGA/USD | 0.03816 | 35.35 | +1.68% | 0.28x | WEAK 33/100 | EXTREME 100/100 | Do nothing |
| 10 | MORPHO/USD | 1.62683 | 29.31 | +2.17% | 0.28x | WEAK 35/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.136 | 75.73 | +4.00% | 3.29x | 9756 | STRONG 93/100 | VERY_HIGH 77/100 | Watch |
| 2 | ARB/USD ⭐ | 0.1234 | 74.44 | +2.39% | 1.97x | 3306 | STRONG 87/100 | HIGH 61/100 | Consider small entry |
| 3 | XAUT/USD ⭐ | 3758.7 | 70.91 | +0.43% | 6.92x | 4677 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** VVV/USD, ARB/USD, XAUT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
