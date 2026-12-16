# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T07:44:17.070520+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49745744048
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9e2a8459949e2282adbd1d94f1751162cff53b42 (atomic ledger/results publication)
**Ledger generation:** 4354 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 150.2707 | 89.043 | 79.043 | +4.06% | -0.27% | 2.13x | 8.7 | 2026-12-16T07:44:11.433351+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LTC/USD | 42.07 | 81.148 | 77.788 | +3.60% | -0.02% | 1.35x | 4.8 | 2026-12-16T07:44:11.433351+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZBCN/USD | 0.001555 | 75.838 | 59.731 | +11.55% | +1.76% | 1.73x | 38.7 | 2026-12-16T07:44:11.433351+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | XMR/USD | 355.71 | 73.352 | 61.210 | +1.83% | -0.28% | 2.36x | 13.2 | 2026-12-16T07:44:11.433351+00:00 | Not calibrated | MODERATE 62/100 | HIGH 67/100 | Watch | WATCH |
| 5 | HYPE/USD | 63.55 | 73.002 | 70.580 | +2.45% | +0.08% | 1.20x | 3.1 | 2026-12-16T07:44:11.433351+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 6 | SOL/USD | 55.63 | 70.580 | 64.444 | +1.48% | +0.09% | 1.57x | 1.8 | 2026-12-16T07:44:11.433351+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1395.56 | 69.936 | 63.288 | +1.19% | -0.15% | 1.74x | 0.1 | 2026-12-16T07:44:11.433351+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 8 | BNB/USD | 432.28 | 68.460 | 54.063 | +0.50% | -0.12% | 3.30x | 3.0 | 2026-12-16T07:44:11.433351+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 9 | TRUMP/USD | 0.814 | 65.935 | 70.075 | +7.39% | -0.45% | 0.81x | 17.2 | 2026-12-16T07:44:11.433351+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 10 | VVV/USD | 23.859 | 63.412 | 70.024 | +3.65% | -0.36% | 0.52x | 8.4 | 2026-12-16T07:44:11.433351+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | PONS/USD | 0.145 | 59.187 | 63.854 | +5.61% | -0.68% | 0.88x | 13.8 | 2026-12-16T07:44:11.433351+00:00 | Not calibrated | WEAK 30/100 | EXTREME 86/100 | Do nothing | WATCH |
| 12 | SUI/USD | 0.5312 | 52.984 | 54.644 | +0.36% | -0.04% | 0.85x | 1.9 | 2026-12-16T07:44:11.433351+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 79.043 | 150.2707 | -0.27% | 2.13x |
| 2 | LTC/USD | 77.788 | 42.07 | -0.02% | 1.35x |
| 3 | HYPE/USD | 70.580 | 63.55 | +0.08% | 1.20x |
| 4 | TRUMP/USD | 70.075 | 0.814 | -0.45% | 0.81x |
| 5 | VVV/USD | 70.024 | 23.859 | -0.36% | 0.52x |
| 6 | SOL/USD | 64.444 | 55.63 | +0.09% | 1.57x |
| 7 | PONS/USD | 63.854 | 0.145 | -0.68% | 0.88x |
| 8 | ETH/USD | 63.288 | 1395.56 | -0.15% | 1.74x |
| 9 | XMR/USD | 61.210 | 355.71 | -0.28% | 2.36x |
| 10 | ZBCN/USD | 59.731 | 0.001555 | +1.76% | 1.73x |
| 11 | SUI/USD | 54.644 | 0.5312 | -0.04% | 0.85x |
| 12 | BNB/USD | 54.063 | 432.28 | -0.12% | 3.30x |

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

- Persisted scans: 4354; predictions: 42142; observations: 2632447.
- Matured sampled outcomes across 1/6/24/48h: 123977; gap abstentions: 39438. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49745744048 · **Generation:** 4354 · **Legacy run:** 49745744048
**Main quote time:** 2026-12-16T07:44:17.070520+00:00 · **Legacy report time:** 2026-12-16T07:44:43.238968+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 150.2707 | 89.04 | -0.27% | 2.13x | STRONG 75/100 | HIGH 61/100 | Watch |
| 2 | LTC/USD | 42.07 | 81.15 | -0.02% | 1.35x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 3 | ZBCN/USD ⭐ | 0.001555 | 75.84 | +1.76% | 1.73x | STRONG 78/100 | VERY_HIGH 72/100 | Watch |
| 4 | XMR/USD | 355.71 | 73.35 | -0.28% | 2.36x | MODERATE 62/100 | HIGH 67/100 | Watch |
| 5 | HYPE/USD ⭐ | 63.55 | 73.00 | +0.08% | 1.20x | STRONG 72/100 | HIGH 62/100 | Watch |
| 6 | SOL/USD ⭐ | 55.63 | 70.58 | +0.09% | 1.57x | STRONG 80/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD | 1395.56 | 69.94 | -0.15% | 1.74x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 8 | BNB/USD | 432.28 | 68.46 | -0.12% | 3.30x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 9 | TRUMP/USD | 0.814 | 65.94 | -0.45% | 0.81x | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing |
| 10 | VVV/USD | 23.859 | 63.41 | -0.36% | 0.52x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 11 | PONS/USD | 0.145 | 59.19 | -0.68% | 0.88x | WEAK 30/100 | EXTREME 86/100 | Do nothing |
| 12 | SUI/USD | 0.5312 | 52.98 | -0.04% | 0.85x | WEAK 31/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZBCN/USD ⭐ | 0.001555 | 80.66 | +1.76% | 1.73x | 7826 | STRONG 80/100 | VERY_HIGH 72/100 | Watch |
| 2 | HYPE/USD ⭐ | 63.55 | 79.31 | +0.08% | 1.20x | 16183 | STRONG 75/100 | HIGH 62/100 | Watch |
| 3 | SOL/USD ⭐ | 55.65 | 69.12 | +0.09% | 1.57x | 29374 | STRONG 80/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZBCN/USD, HYPE/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
