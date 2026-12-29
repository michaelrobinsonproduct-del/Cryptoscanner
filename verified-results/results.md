# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T17:33:23.593300+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52575210157
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f51af4c827538a9b6cecc2b8e9c68949fdce0d8b (atomic ledger/results publication)
**Ledger generation:** 5831 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06061 | 101.077 | 77.882 | +11.21% | +3.07% | 1.78x | 23.1 | 2026-12-29T17:33:16.544589+00:00 | Not calibrated | STRONG 85/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | ZEC/USD | 868.14 | 92.813 | 97.752 | +6.26% | +0.26% | 0.38x | 2.1 | 2026-12-29T17:33:16.544589+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.2896 | 85.578 | 77.966 | +3.78% | +0.83% | 1.34x | 7.0 | 2026-12-29T17:33:16.544589+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.11302 | 85.037 | 81.017 | +6.01% | +2.14% | 0.33x | 22.2 | 2026-12-29T17:33:16.544589+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | LTC/USD | 40.31 | 80.490 | 62.002 | +1.23% | +0.70% | 3.87x | 2.5 | 2026-12-29T17:33:16.544589+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | PENGU/USD | 0.00332 | 65.571 | 69.563 | +4.70% | -0.18% | 0.69x | 6.0 | 2026-12-29T17:33:16.544589+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | CC/USD | 0.09247 | 64.387 | 69.890 | +4.49% | -0.60% | 0.75x | 14.1 | 2026-12-29T17:33:16.544589+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.286636 | 58.597 | 43.173 | +0.83% | +0.12% | 2.48x | 0.1 | 2026-12-29T17:33:16.544589+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 9 | PUMP/USD | 0.003504 | 52.405 | 49.913 | +0.29% | +0.40% | 1.05x | 5.7 | 2026-12-29T17:33:16.544589+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.3772 | 46.414 | 44.226 | +1.41% | +0.12% | 1.16x | 3.6 | 2026-12-29T17:33:16.544589+00:00 | Not calibrated | MODERATE 48/100 | HIGH 67/100 | Watch | WATCH |
| 11 | XMR/USD | 396.72 | 44.932 | 50.292 | +0.89% | -0.08% | 0.50x | 4.5 | 2026-12-29T17:33:16.544589+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ATOM/USD | 0.907 | 27.729 | 23.612 | +0.32% | +0.61% | 1.11x | 18.8 | 2026-12-29T17:33:16.544589+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.752 | 868.14 | +0.26% | 0.38x |
| 2 | ALGO/USD | 81.017 | 0.11302 | +2.14% | 0.33x |
| 3 | NEAR/USD | 77.966 | 2.2896 | +0.83% | 1.34x |
| 4 | STRK/USD | 77.882 | 0.06061 | +3.07% | 1.78x |
| 5 | CC/USD | 69.890 | 0.09247 | -0.60% | 0.75x |
| 6 | PENGU/USD | 69.563 | 0.00332 | -0.18% | 0.69x |
| 7 | LTC/USD | 62.002 | 40.31 | +0.70% | 3.87x |
| 8 | XMR/USD | 50.292 | 396.72 | -0.08% | 0.50x |
| 9 | PUMP/USD | 49.913 | 0.003504 | +0.40% | 1.05x |
| 10 | PEARL/USD | 44.226 | 1.3772 | +0.12% | 1.16x |
| 11 | TRX/USD | 43.173 | 0.286636 | +0.12% | 2.48x |
| 12 | ATOM/USD | 23.612 | 0.907 | +0.61% | 1.11x |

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

- Persisted scans: 5831; predictions: 56043; observations: 3521365.
- Matured sampled outcomes across 1/6/24/48h: 170630; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52575210157 · **Generation:** 5831 · **Legacy run:** 52575210157
**Main quote time:** 2026-12-29T17:33:23.593300+00:00 · **Legacy report time:** 2026-12-29T17:33:57.465083+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06061 | 101.08 | +3.07% | 1.78x | STRONG 95/100 | VERY_HIGH 77/100 | Watch |
| 2 | ZEC/USD | 868.14 | 92.81 | +0.26% | 0.38x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.2896 | 85.58 | +0.83% | 1.34x | STRONG 98/100 | HIGH 55/100 | Watch |
| 4 | ALGO/USD | 0.11302 | 85.04 | +2.14% | 0.33x | MODERATE 63/100 | VERY_HIGH 82/100 | Watch |
| 5 | LTC/USD | 40.31 | 80.49 | +0.70% | 3.87x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 6 | PENGU/USD | 0.00332 | 65.57 | -0.18% | 0.69x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 7 | CC/USD | 0.09247 | 64.39 | -0.60% | 0.75x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | TRX/USD | 0.286636 | 58.60 | +0.12% | 2.48x | STRONG 74/100 | HIGH 55/100 | Watch |
| 9 | PUMP/USD | 0.003504 | 52.41 | +0.40% | 1.05x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 10 | PEARL/USD | 1.3772 | 46.41 | +0.12% | 1.16x | MODERATE 48/100 | HIGH 67/100 | Watch |
| 11 | XMR/USD | 396.72 | 44.93 | -0.08% | 0.50x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ATOM/USD | 0.907 | 27.73 | +0.61% | 1.11x | WEAK 44/100 | VERY_HIGH 80/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.2883 | 90.05 | +0.83% | 1.34x | 13596 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | STRK/USD ⭐ | 0.06055 | 89.78 | +3.07% | 1.78x | 8971 | STRONG 95/100 | VERY_HIGH 71/100 | Watch |
| 3 | GRASS/USD | 0.337 | 80.61 | +1.80% | 2.11x | 2423 | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 4 | ZAMA/USD | 0.03018 | 73.56 | +0.70% | 2.24x | 2127 | STRONG 92/100 | HIGH 67/100 | Consider small entry |
| 5 | PROS/USD | 0.5819 | 72.81 | +0.95% | 3.84x | 2726 | STRONG 81/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** STRK/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
