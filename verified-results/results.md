# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T08:14:16.682393+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52709110060
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 58573dca008f446789cb5e1843f3171b4b2d2292 (atomic ledger/results publication)
**Ledger generation:** 5916 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09851 | 101.493 | 99.492 | +9.97% | +0.75% | 0.83x | 1.0 | 2026-12-30T08:14:08.433843+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ZEC/USD | 948.7 | 97.270 | 98.050 | +9.70% | +0.22% | 0.81x | 3.9 | 2026-12-30T08:14:08.433843+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.04451 | 93.994 | 93.829 | +9.07% | +0.18% | 0.93x | 4.5 | 2026-12-30T08:14:08.433843+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 4 | STRK/USD | 0.06511 | 93.164 | 83.862 | +10.96% | +2.19% | 0.83x | 21.6 | 2026-12-30T08:14:08.433843+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.3591 | 92.453 | 76.475 | +3.49% | +0.20% | 7.00x | 5.9 | 2026-12-30T08:14:08.433843+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PENGU/USD | 0.003666 | 92.144 | 91.969 | +11.87% | -0.22% | 1.13x | 8.2 | 2026-12-30T08:14:08.433843+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 7 | DASH/USD | 32.283 | 86.982 | 83.716 | +10.55% | +0.51% | 1.07x | 5.9 | 2026-12-30T08:14:08.433843+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.1197 | 81.435 | 87.719 | +5.33% | +0.47% | 0.14x | 9.2 | 2026-12-30T08:14:08.433843+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SOL/USD | 60.03 | 77.784 | 62.784 | +1.23% | +0.00% | 3.24x | 1.7 | 2026-12-30T08:14:08.433843+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 10 | VVV/USD | 36.471 | 69.957 | 66.792 | +2.29% | +0.24% | 1.19x | 8.5 | 2026-12-30T08:14:08.433843+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 11 | ETH/USD | 1572.52 | 69.604 | 70.441 | +2.36% | -0.03% | 0.93x | 2.2 | 2026-12-30T08:14:08.433843+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 12 | UNI/USD | 4.6096 | 67.058 | 62.714 | +2.14% | -0.11% | 1.49x | 5.4 | 2026-12-30T08:14:08.433843+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 99.492 | 0.09851 | +0.75% | 0.83x |
| 2 | ZEC/USD | 98.050 | 948.7 | +0.22% | 0.81x |
| 3 | NIGHT/USD | 93.829 | 0.04451 | +0.18% | 0.93x |
| 4 | PENGU/USD | 91.969 | 0.003666 | -0.22% | 1.13x |
| 5 | ALGO/USD | 87.719 | 0.1197 | +0.47% | 0.14x |
| 6 | STRK/USD | 83.862 | 0.06511 | +2.19% | 0.83x |
| 7 | DASH/USD | 83.716 | 32.283 | +0.51% | 1.07x |
| 8 | NEAR/USD | 76.475 | 2.3591 | +0.20% | 7.00x |
| 9 | ETH/USD | 70.441 | 1572.52 | -0.03% | 0.93x |
| 10 | VVV/USD | 66.792 | 36.471 | +0.24% | 1.19x |
| 11 | SOL/USD | 62.784 | 60.03 | +0.00% | 3.24x |
| 12 | UNI/USD | 62.714 | 4.6096 | -0.11% | 1.49x |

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

- Persisted scans: 5916; predictions: 57022; observations: 3572742.
- Matured sampled outcomes across 1/6/24/48h: 173796; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1168 (sampled only; not a success-rate estimate).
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

**Writer:** 52709110060 · **Generation:** 5916 · **Legacy run:** 52709110060
**Main quote time:** 2026-12-30T08:14:16.682393+00:00 · **Legacy report time:** 2026-12-30T08:14:49.542595+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09851 | 101.49 | +0.75% | 0.83x | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | ZEC/USD | 948.7 | 97.27 | +0.22% | 0.81x | STRONG 79/100 | HIGH 62/100 | Watch |
| 3 | NIGHT/USD | 0.04451 | 93.99 | +0.18% | 0.93x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 4 | STRK/USD | 0.06511 | 93.16 | +2.19% | 0.83x | MODERATE 67/100 | VERY_HIGH 74/100 | Watch |
| 5 | NEAR/USD ⭐ | 2.3591 | 92.45 | +0.20% | 7.00x | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | PENGU/USD | 0.003666 | 92.14 | -0.22% | 1.13x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 7 | DASH/USD ⭐ | 32.283 | 86.98 | +0.51% | 1.07x | STRONG 88/100 | HIGH 62/100 | Watch |
| 8 | ALGO/USD | 0.1197 | 81.44 | +0.47% | 0.14x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 9 | SOL/USD | 60.03 | 77.78 | +0.00% | 3.24x | STRONG 84/100 | HIGH 55/100 | Watch |
| 10 | VVV/USD | 36.471 | 69.96 | +0.24% | 1.19x | STRONG 70/100 | HIGH 62/100 | Watch |
| 11 | ETH/USD | 1572.52 | 69.60 | -0.03% | 0.93x | WEAK 40/100 | HIGH 68/100 | Watch |
| 12 | UNI/USD | 4.6096 | 67.06 | -0.11% | 1.49x | MODERATE 54/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.3591 | 89.77 | +0.20% | 7.00x | 17706 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | GEN/USD | 0.03372 | 80.27 | +0.49% | 1.14x | 11495 | STRONG 75/100 | HIGH 62/100 | Watch |
| 3 | DASH/USD ⭐ | 32.218 | 78.80 | +0.51% | 1.07x | 3234 | STRONG 79/100 | HIGH 68/100 | Watch |

**Same-run overlap:** NEAR/USD, DASH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
