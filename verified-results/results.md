# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T15:28:45.984771+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49575438055
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 66b58f131fa19653e853daaec4e1da2e377679fd (atomic ledger/results publication)
**Ledger generation:** 4261 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09991 | 98.496 | 94.990 | +9.79% | +1.02% | 0.84x | 10.0 | 2026-12-15T15:28:37.526194+00:00 | Not calibrated | STRONG 74/100 | HIGH 68/100 | Watch | WATCH |
| 2 | STRK/USD | 0.04478 | 89.436 | 71.155 | +5.79% | +1.31% | 2.18x | 29.0 | 2026-12-15T15:28:37.526194+00:00 | Not calibrated | STRONG 90/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | QNT/USD | 115.03 | 83.028 | 67.692 | +3.45% | +0.07% | 2.50x | 7.8 | 2026-12-15T15:28:37.526194+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SAPIEN/USD | 0.04196 | 76.943 | 69.437 | +9.21% | +3.04% | 0.23x | 14.3 | 2026-12-15T15:28:37.526194+00:00 | Not calibrated | MODERATE 63/100 | EXTREME 98/100 | Do nothing | WATCH |
| 5 | ADA/USD | 0.120087 | 74.180 | 57.918 | +2.03% | +0.25% | 2.87x | 7.5 | 2026-12-15T15:28:37.526194+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | INJ/USD | 4.754 | 72.065 | 59.029 | +2.83% | +0.04% | 2.28x | 6.3 | 2026-12-15T15:28:37.526194+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.5503 | 68.837 | 70.183 | +6.60% | +0.58% | 0.57x | 21.9 | 2026-12-15T15:28:37.526194+00:00 | Not calibrated | MODERATE 54/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | MON/USD | 0.00761 | 66.350 | 66.739 | +4.68% | +0.26% | 0.83x | 13.2 | 2026-12-15T15:28:37.526194+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 9 | AAVE/USD | 87.1 | 66.255 | 50.853 | +0.62% | +0.08% | 17.74x | 4.6 | 2026-12-15T15:28:37.526194+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 10 | HYPE/USD | 61.38 | 65.207 | 59.471 | +0.76% | +0.49% | 1.33x | 1.6 | 2026-12-15T15:28:37.526194+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 11 | TAO/USD | 144.8162 | 64.862 | 51.960 | +0.33% | -0.42% | 8.99x | 10.8 | 2026-12-15T15:28:37.526194+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 12 | UNI/USD | 3.8272 | 64.754 | 48.447 | +0.91% | +0.26% | 2.76x | 3.1 | 2026-12-15T15:28:37.526194+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.990 | 0.09991 | +1.02% | 0.84x |
| 2 | STRK/USD | 71.155 | 0.04478 | +1.31% | 2.18x |
| 3 | PEARL/USD | 70.183 | 1.5503 | +0.58% | 0.57x |
| 4 | SAPIEN/USD | 69.437 | 0.04196 | +3.04% | 0.23x |
| 5 | QNT/USD | 67.692 | 115.03 | +0.07% | 2.50x |
| 6 | MON/USD | 66.739 | 0.00761 | +0.26% | 0.83x |
| 7 | HYPE/USD | 59.471 | 61.38 | +0.49% | 1.33x |
| 8 | INJ/USD | 59.029 | 4.754 | +0.04% | 2.28x |
| 9 | ADA/USD | 57.918 | 0.120087 | +0.25% | 2.87x |
| 10 | TAO/USD | 51.960 | 144.8162 | -0.42% | 8.99x |
| 11 | AAVE/USD | 50.853 | 87.1 | +0.08% | 17.74x |
| 12 | UNI/USD | 48.447 | 3.8272 | +0.26% | 2.76x |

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

- Persisted scans: 4261; predictions: 41044; observations: 2577055.
- Matured sampled outcomes across 1/6/24/48h: 121817; gap abstentions: 37739. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49575438055 · **Generation:** 4261 · **Legacy run:** 49575438055
**Main quote time:** 2026-12-15T15:28:45.984771+00:00 · **Legacy report time:** 2026-12-15T15:29:19.287064+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09991 | 98.50 | +1.02% | 0.84x | STRONG 74/100 | HIGH 68/100 | Watch |
| 2 | STRK/USD ⭐ | 0.04478 | 89.44 | +1.31% | 2.18x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | QNT/USD ⭐ | 115.03 | 83.03 | +0.07% | 2.50x | STRONG 97/100 | HIGH 55/100 | Watch |
| 4 | SAPIEN/USD | 0.04196 | 76.94 | +3.04% | 0.23x | MODERATE 63/100 | EXTREME 98/100 | Do nothing |
| 5 | ADA/USD ⭐ | 0.120087 | 74.18 | +0.25% | 2.87x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | INJ/USD | 4.754 | 72.06 | +0.04% | 2.28x | STRONG 81/100 | HIGH 55/100 | Watch |
| 7 | PEARL/USD | 1.5503 | 68.84 | +0.58% | 0.57x | MODERATE 54/100 | EXTREME 87/100 | Do nothing |
| 8 | MON/USD | 0.00761 | 66.35 | +0.26% | 0.83x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 9 | AAVE/USD | 87.1 | 66.26 | +0.08% | 17.74x | STRONG 78/100 | HIGH 55/100 | Watch |
| 10 | HYPE/USD | 61.38 | 65.21 | +0.49% | 1.33x | STRONG 78/100 | HIGH 55/100 | Watch |
| 11 | TAO/USD | 144.8162 | 64.86 | -0.42% | 8.99x | MODERATE 57/100 | HIGH 67/100 | Watch |
| 12 | UNI/USD | 3.8272 | 64.75 | +0.26% | 2.76x | STRONG 87/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.0859 | 94.26 | +1.17% | 2.29x | 3063 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.04511 | 87.84 | +1.31% | 2.18x | 9479 | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 3 | QNT/USD ⭐ | 114.96 | 79.34 | +0.07% | 2.50x | 7419 | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | ADA/USD ⭐ | 0.120087 | 65.03 | +0.25% | 2.87x | 7894 | STRONG 98/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** STRK/USD, QNT/USD, ADA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
