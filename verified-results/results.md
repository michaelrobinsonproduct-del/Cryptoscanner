# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T10:17:40.643660+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49262814698
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d2e951c14c22d3df009cd73f21a05113daf208e0 (atomic ledger/results publication)
**Ledger generation:** 4097 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.8185 | 81.781 | 61.688 | +11.71% | +1.02% | 5.35x | 30.6 | 2026-12-14T10:17:31.432834+00:00 | Not calibrated | STRONG 86/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | MON/USD | 0.00743 | 68.587 | 76.866 | +9.91% | -0.67% | 0.51x | 13.5 | 2026-12-14T10:17:31.432834+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 3 | ALGO/USD | 0.09514 | 68.457 | 53.247 | +2.36% | +0.04% | 3.43x | 7.4 | 2026-12-14T10:17:31.432834+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TAO/USD | 150.4222 | 55.588 | 46.364 | +1.45% | +0.06% | 1.89x | 6.0 | 2026-12-14T10:17:31.432834+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ADA/USD | 0.124037 | 54.689 | 39.479 | +0.28% | +0.04% | 3.84x | 4.8 | 2026-12-14T10:17:31.432834+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 6 | BAT/USD | 0.0588 | 48.605 | 47.035 | +3.47% | -0.12% | 1.22x | 17.0 | 2026-12-14T10:17:31.432834+00:00 | Not calibrated | WEAK 29/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | NEAR/USD | 2.5163 | 47.494 | 55.263 | +0.41% | -0.45% | 0.45x | 5.2 | 2026-12-14T10:17:31.432834+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | PEPE/USD | 3.631e-06 | 41.873 | 33.930 | +0.33% | -0.44% | 2.01x | 8.3 | 2026-12-14T10:17:31.432834+00:00 | Not calibrated | MODERATE 51/100 | HIGH 66/100 | Watch | WATCH |
| 9 | DOT/USD | 0.5606 | 40.689 | 35.225 | +0.77% | -0.39% | 1.74x | 5.3 | 2026-12-14T10:17:31.432834+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 10 | UNI/USD | 4 | 33.129 | 42.792 | +1.12% | -0.56% | 0.32x | 6.8 | 2026-12-14T10:17:31.432834+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.27715 | 27.405 | 35.864 | +0.34% | -0.10% | 0.20x | 2.8 | 2026-12-14T10:17:31.432834+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 76.866 | 0.00743 | -0.67% | 0.51x |
| 2 | TRUMP/USD | 61.688 | 0.8185 | +1.02% | 5.35x |
| 3 | NEAR/USD | 55.263 | 2.5163 | -0.45% | 0.45x |
| 4 | ALGO/USD | 53.247 | 0.09514 | +0.04% | 3.43x |
| 5 | BAT/USD | 47.035 | 0.0588 | -0.12% | 1.22x |
| 6 | TAO/USD | 46.364 | 150.4222 | +0.06% | 1.89x |
| 7 | UNI/USD | 42.792 | 4 | -0.56% | 0.32x |
| 8 | ADA/USD | 39.479 | 0.124037 | +0.04% | 3.84x |
| 9 | TRX/USD | 35.864 | 0.27715 | -0.10% | 0.20x |
| 10 | DOT/USD | 35.225 | 0.5606 | -0.39% | 1.74x |
| 11 | PEPE/USD | 33.930 | 3.631e-06 | -0.44% | 2.01x |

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

- Persisted scans: 4097; predictions: 39343; observations: 2478750.
- Matured sampled outcomes across 1/6/24/48h: 116659; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49262814698 · **Generation:** 4097 · **Legacy run:** 49262814698
**Main quote time:** 2026-12-14T10:17:40.643660+00:00 · **Legacy report time:** 2026-12-14T10:18:34.063024+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.8185 | 81.78 | +1.02% | 5.35x | STRONG 96/100 | VERY_HIGH 72/100 | Watch |
| 2 | MON/USD | 0.00743 | 68.59 | -0.67% | 0.51x | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing |
| 3 | ALGO/USD | 0.09514 | 68.46 | +0.04% | 3.43x | STRONG 79/100 | HIGH 55/100 | Watch |
| 4 | TAO/USD ⭐ | 150.4222 | 55.59 | +0.06% | 1.89x | STRONG 73/100 | HIGH 55/100 | Watch |
| 5 | ADA/USD | 0.124037 | 54.69 | +0.04% | 3.84x | STRONG 72/100 | HIGH 55/100 | Watch |
| 6 | BAT/USD | 0.0588 | 48.61 | -0.12% | 1.22x | WEAK 29/100 | EXTREME 86/100 | Do nothing |
| 7 | NEAR/USD | 2.5163 | 47.49 | -0.45% | 0.45x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | PEPE/USD | 3.631e-06 | 41.87 | -0.44% | 2.01x | MODERATE 51/100 | HIGH 66/100 | Watch |
| 9 | DOT/USD | 0.5606 | 40.69 | -0.39% | 1.74x | WEAK 40/100 | HIGH 66/100 | Watch |
| 10 | UNI/USD | 4 | 33.13 | -0.56% | 0.32x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | TRX/USD | 0.27715 | 27.41 | -0.10% | 0.20x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.8161 | 76.30 | +1.02% | 5.35x | 1926 | STRONG 93/100 | VERY_HIGH 72/100 | Watch |
| 2 | TIA/USD | 0.2423 | 59.70 | +0.08% | 2.52x | 1954 | STRONG 75/100 | HIGH 60/100 | Watch |
| 3 | STRK/USD | 0.03939 | 58.52 | +0.05% | 1.33x | 4192 | MODERATE 54/100 | HIGH 67/100 | Watch |
| 4 | TAO/USD ⭐ | 151.3831 | 56.60 | +0.06% | 1.89x | 3867 | MODERATE 68/100 | HIGH 61/100 | Watch |

**Same-run overlap:** TRUMP/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
