# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T18:48:35.358929+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52588826231
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 876785e00a11831d80744761e591a5bcbd893859 (atomic ledger/results publication)
**Ledger generation:** 5838 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 840.36 | 87.648 | 74.096 | +2.86% | -0.29% | 3.21x | 1.8 | 2026-12-29T18:48:28.781001+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.11254 | 74.510 | 88.606 | +5.56% | -1.03% | 0.11x | 10.7 | 2026-12-29T18:48:28.781001+00:00 | Not calibrated | WEAK 37/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | NEAR/USD | 2.2611 | 71.235 | 68.436 | +2.49% | -0.45% | 1.51x | 8.0 | 2026-12-29T18:48:28.781001+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 4 | STRK/USD | 0.05986 | 67.213 | 80.410 | +9.83% | -1.61% | 0.48x | 20.1 | 2026-12-29T18:48:28.781001+00:00 | Not calibrated | WEAK 29/100 | EXTREME 92/100 | Do nothing | WATCH |
| 5 | ZRX/USD | 0.06603 | 65.428 | 65.524 | +8.87% | +0.49% | 0.75x | 24.3 | 2026-12-29T18:48:28.781001+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | PENGU/USD | 0.00327 | 61.841 | 58.654 | +3.12% | +0.15% | 1.24x | 6.1 | 2026-12-29T18:48:28.781001+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 7 | FIGHT/USD | 0.02142 | 53.552 | 58.116 | +11.45% | -0.92% | 1.00x | 42.4 | 2026-12-29T18:48:28.781001+00:00 | Not calibrated | WEAK 22/100 | EXTREME 95/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.09018 | 52.998 | 58.280 | +1.90% | -0.62% | 0.78x | 1.1 | 2026-12-29T18:48:28.781001+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | GENIUS/USD | 0.2056 | 50.868 | 66.123 | +8.61% | -2.38% | 0.66x | 19.5 | 2026-12-29T18:48:28.781001+00:00 | Not calibrated | WEAK 25/100 | EXTREME 98/100 | Do nothing | WATCH |
| 10 | PEARL/USD | 1.3932 | 47.318 | 54.484 | +2.59% | +0.12% | 0.22x | 0.7 | 2026-12-29T18:48:28.781001+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TRX/USD | 0.286208 | 40.893 | 41.608 | +0.67% | +0.02% | 0.92x | 0.9 | 2026-12-29T18:48:28.781001+00:00 | Not calibrated | WEAK 40/100 | HIGH 62/100 | Watch | WATCH |
| 12 | POPCAT/USD | 0.0227 | 34.635 | 29.059 | +1.29% | +0.22% | 1.45x | 22.1 | 2026-12-29T18:48:28.781001+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 88.606 | 0.11254 | -1.03% | 0.11x |
| 2 | STRK/USD | 80.410 | 0.05986 | -1.61% | 0.48x |
| 3 | ZEC/USD | 74.096 | 840.36 | -0.29% | 3.21x |
| 4 | NEAR/USD | 68.436 | 2.2611 | -0.45% | 1.51x |
| 5 | GENIUS/USD | 66.123 | 0.2056 | -2.38% | 0.66x |
| 6 | ZRX/USD | 65.524 | 0.06603 | +0.49% | 0.75x |
| 7 | PENGU/USD | 58.654 | 0.00327 | +0.15% | 1.24x |
| 8 | CC/USD | 58.280 | 0.09018 | -0.62% | 0.78x |
| 9 | FIGHT/USD | 58.116 | 0.02142 | -0.92% | 1.00x |
| 10 | PEARL/USD | 54.484 | 1.3932 | +0.12% | 0.22x |
| 11 | TRX/USD | 41.608 | 0.286208 | +0.02% | 0.92x |
| 12 | POPCAT/USD | 29.059 | 0.0227 | +0.22% | 1.45x |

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

- Persisted scans: 5838; predictions: 56127; observations: 3525600.
- Matured sampled outcomes across 1/6/24/48h: 170901; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 52588826231 · **Generation:** 5838 · **Legacy run:** 52588826231
**Main quote time:** 2026-12-29T18:48:35.358929+00:00 · **Legacy report time:** 2026-12-29T18:49:07.262010+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 840.36 | 87.65 | -0.29% | 3.21x | STRONG 74/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD | 0.11254 | 74.51 | -1.03% | 0.11x | WEAK 37/100 | EXTREME 86/100 | Do nothing |
| 3 | NEAR/USD | 2.2611 | 71.24 | -0.45% | 1.51x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 4 | STRK/USD | 0.05986 | 67.21 | -1.61% | 0.48x | WEAK 29/100 | EXTREME 92/100 | Do nothing |
| 5 | ZRX/USD | 0.06603 | 65.43 | +0.49% | 0.75x | MODERATE 53/100 | EXTREME 87/100 | Do nothing |
| 6 | PENGU/USD ⭐ | 0.00327 | 61.84 | +0.15% | 1.24x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 7 | FIGHT/USD | 0.02142 | 53.55 | -0.92% | 1.00x | WEAK 22/100 | EXTREME 95/100 | Do nothing |
| 8 | CC/USD | 0.09018 | 53.00 | -0.62% | 0.78x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 9 | GENIUS/USD | 0.2056 | 50.87 | -2.38% | 0.66x | WEAK 25/100 | EXTREME 98/100 | Do nothing |
| 10 | PEARL/USD | 1.3932 | 47.32 | +0.12% | 0.22x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 11 | TRX/USD | 0.286208 | 40.89 | +0.02% | 0.92x | WEAK 40/100 | HIGH 62/100 | Watch |
| 12 | POPCAT/USD | 0.0227 | 34.63 | +0.22% | 1.45x | MODERATE 52/100 | VERY_HIGH 79/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD | 0.3363 | 82.34 | +1.60% | 2.42x | 2542 | STRONG 91/100 | HIGH 66/100 | Consider small entry |
| 2 | PENGU/USD ⭐ | 0.003276 | 71.89 | +0.15% | 1.24x | 6816 | STRONG 71/100 | HIGH 62/100 | Watch |

**Same-run overlap:** PENGU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
