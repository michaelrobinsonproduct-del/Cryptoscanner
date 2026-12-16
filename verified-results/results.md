# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T02:04:13.458231+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49697519412
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ea957b9c16f75f854aa3c355ea8c9cf515c3a59d (atomic ledger/results publication)
**Ledger generation:** 4322 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 41.52 | 77.853 | 69.482 | +2.24% | +0.90% | 1.38x | 2.4 | 2026-12-16T02:04:07.673157+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ZRX/USD | 0.06733 | 68.595 | 58.478 | +8.04% | +1.56% | 1.23x | 35.5 | 2026-12-16T02:04:07.673157+00:00 | Not calibrated | MODERATE 54/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | XMR/USD | 350.73 | 67.764 | 55.282 | +0.41% | -0.50% | 9.43x | 5.1 | 2026-12-16T02:04:07.673157+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5369 | 67.612 | 63.188 | +1.44% | +0.81% | 1.04x | 3.7 | 2026-12-16T02:04:07.673157+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ETH/USD | 1391.69 | 65.511 | 60.138 | +0.91% | +0.35% | 1.36x | 2.4 | 2026-12-16T02:04:07.673157+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 55.29 | 59.528 | 60.097 | +0.86% | +0.46% | 0.72x | 1.8 | 2026-12-16T02:04:07.673157+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XBT/USD | 44717.1 | 58.061 | 62.559 | +1.08% | +0.28% | 0.41x | 0.0 | 2026-12-16T02:04:07.673157+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.3637 | 57.543 | 62.497 | +1.40% | +0.38% | 0.32x | 4.6 | 2026-12-16T02:04:07.673157+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ZEC/USD | 625.51 | 57.030 | 62.256 | +1.38% | +0.78% | 0.09x | 4.8 | 2026-12-16T02:04:07.673157+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | BNB/USD | 431.3 | 56.981 | 54.655 | +0.28% | +0.34% | 1.06x | 1.6 | 2026-12-16T02:04:07.673157+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XRP/USD | 0.74342 | 55.719 | 57.384 | +0.41% | +0.29% | 0.69x | 0.9 | 2026-12-16T02:04:07.673157+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TAO/USD | 145.8685 | 55.166 | 58.100 | +1.01% | +0.41% | 0.50x | 7.9 | 2026-12-16T02:04:07.673157+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 69.482 | 41.52 | +0.90% | 1.38x |
| 2 | SUI/USD | 63.188 | 0.5369 | +0.81% | 1.04x |
| 3 | XBT/USD | 62.559 | 44717.1 | +0.28% | 0.41x |
| 4 | NEAR/USD | 62.497 | 2.3637 | +0.38% | 0.32x |
| 5 | ZEC/USD | 62.256 | 625.51 | +0.78% | 0.09x |
| 6 | ETH/USD | 60.138 | 1391.69 | +0.35% | 1.36x |
| 7 | SOL/USD | 60.097 | 55.29 | +0.46% | 0.72x |
| 8 | ZRX/USD | 58.478 | 0.06733 | +1.56% | 1.23x |
| 9 | TAO/USD | 58.100 | 145.8685 | +0.41% | 0.50x |
| 10 | XRP/USD | 57.384 | 0.74342 | +0.29% | 0.69x |
| 11 | XMR/USD | 55.282 | 350.73 | -0.50% | 9.43x |
| 12 | BNB/USD | 54.655 | 431.3 | +0.34% | 1.06x |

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

- Persisted scans: 4322; predictions: 41758; observations: 2613339.
- Matured sampled outcomes across 1/6/24/48h: 123227; gap abstentions: 38817. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49697519412 · **Generation:** 4322 · **Legacy run:** 49697519412
**Main quote time:** 2026-12-16T02:04:13.458231+00:00 · **Legacy report time:** 2026-12-16T02:04:47.524529+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 41.52 | 77.85 | +0.90% | 1.38x | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | ZRX/USD ⭐ | 0.06733 | 68.60 | +1.56% | 1.23x | MODERATE 64/100 | EXTREME 86/100 | Do nothing |
| 3 | XMR/USD | 350.73 | 67.76 | -0.50% | 9.43x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | SUI/USD ⭐ | 0.5369 | 67.61 | +0.81% | 1.04x | STRONG 79/100 | HIGH 62/100 | Watch |
| 5 | ETH/USD ⭐ | 1391.69 | 65.51 | +0.35% | 1.36x | STRONG 88/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD | 55.29 | 59.53 | +0.46% | 0.72x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 7 | XBT/USD | 44717.1 | 58.06 | +0.28% | 0.41x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 8 | NEAR/USD | 2.3637 | 57.54 | +0.38% | 0.32x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 9 | ZEC/USD | 625.51 | 57.03 | +0.78% | 0.09x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 10 | BNB/USD | 431.3 | 56.98 | +0.34% | 1.06x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 11 | XRP/USD | 0.74342 | 55.72 | +0.29% | 0.69x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 12 | TAO/USD | 145.8685 | 55.17 | +0.41% | 0.50x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 41.53 | 78.62 | +0.90% | 1.38x | 18055 | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | ZRX/USD ⭐ | 0.06794 | 70.68 | +1.56% | 1.23x | 1960 | MODERATE 65/100 | EXTREME 86/100 | Do nothing |
| 3 | SUI/USD ⭐ | 0.5369 | 68.08 | +0.81% | 1.04x | 6996 | STRONG 79/100 | HIGH 62/100 | Watch |
| 4 | ETH/USD ⭐ | 1390.93 | 61.57 | +0.35% | 1.36x | 45650 | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | DOT/USD | 0.5428 | 60.01 | +0.71% | 1.09x | 11933 | MODERATE 65/100 | HIGH 67/100 | Watch |

**Same-run overlap:** LTC/USD, ZRX/USD, SUI/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
