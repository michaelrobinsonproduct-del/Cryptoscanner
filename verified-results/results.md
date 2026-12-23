# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T18:56:38.603680+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51410206296
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5c2c4b33586a9eed634c4a94835017d1c3a59f9f (atomic ledger/results publication)
**Ledger generation:** 5183 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.129 | 96.915 | 86.865 | +6.09% | -0.99% | 5.35x | 7.8 | 2026-12-23T18:56:30.764388+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 30.8 | 82.729 | 79.966 | +4.19% | +0.89% | 0.83x | 3.6 | 2026-12-23T18:56:30.764388+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ONDO/USD | 0.16172 | 76.391 | 59.008 | +3.12% | +0.92% | 2.28x | 9.9 | 2026-12-23T18:56:30.764388+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | RIVER/USD | 1.1617 | 69.079 | 50.526 | +4.19% | +0.71% | 4.44x | 22.2 | 2026-12-23T18:56:30.764388+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.002671 | 66.723 | 47.768 | +1.67% | +0.79% | 6.41x | 7.5 | 2026-12-23T18:56:30.764388+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 6 | HYPE/USD | 69.22 | 61.916 | 61.429 | +1.12% | +0.84% | 0.63x | 2.9 | 2026-12-23T18:56:30.764388+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | MON/USD | 0.00831 | 58.105 | 63.188 | +4.00% | +0.36% | 0.31x | 12.1 | 2026-12-23T18:56:30.764388+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | LTC/USD | 42.77 | 56.860 | 58.278 | +0.64% | -0.07% | 0.89x | 2.3 | 2026-12-23T18:56:30.764388+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | XPL/USD | 0.02445 | 47.631 | 36.419 | +1.03% | +0.24% | 2.00x | 4.1 | 2026-12-23T18:56:30.764388+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 10 | LIGHTER/USD | 2.339 | 47.380 | 35.696 | +0.65% | +0.77% | 1.78x | 8.6 | 2026-12-23T18:56:30.764388+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 11 | UNI/USD | 4.4108 | 46.564 | 43.549 | +0.87% | +0.86% | 0.87x | 4.8 | 2026-12-23T18:56:30.764388+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 12 | WLD/USD | 0.2566 | 38.191 | 52.125 | +3.01% | -2.63% | 0.92x | 11.7 | 2026-12-23T18:56:30.764388+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 78/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENA/USD | 86.865 | 0.129 | -0.99% | 5.35x |
| 2 | VVV/USD | 79.966 | 30.8 | +0.89% | 0.83x |
| 3 | MON/USD | 63.188 | 0.00831 | +0.36% | 0.31x |
| 4 | HYPE/USD | 61.429 | 69.22 | +0.84% | 0.63x |
| 5 | ONDO/USD | 59.008 | 0.16172 | +0.92% | 2.28x |
| 6 | LTC/USD | 58.278 | 42.77 | -0.07% | 0.89x |
| 7 | WLD/USD | 52.125 | 0.2566 | -2.63% | 0.92x |
| 8 | RIVER/USD | 50.526 | 1.1617 | +0.71% | 4.44x |
| 9 | PUMP/USD | 47.768 | 0.002671 | +0.79% | 6.41x |
| 10 | UNI/USD | 43.549 | 4.4108 | +0.86% | 0.87x |
| 11 | XPL/USD | 36.419 | 0.02445 | +0.24% | 2.00x |
| 12 | LIGHTER/USD | 35.696 | 2.339 | +0.77% | 1.78x |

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

- Persisted scans: 5183; predictions: 50071; observations: 3130235.
- Matured sampled outcomes across 1/6/24/48h: 147650; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1068 (sampled only; not a success-rate estimate).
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

**Writer:** 51410206296 · **Generation:** 5183 · **Legacy run:** 51410206296
**Main quote time:** 2026-12-23T18:56:38.603680+00:00 · **Legacy report time:** 2026-12-23T18:57:37.335871+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD | 0.129 | 96.91 | -0.99% | 5.35x | STRONG 78/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 30.8 | 82.73 | +0.89% | 0.83x | STRONG 71/100 | HIGH 62/100 | Watch |
| 3 | ONDO/USD ⭐ | 0.16172 | 76.39 | +0.92% | 2.28x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | RIVER/USD ⭐ | 1.1617 | 69.08 | +0.71% | 4.44x | STRONG 90/100 | VERY_HIGH 72/100 | Watch |
| 5 | PUMP/USD ⭐ | 0.002671 | 66.72 | +0.79% | 6.41x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 6 | HYPE/USD | 69.22 | 61.92 | +0.84% | 0.63x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 7 | MON/USD | 0.00831 | 58.11 | +0.36% | 0.31x | MODERATE 54/100 | VERY_HIGH 76/100 | Watch |
| 8 | LTC/USD | 42.77 | 56.86 | -0.07% | 0.89x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 9 | XPL/USD | 0.02445 | 47.63 | +0.24% | 2.00x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 10 | LIGHTER/USD ⭐ | 2.339 | 47.38 | +0.77% | 1.78x | STRONG 79/100 | HIGH 60/100 | Consider small entry |
| 11 | UNI/USD | 4.4108 | 46.56 | +0.86% | 0.87x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 12 | WLD/USD | 0.2566 | 38.19 | -2.63% | 0.92x | WEAK 19/100 | VERY_HIGH 78/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.1689 | 81.53 | +0.71% | 4.44x | 3042 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | ONDO/USD ⭐ | 0.16205 | 77.15 | +0.92% | 2.28x | 10770 | STRONG 99/100 | HIGH 61/100 | Consider small entry |
| 3 | PUMP/USD ⭐ | 0.002677 | 61.15 | +0.79% | 6.41x | 5191 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 4 | LIGHTER/USD ⭐ | 2.34 | 38.98 | +0.77% | 1.78x | 4201 | STRONG 74/100 | HIGH 60/100 | Watch |

**Same-run overlap:** ONDO/USD, RIVER/USD, PUMP/USD, LIGHTER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
