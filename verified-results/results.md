# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T19:39:15.823705+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52597720055
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2836af7c4046cc987dbd9ed345e2b52f2a6c071a (atomic ledger/results publication)
**Ledger generation:** 5843 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.05952 | 89.790 | 83.115 | +9.21% | -0.95% | 2.14x | 15.1 | 2026-12-29T19:39:07.931812+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.11301 | 87.047 | 93.044 | +6.00% | -0.71% | 0.76x | 8.0 | 2026-12-29T19:39:07.931812+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 3 | PEARL/USD | 1.4148 | 85.294 | 63.627 | +4.18% | +1.33% | 3.09x | 4.2 | 2026-12-29T19:39:07.931812+00:00 | Not calibrated | STRONG 98/100 | HIGH 60/100 | Consider small entry | WATCH |
| 4 | ZEC/USD | 843.65 | 73.829 | 75.969 | +3.26% | -0.06% | 0.82x | 3.7 | 2026-12-29T19:39:07.931812+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 5 | GENIUS/USD | 0.2101 | 68.218 | 61.660 | +10.99% | +1.75% | 0.78x | 28.5 | 2026-12-29T19:39:07.931812+00:00 | Not calibrated | MODERATE 54/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | ZRX/USD | 0.06604 | 64.492 | 65.594 | +8.89% | -0.98% | 1.38x | 24.3 | 2026-12-29T19:39:07.931812+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.2521 | 62.495 | 66.676 | +2.08% | -0.66% | 0.91x | 5.8 | 2026-12-29T19:39:07.931812+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 8 | CC/USD | 0.08928 | 43.728 | 50.747 | +0.88% | -0.95% | 0.78x | 2.2 | 2026-12-29T19:39:07.931812+00:00 | Not calibrated | WEAK 27/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | DEEP/USD | 0.009617 | 40.638 | 29.099 | +0.88% | -0.69% | 4.34x | 15.6 | 2026-12-29T19:39:07.931812+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 10 | PENGU/USD | 0.003187 | 39.465 | 40.470 | +0.50% | -0.28% | 1.04x | 6.3 | 2026-12-29T19:39:07.931812+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.2863 | 35.548 | 41.691 | +0.71% | -0.03% | 0.40x | 0.9 | 2026-12-29T19:39:07.931812+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | WIF/USD | 0.1121 | 30.512 | 39.194 | +2.47% | -1.32% | 0.79x | 17.8 | 2026-12-29T19:39:07.931812+00:00 | Not calibrated | WEAK 15/100 | EXTREME 90/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.044 | 0.11301 | -0.71% | 0.76x |
| 2 | STRK/USD | 83.115 | 0.05952 | -0.95% | 2.14x |
| 3 | ZEC/USD | 75.969 | 843.65 | -0.06% | 0.82x |
| 4 | NEAR/USD | 66.676 | 2.2521 | -0.66% | 0.91x |
| 5 | ZRX/USD | 65.594 | 0.06604 | -0.98% | 1.38x |
| 6 | PEARL/USD | 63.627 | 1.4148 | +1.33% | 3.09x |
| 7 | GENIUS/USD | 61.660 | 0.2101 | +1.75% | 0.78x |
| 8 | CC/USD | 50.747 | 0.08928 | -0.95% | 0.78x |
| 9 | TRX/USD | 41.691 | 0.2863 | -0.03% | 0.40x |
| 10 | PENGU/USD | 40.470 | 0.003187 | -0.28% | 1.04x |
| 11 | WIF/USD | 39.194 | 0.1121 | -1.32% | 0.79x |
| 12 | DEEP/USD | 29.099 | 0.009617 | -0.69% | 4.34x |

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

- Persisted scans: 5843; predictions: 56183; observations: 3528621.
- Matured sampled outcomes across 1/6/24/48h: 171076; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1149 (sampled only; not a success-rate estimate).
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

**Writer:** 52597720055 · **Generation:** 5843 · **Legacy run:** 52597720055
**Main quote time:** 2026-12-29T19:39:15.823705+00:00 · **Legacy report time:** 2026-12-29T19:40:00.171527+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.05952 | 89.79 | -0.95% | 2.14x | STRONG 70/100 | HIGH 67/100 | Watch |
| 2 | ALGO/USD | 0.11301 | 87.05 | -0.71% | 0.76x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 3 | PEARL/USD ⭐ | 1.4148 | 85.29 | +1.33% | 3.09x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | ZEC/USD | 843.65 | 73.83 | -0.06% | 0.82x | WEAK 42/100 | HIGH 68/100 | Watch |
| 5 | GENIUS/USD | 0.2101 | 68.22 | +1.75% | 0.78x | MODERATE 54/100 | EXTREME 86/100 | Do nothing |
| 6 | ZRX/USD | 0.06604 | 64.49 | -0.98% | 1.38x | WEAK 42/100 | VERY_HIGH 78/100 | Watch |
| 7 | NEAR/USD | 2.2521 | 62.49 | -0.66% | 0.91x | WEAK 36/100 | HIGH 68/100 | Watch |
| 8 | CC/USD | 0.08928 | 43.73 | -0.95% | 0.78x | WEAK 27/100 | HIGH 68/100 | Do nothing |
| 9 | DEEP/USD | 0.009617 | 40.64 | -0.69% | 4.34x | MODERATE 45/100 | VERY_HIGH 79/100 | Watch |
| 10 | PENGU/USD | 0.003187 | 39.47 | -0.28% | 1.04x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 11 | TRX/USD | 0.2863 | 35.55 | -0.03% | 0.40x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | WIF/USD | 0.1121 | 30.51 | -1.32% | 0.79x | WEAK 15/100 | EXTREME 90/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.4148 | 85.89 | +1.33% | 3.09x | 12364 | STRONG 93/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
