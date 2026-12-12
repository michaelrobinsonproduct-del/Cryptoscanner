# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T21:06:01.692754+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49025562901
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5ac943acaf11c54c64d279ffa386073cccdc6794 (atomic ledger/results publication)
**Ledger generation:** 3938 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FLR/USD | 0.004371 | 85.759 | 73.182 | +8.92% | +0.53% | 1.99x | 6.9 | 2026-12-12T21:05:52.909163+00:00 | Not calibrated | STRONG 88/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | QNT/USD | 126.57 | 81.396 | 82.709 | +11.15% | +0.95% | 0.40x | 9.5 | 2026-12-12T21:05:52.909163+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | MON/USD | 0.0072 | 81.319 | 70.444 | +10.77% | +1.98% | 1.10x | 27.8 | 2026-12-12T21:05:52.909163+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | XBT/USD | 47828.3 | 77.808 | 68.347 | +1.91% | +0.07% | 1.91x | 0.0 | 2026-12-12T21:05:52.909163+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TNSR/USD | 0.01635 | 77.744 | 66.715 | +10.55% | -0.79% | 15.83x | 18.3 | 2026-12-12T21:05:52.909163+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | JUP/USD | 0.20667 | 69.985 | 67.926 | +5.82% | +0.12% | 1.15x | 12.1 | 2026-12-12T21:05:52.909163+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | LTC/USD | 39.73 | 69.329 | 71.858 | +2.77% | +0.58% | 0.46x | 5.0 | 2026-12-12T21:05:52.909163+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XRP/USD | 0.78098 | 67.138 | 61.166 | +0.89% | -0.16% | 1.68x | 0.1 | 2026-12-12T21:05:52.909163+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 9 | DGAI/USD | 0.82259 | 66.593 | 71.325 | +7.11% | -0.28% | 0.67x | 35.8 | 2026-12-12T21:05:52.909163+00:00 | Not calibrated | WEAK 23/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | BNB/USD | 450.76 | 57.205 | 42.238 | +1.18% | -0.01% | 4.39x | 1.8 | 2026-12-12T21:05:52.909163+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 11 | TAO/USD | 148.275 | 55.803 | 48.880 | +1.06% | +0.07% | 1.66x | 3.1 | 2026-12-12T21:05:52.909163+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 12 | ETH/USD | 1463.41 | 55.639 | 62.025 | +1.01% | -0.00% | 0.36x | 0.1 | 2026-12-12T21:05:52.909163+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | QNT/USD | 82.709 | 126.57 | +0.95% | 0.40x |
| 2 | FLR/USD | 73.182 | 0.004371 | +0.53% | 1.99x |
| 3 | LTC/USD | 71.858 | 39.73 | +0.58% | 0.46x |
| 4 | DGAI/USD | 71.325 | 0.82259 | -0.28% | 0.67x |
| 5 | MON/USD | 70.444 | 0.0072 | +1.98% | 1.10x |
| 6 | XBT/USD | 68.347 | 47828.3 | +0.07% | 1.91x |
| 7 | JUP/USD | 67.926 | 0.20667 | +0.12% | 1.15x |
| 8 | TNSR/USD | 66.715 | 0.01635 | -0.79% | 15.83x |
| 9 | ETH/USD | 62.025 | 1463.41 | -0.00% | 0.36x |
| 10 | XRP/USD | 61.166 | 0.78098 | -0.16% | 1.68x |
| 11 | TAO/USD | 48.880 | 148.275 | +0.07% | 1.66x |
| 12 | BNB/USD | 42.238 | 450.76 | -0.01% | 4.39x |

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

- Persisted scans: 3938; predictions: 37493; observations: 2383032.
- Matured sampled outcomes across 1/6/24/48h: 109098; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 868 (sampled only; not a success-rate estimate).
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

**Writer:** 49025562901 · **Generation:** 3938 · **Legacy run:** 49025562901
**Main quote time:** 2026-12-12T21:06:01.692754+00:00 · **Legacy report time:** 2026-12-12T21:06:40.958127+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FLR/USD ⭐ | 0.004371 | 85.76 | +0.53% | 1.99x | STRONG 98/100 | HIGH 67/100 | Consider small entry |
| 2 | QNT/USD | 126.57 | 81.40 | +0.95% | 0.40x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 3 | MON/USD ⭐ | 0.0072 | 81.32 | +1.98% | 1.10x | STRONG 76/100 | VERY_HIGH 74/100 | Watch |
| 4 | XBT/USD ⭐ | 47828.3 | 77.81 | +0.07% | 1.91x | STRONG 84/100 | HIGH 55/100 | Watch |
| 5 | TNSR/USD | 0.01635 | 77.74 | -0.79% | 15.83x | MODERATE 64/100 | VERY_HIGH 79/100 | Watch |
| 6 | JUP/USD ⭐ | 0.20667 | 69.99 | +0.12% | 1.15x | MODERATE 65/100 | VERY_HIGH 73/100 | Watch |
| 7 | LTC/USD | 39.73 | 69.33 | +0.58% | 0.46x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 8 | XRP/USD | 0.78098 | 67.14 | -0.16% | 1.68x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 9 | DGAI/USD | 0.82259 | 66.59 | -0.28% | 0.67x | WEAK 23/100 | EXTREME 88/100 | Do nothing |
| 10 | BNB/USD | 450.76 | 57.20 | -0.01% | 4.39x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 11 | TAO/USD | 148.275 | 55.80 | +0.07% | 1.66x | MODERATE 63/100 | HIGH 55/100 | Watch |
| 12 | ETH/USD | 1463.41 | 55.64 | -0.00% | 0.36x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00717 | 81.93 | +1.98% | 1.10x | 5121 | STRONG 76/100 | VERY_HIGH 74/100 | Watch |
| 2 | XBT/USD ⭐ | 47845.1 | 79.14 | +0.07% | 1.91x | 117307 | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | FLR/USD ⭐ | 0.004364 | 73.96 | +0.53% | 1.99x | 2332 | STRONG 87/100 | VERY_HIGH 73/100 | Watch |
| 4 | JUP/USD ⭐ | 0.2066 | 65.75 | +0.12% | 1.15x | 1781 | MODERATE 63/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** FLR/USD, MON/USD, XBT/USD, JUP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
