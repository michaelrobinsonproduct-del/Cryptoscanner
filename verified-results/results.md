# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T19:14:19.065333+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48138720604
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f0bb95afd06ec913ca3d838a78281853e40f83e8 (atomic ledger/results publication)
**Ledger generation:** 3442 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 590; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 341.8 | 91.627 | 88.270 | +8.22% | +1.12% | 0.77x | 23.5 | 2026-12-08T19:14:10.411968+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | ANTS/USD | 0.2987 | 85.472 | 74.562 | +8.42% | +1.79% | 1.20x | 6.7 | 2026-12-08T19:14:10.411968+00:00 | Not calibrated | STRONG 78/100 | HIGH 67/100 | Watch | WATCH |
| 3 | AAVE/USD | 90.61 | 82.153 | 83.411 | +6.75% | -0.84% | 1.29x | 3.3 | 2026-12-08T19:14:10.411968+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 59.69 | 75.690 | 77.302 | +3.31% | -0.52% | 1.10x | 1.7 | 2026-12-08T19:14:10.411968+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.738e-06 | 70.758 | 73.245 | +4.12% | -0.80% | 1.15x | 5.4 | 2026-12-08T19:14:10.411968+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0488498 | 69.830 | 57.015 | +0.64% | +0.04% | 2.26x | 1.2 | 2026-12-08T19:14:10.411968+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SOL/USD | 60.36 | 68.895 | 69.095 | +2.13% | -0.18% | 1.07x | 1.7 | 2026-12-08T19:14:10.411968+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 8 | PIEVERSE/USD | 4.3319 | 66.084 | 66.570 | +7.27% | +1.12% | 0.39x | 27.5 | 2026-12-08T19:14:10.411968+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | ZEC/USD | 757.93 | 64.557 | 69.151 | +2.47% | -0.39% | 0.74x | 6.3 | 2026-12-08T19:14:10.411968+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XRP/USD | 0.7964 | 62.121 | 63.102 | +1.22% | +0.07% | 0.87x | 0.9 | 2026-12-08T19:14:10.411968+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 11 | BILL/USD | 0.004149 | 60.664 | 67.182 | +9.97% | -0.19% | 0.44x | 19.3 | 2026-12-08T19:14:10.411968+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | NEAR/USD | 2.9834 | 56.331 | 66.162 | +1.91% | -0.32% | 0.18x | 4.4 | 2026-12-08T19:14:10.411968+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 88.270 | 341.8 | +1.12% | 0.77x |
| 2 | AAVE/USD | 83.411 | 90.61 | -0.84% | 1.29x |
| 3 | HYPE/USD | 77.302 | 59.69 | -0.52% | 1.10x |
| 4 | ANTS/USD | 74.562 | 0.2987 | +1.79% | 1.20x |
| 5 | PEPE/USD | 73.245 | 3.738e-06 | -0.80% | 1.15x |
| 6 | ZEC/USD | 69.151 | 757.93 | -0.39% | 0.74x |
| 7 | SOL/USD | 69.095 | 60.36 | -0.18% | 1.07x |
| 8 | BILL/USD | 67.182 | 0.004149 | -0.19% | 0.44x |
| 9 | PIEVERSE/USD | 66.570 | 4.3319 | +1.12% | 0.39x |
| 10 | NEAR/USD | 66.162 | 2.9834 | -0.32% | 0.18x |
| 11 | XRP/USD | 63.102 | 0.7964 | +0.07% | 0.87x |
| 12 | XDG/USD | 57.015 | 0.0488498 | +0.04% | 2.26x |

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

- Persisted scans: 3442; predictions: 32224; observations: 2087273.
- Matured sampled outcomes across 1/6/24/48h: 91783; gap abstentions: 34710. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48138720604 · **Generation:** 3442 · **Legacy run:** 48138720604
**Main quote time:** 2026-12-08T19:14:19.065333+00:00 · **Legacy report time:** 2026-12-08T19:14:51.580698+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 341.8 | 91.63 | +1.12% | 0.77x | MODERATE 66/100 | VERY_HIGH 74/100 | Watch |
| 2 | ANTS/USD ⭐ | 0.2987 | 85.47 | +1.79% | 1.20x | STRONG 88/100 | HIGH 67/100 | Watch |
| 3 | AAVE/USD | 90.61 | 82.15 | -0.84% | 1.29x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 59.69 | 75.69 | -0.52% | 1.10x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 5 | PEPE/USD | 3.738e-06 | 70.76 | -0.80% | 1.15x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 6 | XDG/USD | 0.0488498 | 69.83 | +0.04% | 2.26x | STRONG 80/100 | HIGH 55/100 | Watch |
| 7 | SOL/USD | 60.36 | 68.90 | -0.18% | 1.07x | WEAK 44/100 | HIGH 68/100 | Watch |
| 8 | PIEVERSE/USD | 4.3319 | 66.08 | +1.12% | 0.39x | MODERATE 53/100 | EXTREME 87/100 | Do nothing |
| 9 | ZEC/USD | 757.93 | 64.56 | -0.39% | 0.74x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 10 | XRP/USD | 0.7964 | 62.12 | +0.07% | 0.87x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 11 | BILL/USD | 0.004149 | 60.66 | -0.19% | 0.44x | WEAK 30/100 | EXTREME 87/100 | Do nothing |
| 12 | NEAR/USD | 2.9834 | 56.33 | -0.32% | 0.18x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02571 | 78.76 | +0.12% | 2.17x | 4247 | STRONG 79/100 | HIGH 66/100 | Watch |
| 2 | ANTS/USD ⭐ | 0.2982 | 77.90 | +1.79% | 1.20x | 9970 | STRONG 79/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** ANTS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
