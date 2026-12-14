# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T13:22:07.529218+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49295629408
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0de84a487769dfa7e4d3246639a8b66fa926a553 (atomic ledger/results publication)
**Ledger generation:** 4113 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00739 | 80.472 | 70.713 | +9.32% | +0.68% | 1.64x | 27.1 | 2026-12-14T13:21:58.348912+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 152.5023 | 79.147 | 66.272 | +2.85% | +0.61% | 1.98x | 4.9 | 2026-12-14T13:21:58.348912+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ENA/USD | 0.1037 | 72.658 | 55.235 | +2.98% | +0.48% | 3.72x | 9.7 | 2026-12-14T13:21:58.348912+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | INIT/USD | 0.1725 | 71.987 | 63.016 | +6.28% | +2.95% | 0.42x | 34.8 | 2026-12-14T13:21:58.348912+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | TRUMP/USD | 0.8191 | 71.796 | 69.686 | +11.79% | +1.57% | 0.42x | 18.3 | 2026-12-14T13:21:58.348912+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | TIA/USD | 0.2415 | 63.736 | 48.736 | +2.63% | +0.00% | 3.32x | 4.1 | 2026-12-14T13:21:58.348912+00:00 | Not calibrated | STRONG 77/100 | HIGH 60/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.09518 | 62.780 | 54.107 | +2.40% | +0.91% | 1.41x | 6.3 | 2026-12-14T13:21:58.348912+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 8 | HYPE/USD | 61.84 | 59.559 | 57.824 | +0.63% | +0.50% | 0.92x | 3.2 | 2026-12-14T13:21:58.348912+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XDC/USD | 0.02494 | 45.727 | 55.295 | +4.22% | -0.12% | 0.10x | 12.0 | 2026-12-14T13:21:58.348912+00:00 | Not calibrated | WEAK 23/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.27792 | 41.683 | 39.128 | +0.62% | +0.04% | 1.24x | 1.0 | 2026-12-14T13:21:58.348912+00:00 | Not calibrated | MODERATE 46/100 | HIGH 67/100 | Watch | WATCH |
| 11 | UNI/USD | 3.9933 | 37.584 | 43.544 | +0.95% | -0.30% | 0.55x | 3.7 | 2026-12-14T13:21:58.348912+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | LIGHTER/USD | 2.138 | 36.571 | 38.167 | +2.05% | +0.33% | 0.68x | 14.1 | 2026-12-14T13:21:58.348912+00:00 | Not calibrated | WEAK 43/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 70.713 | 0.00739 | +0.68% | 1.64x |
| 2 | TRUMP/USD | 69.686 | 0.8191 | +1.57% | 0.42x |
| 3 | TAO/USD | 66.272 | 152.5023 | +0.61% | 1.98x |
| 4 | INIT/USD | 63.016 | 0.1725 | +2.95% | 0.42x |
| 5 | HYPE/USD | 57.824 | 61.84 | +0.50% | 0.92x |
| 6 | XDC/USD | 55.295 | 0.02494 | -0.12% | 0.10x |
| 7 | ENA/USD | 55.235 | 0.1037 | +0.48% | 3.72x |
| 8 | ALGO/USD | 54.107 | 0.09518 | +0.91% | 1.41x |
| 9 | TIA/USD | 48.736 | 0.2415 | +0.00% | 3.32x |
| 10 | UNI/USD | 43.544 | 3.9933 | -0.30% | 0.55x |
| 11 | TRX/USD | 39.128 | 0.27792 | +0.04% | 1.24x |
| 12 | LIGHTER/USD | 38.167 | 2.138 | +0.33% | 0.68x |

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

- Persisted scans: 4113; predictions: 39529; observations: 2488382.
- Matured sampled outcomes across 1/6/24/48h: 117274; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49295629408 · **Generation:** 4113 · **Legacy run:** 49295629408
**Main quote time:** 2026-12-14T13:22:07.529218+00:00 · **Legacy report time:** 2026-12-14T13:22:56.752699+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00739 | 80.47 | +0.68% | 1.64x | STRONG 85/100 | HIGH 67/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 152.5023 | 79.15 | +0.61% | 1.98x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | ENA/USD ⭐ | 0.1037 | 72.66 | +0.48% | 3.72x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | INIT/USD | 0.1725 | 71.99 | +2.95% | 0.42x | MODERATE 56/100 | EXTREME 87/100 | Do nothing |
| 5 | TRUMP/USD | 0.8191 | 71.80 | +1.57% | 0.42x | MODERATE 61/100 | VERY_HIGH 81/100 | Watch |
| 6 | TIA/USD | 0.2415 | 63.74 | +0.00% | 3.32x | STRONG 77/100 | HIGH 60/100 | Watch |
| 7 | ALGO/USD | 0.09518 | 62.78 | +0.91% | 1.41x | STRONG 76/100 | HIGH 55/100 | Watch |
| 8 | HYPE/USD | 61.84 | 59.56 | +0.50% | 0.92x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 9 | XDC/USD | 0.02494 | 45.73 | -0.12% | 0.10x | WEAK 23/100 | EXTREME 87/100 | Do nothing |
| 10 | TRX/USD | 0.27792 | 41.68 | +0.04% | 1.24x | MODERATE 46/100 | HIGH 67/100 | Watch |
| 11 | UNI/USD | 3.9933 | 37.58 | -0.30% | 0.55x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | LIGHTER/USD | 2.138 | 36.57 | +0.33% | 0.68x | WEAK 43/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ICNT/USD | 0.3763 | 88.92 | +9.85% | 4.21x | 6527 | STRONG 89/100 | VERY_HIGH 82/100 | Watch |
| 2 | MON/USD ⭐ | 0.00739 | 80.13 | +0.68% | 1.64x | 5201 | STRONG 85/100 | HIGH 67/100 | Consider small entry |
| 3 | TAO/USD ⭐ | 152.3534 | 72.05 | +0.61% | 1.98x | 6068 | STRONG 86/100 | HIGH 61/100 | Consider small entry |
| 4 | ENA/USD ⭐ | 0.1037 | 68.49 | +0.48% | 3.72x | 2131 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 5 | CAP/USD | 0.131621 | 68.18 | +1.68% | 2.40x | 5584 | STRONG 79/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** MON/USD, TAO/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
