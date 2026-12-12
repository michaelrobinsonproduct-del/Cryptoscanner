# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T21:20:59.582543+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49027093078
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 06892d1dddde9034416b5f8faa41f75629ec7e77 (atomic ledger/results publication)
**Ledger generation:** 3939 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.78 | 74.079 | 60.280 | +0.76% | -0.04% | 2.40x | 0.1 | 2026-12-12T21:20:51.270040+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | DGAI/USD | 0.82069 | 73.426 | 72.130 | +6.86% | -0.08% | 1.17x | 34.0 | 2026-12-12T21:20:51.270040+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 3 | FLR/USD | 0.004334 | 71.673 | 74.316 | +8.00% | -0.85% | 1.16x | 4.6 | 2026-12-12T21:20:51.270040+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 4 | LTC/USD | 39.67 | 65.869 | 70.765 | +2.61% | -0.30% | 0.66x | 5.0 | 2026-12-12T21:20:51.270040+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XBT/USD | 47838.6 | 63.464 | 68.501 | +1.93% | +0.00% | 0.49x | 0.0 | 2026-12-12T21:20:51.270040+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | TAO/USD | 147.5819 | 61.788 | 49.129 | +0.59% | -0.47% | 16.07x | 0.0 | 2026-12-12T21:20:51.270040+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 7 | MON/USD | 0.00714 | 61.360 | 70.719 | +9.85% | -1.11% | 0.62x | 28.1 | 2026-12-12T21:20:51.270040+00:00 | Not calibrated | WEAK 26/100 | EXTREME 92/100 | Do nothing | WATCH |
| 8 | AAVE/USD | 89.73 | 59.721 | 44.944 | +1.45% | -0.04% | 2.57x | 5.6 | 2026-12-12T21:20:51.270040+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ETH/USD | 1462.47 | 56.777 | 61.571 | +0.94% | -0.04% | 0.54x | 0.1 | 2026-12-12T21:20:51.270040+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | SOL/USD | 57.44 | 55.488 | 55.962 | +0.26% | -0.10% | 1.00x | 1.7 | 2026-12-12T21:20:51.270040+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 11 | SENT/USD | 0.026655 | 55.339 | 52.920 | +3.18% | -0.11% | 1.30x | 0.4 | 2026-12-12T21:20:51.270040+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | JUP/USD | 0.20454 | 53.427 | 59.267 | +4.73% | -0.67% | 0.75x | 14.2 | 2026-12-12T21:20:51.270040+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FLR/USD | 74.316 | 0.004334 | -0.85% | 1.16x |
| 2 | DGAI/USD | 72.130 | 0.82069 | -0.08% | 1.17x |
| 3 | LTC/USD | 70.765 | 39.67 | -0.30% | 0.66x |
| 4 | MON/USD | 70.719 | 0.00714 | -1.11% | 0.62x |
| 5 | XBT/USD | 68.501 | 47838.6 | +0.00% | 0.49x |
| 6 | ETH/USD | 61.571 | 1462.47 | -0.04% | 0.54x |
| 7 | XRP/USD | 60.280 | 0.78 | -0.04% | 2.40x |
| 8 | JUP/USD | 59.267 | 0.20454 | -0.67% | 0.75x |
| 9 | SOL/USD | 55.962 | 57.44 | -0.10% | 1.00x |
| 10 | SENT/USD | 52.920 | 0.026655 | -0.11% | 1.30x |
| 11 | TAO/USD | 49.129 | 147.5819 | -0.47% | 16.07x |
| 12 | AAVE/USD | 44.944 | 89.73 | -0.04% | 2.57x |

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

- Persisted scans: 3939; predictions: 37505; observations: 2383634.
- Matured sampled outcomes across 1/6/24/48h: 109138; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49027093078 · **Generation:** 3939 · **Legacy run:** 49027093078
**Main quote time:** 2026-12-12T21:20:59.582543+00:00 · **Legacy report time:** 2026-12-12T21:21:39.110913+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD | 0.78 | 74.08 | -0.04% | 2.40x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | DGAI/USD | 0.82069 | 73.43 | -0.08% | 1.17x | WEAK 37/100 | VERY_HIGH 80/100 | Watch |
| 3 | FLR/USD | 0.004334 | 71.67 | -0.85% | 1.16x | MODERATE 46/100 | VERY_HIGH 80/100 | Watch |
| 4 | LTC/USD | 39.67 | 65.87 | -0.30% | 0.66x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 5 | XBT/USD | 47838.6 | 63.46 | +0.00% | 0.49x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 6 | TAO/USD | 147.5819 | 61.79 | -0.47% | 16.07x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 7 | MON/USD | 0.00714 | 61.36 | -1.11% | 0.62x | WEAK 26/100 | EXTREME 92/100 | Do nothing |
| 8 | AAVE/USD | 89.73 | 59.72 | -0.04% | 2.57x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 9 | ETH/USD | 1462.47 | 56.78 | -0.04% | 0.54x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | SOL/USD | 57.44 | 55.49 | -0.10% | 1.00x | WEAK 38/100 | HIGH 68/100 | Watch |
| 11 | SENT/USD | 0.026655 | 55.34 | -0.11% | 1.30x | WEAK 38/100 | VERY_HIGH 73/100 | Watch |
| 12 | JUP/USD | 0.20454 | 53.43 | -0.67% | 0.75x | WEAK 27/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD | 128.58 | 82.58 | +1.15% | 1.28x | 6142 | STRONG 71/100 | HIGH 61/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
