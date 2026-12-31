# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T02:41:11.722384+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52887308631
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1701a46832d79d2f65547b76604973bb100218c8 (atomic ledger/results publication)
**Ledger generation:** 6008 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.10298 | 111.929 | 93.211 | +5.80% | +0.74% | 2.54x | 4.8 | 2026-12-31T02:41:02.118494+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PENGU/USD | 0.003871 | 105.364 | 89.638 | +8.98% | +0.81% | 2.17x | 5.2 | 2026-12-31T02:41:02.118494+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | STRK/USD | 0.0792 | 96.613 | 89.291 | +7.62% | +0.94% | 1.26x | 21.4 | 2026-12-31T02:41:02.118494+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.003719 | 95.427 | 91.748 | +6.81% | +1.70% | 0.52x | 8.1 | 2026-12-31T02:41:02.118494+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.1216 | 87.011 | 74.571 | +3.38% | -0.21% | 2.35x | 8.2 | 2026-12-31T02:41:02.118494+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ACU/USD | 0.115 | 84.775 | 74.019 | +9.42% | +3.21% | 0.47x | 17.4 | 2026-12-31T02:41:02.118494+00:00 | Not calibrated | MODERATE 67/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | DASH/USD | 35.783 | 83.330 | 84.842 | +4.58% | +0.72% | 0.49x | 4.5 | 2026-12-31T02:41:02.118494+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LIGHTER/USD | 2.542 | 81.770 | 84.776 | +5.65% | +0.75% | 0.32x | 3.9 | 2026-12-31T02:41:02.118494+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.6327 | 76.962 | 75.488 | +3.28% | +0.58% | 0.86x | 4.9 | 2026-12-31T02:41:02.118494+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 10 | HYPE/USD | 68.64 | 73.477 | 80.401 | +3.73% | -0.07% | 0.34x | 1.5 | 2026-12-31T02:41:02.118494+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | ETH/USD | 1644.59 | 72.735 | 76.932 | +3.14% | -0.12% | 0.64x | 0.1 | 2026-12-31T02:41:02.118494+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | SOL/USD | 61.27 | 69.898 | 64.855 | +1.52% | +0.07% | 1.47x | 1.6 | 2026-12-31T02:41:02.118494+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 93.211 | 0.10298 | +0.74% | 2.54x |
| 2 | PUMP/USD | 91.748 | 0.003719 | +1.70% | 0.52x |
| 3 | PENGU/USD | 89.638 | 0.003871 | +0.81% | 2.17x |
| 4 | STRK/USD | 89.291 | 0.0792 | +0.94% | 1.26x |
| 5 | DASH/USD | 84.842 | 35.783 | +0.72% | 0.49x |
| 6 | LIGHTER/USD | 84.776 | 2.542 | +0.75% | 0.32x |
| 7 | HYPE/USD | 80.401 | 68.64 | -0.07% | 0.34x |
| 8 | ETH/USD | 76.932 | 1644.59 | -0.12% | 0.64x |
| 9 | NEAR/USD | 75.488 | 2.6327 | +0.58% | 0.86x |
| 10 | ALGO/USD | 74.571 | 0.1216 | -0.21% | 2.35x |
| 11 | ACU/USD | 74.019 | 0.115 | +3.21% | 0.47x |
| 12 | SOL/USD | 64.855 | 61.27 | +0.07% | 1.47x |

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

- Persisted scans: 6008; predictions: 58116; observations: 3628371.
- Matured sampled outcomes across 1/6/24/48h: 177939; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1185 (sampled only; not a success-rate estimate).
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

**Writer:** 52887308631 · **Generation:** 6008 · **Legacy run:** 52887308631
**Main quote time:** 2026-12-31T02:41:11.722384+00:00 · **Legacy report time:** 2026-12-31T02:42:00.320573+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.10298 | 111.93 | +0.74% | 2.54x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PENGU/USD ⭐ | 0.003871 | 105.36 | +0.81% | 2.17x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | STRK/USD ⭐ | 0.0792 | 96.61 | +0.94% | 1.26x | STRONG 83/100 | HIGH 67/100 | Watch |
| 4 | PUMP/USD | 0.003719 | 95.43 | +1.70% | 0.52x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 5 | ALGO/USD | 0.1216 | 87.01 | -0.21% | 2.35x | STRONG 74/100 | HIGH 61/100 | Watch |
| 6 | ACU/USD | 0.115 | 84.77 | +3.21% | 0.47x | MODERATE 67/100 | EXTREME 86/100 | Do nothing |
| 7 | DASH/USD | 35.783 | 83.33 | +0.72% | 0.49x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 8 | LIGHTER/USD | 2.542 | 81.77 | +0.75% | 0.32x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 9 | NEAR/USD | 2.6327 | 76.96 | +0.58% | 0.86x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 10 | HYPE/USD | 68.64 | 73.48 | -0.07% | 0.34x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 11 | ETH/USD | 1644.59 | 72.73 | -0.12% | 0.64x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 12 | SOL/USD | 61.27 | 69.90 | +0.07% | 1.47x | STRONG 70/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.10326 | 100.00 | +0.74% | 2.54x | 15889 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PENGU/USD ⭐ | 0.003875 | 92.08 | +0.81% | 2.17x | 8930 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | STRK/USD ⭐ | 0.07956 | 88.87 | +0.94% | 1.26x | 20362 | STRONG 79/100 | HIGH 67/100 | Watch |

**Same-run overlap:** CC/USD, PENGU/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
