# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T21:22:35.893094+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50680820467
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 373cc64e2559a26408e85ee9d1e81cf6a26adb2d (atomic ledger/results publication)
**Ledger generation:** 4819 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.85 | 87.547 | 97.172 | +11.46% | -0.47% | 0.27x | 5.7 | 2026-12-20T21:22:29.515551+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.11111 | 81.031 | 85.596 | +6.35% | -0.05% | 0.57x | 13.5 | 2026-12-20T21:22:29.515551+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | XMR/USD | 388.17 | 78.383 | 65.545 | +2.06% | +0.90% | 1.83x | 7.7 | 2026-12-20T21:22:29.515551+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | PROS/USD | 0.6617 | 75.629 | 73.194 | +10.21% | +0.18% | 1.15x | 9.1 | 2026-12-20T21:22:29.515551+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.5267 | 75.140 | 63.523 | +4.39% | -0.68% | 2.78x | 2.6 | 2026-12-20T21:22:29.515551+00:00 | Not calibrated | MODERATE 68/100 | HIGH 66/100 | Watch | WATCH |
| 6 | GEN/USD | 0.02512 | 73.899 | 62.370 | +4.89% | -0.29% | 2.30x | 8.0 | 2026-12-20T21:22:29.515551+00:00 | Not calibrated | MODERATE 67/100 | HIGH 66/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.04088 | 70.020 | 72.463 | +4.79% | +0.17% | 0.67x | 7.3 | 2026-12-20T21:22:29.515551+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PIEVERSE/USD | 3.8767 | 65.267 | 69.279 | +7.82% | +0.09% | 0.56x | 19.6 | 2026-12-20T21:22:29.515551+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | HYPE/USD | 67.5 | 57.480 | 63.411 | +1.52% | -0.01% | 0.41x | 4.4 | 2026-12-20T21:22:29.515551+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | LINK/USD | 7.92663 | 49.234 | 47.178 | +0.31% | -0.12% | 1.27x | 3.7 | 2026-12-20T21:22:29.515551+00:00 | Not calibrated | WEAK 35/100 | HIGH 61/100 | Watch | WATCH |
| 11 | PONS/USD | 0.155 | 48.318 | 34.224 | +0.78% | +0.13% | 2.34x | 6.4 | 2026-12-20T21:22:29.515551+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 12 | VET/USD | 0.004587 | 29.477 | 28.890 | +0.55% | -0.15% | 1.13x | 15.2 | 2026-12-20T21:22:29.515551+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 97.172 | 31.85 | -0.47% | 0.27x |
| 2 | ALGO/USD | 85.596 | 0.11111 | -0.05% | 0.57x |
| 3 | PROS/USD | 73.194 | 0.6617 | +0.18% | 1.15x |
| 4 | NIGHT/USD | 72.463 | 0.04088 | +0.17% | 0.67x |
| 5 | PIEVERSE/USD | 69.279 | 3.8767 | +0.09% | 0.56x |
| 6 | XMR/USD | 65.545 | 388.17 | +0.90% | 1.83x |
| 7 | PEARL/USD | 63.523 | 1.5267 | -0.68% | 2.78x |
| 8 | HYPE/USD | 63.411 | 67.5 | -0.01% | 0.41x |
| 9 | GEN/USD | 62.370 | 0.02512 | -0.29% | 2.30x |
| 10 | LINK/USD | 47.178 | 7.92663 | -0.12% | 1.27x |
| 11 | PONS/USD | 34.224 | 0.155 | +0.13% | 2.34x |
| 12 | VET/USD | 28.890 | 0.004587 | -0.15% | 1.13x |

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

- Persisted scans: 4819; predictions: 47419; observations: 2911803.
- Matured sampled outcomes across 1/6/24/48h: 140048; gap abstentions: 46062. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50680820467 · **Generation:** 4819 · **Legacy run:** 50680820467
**Main quote time:** 2026-12-20T21:22:35.893094+00:00 · **Legacy report time:** 2026-12-20T21:23:13.875240+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 31.85 | 87.55 | -0.47% | 0.27x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 2 | ALGO/USD | 0.11111 | 81.03 | -0.05% | 0.57x | WEAK 41/100 | VERY_HIGH 82/100 | Watch |
| 3 | XMR/USD ⭐ | 388.17 | 78.38 | +0.90% | 1.83x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 4 | PROS/USD ⭐ | 0.6617 | 75.63 | +0.18% | 1.15x | STRONG 73/100 | HIGH 67/100 | Watch |
| 5 | PEARL/USD | 1.5267 | 75.14 | -0.68% | 2.78x | MODERATE 68/100 | HIGH 66/100 | Watch |
| 6 | GEN/USD | 0.02512 | 73.90 | -0.29% | 2.30x | MODERATE 67/100 | HIGH 66/100 | Watch |
| 7 | NIGHT/USD | 0.04088 | 70.02 | +0.17% | 0.67x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 8 | PIEVERSE/USD | 3.8767 | 65.27 | +0.09% | 0.56x | MODERATE 48/100 | VERY_HIGH 81/100 | Watch |
| 9 | HYPE/USD | 67.5 | 57.48 | -0.01% | 0.41x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | LINK/USD | 7.92663 | 49.23 | -0.12% | 1.27x | WEAK 35/100 | HIGH 61/100 | Watch |
| 11 | PONS/USD ⭐ | 0.155 | 48.32 | +0.13% | 2.34x | STRONG 79/100 | HIGH 60/100 | Watch |
| 12 | VET/USD | 0.004587 | 29.48 | -0.15% | 1.13x | WEAK 20/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PROS/USD ⭐ | 0.6617 | 75.70 | +0.18% | 1.15x | 5945 | STRONG 73/100 | HIGH 67/100 | Watch |
| 2 | XMR/USD ⭐ | 388.06 | 68.47 | +0.90% | 1.83x | 11082 | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 3 | PONS/USD ⭐ | 0.155 | 40.45 | +0.13% | 2.34x | 4768 | STRONG 75/100 | HIGH 60/100 | Watch |

**Same-run overlap:** XMR/USD, PROS/USD, PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
