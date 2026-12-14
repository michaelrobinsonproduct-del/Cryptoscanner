# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T15:02:38.116965+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49315788948
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cb1822c7fad6eb13915b816ba8d5fc167f624a1f (atomic ledger/results publication)
**Ledger generation:** 4123 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 158.9894 | 102.076 | 95.409 | +7.23% | +0.14% | 1.60x | 9.2 | 2026-12-14T15:02:29.899876+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | HYPE/USD | 63.11 | 81.213 | 72.325 | +2.70% | +0.10% | 1.84x | 3.2 | 2026-12-14T15:02:29.899876+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 3 | MON/USD | 0.00737 | 71.837 | 71.157 | +9.02% | -1.36% | 1.75x | 27.1 | 2026-12-14T15:02:29.899876+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 4 | SOL/USD | 57.94 | 69.491 | 59.490 | +0.89% | +0.44% | 1.78x | 3.5 | 2026-12-14T15:02:29.899876+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.8033 | 59.618 | 69.760 | +9.64% | -0.97% | 0.47x | 18.7 | 2026-12-14T15:02:29.899876+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | PUMP/USD | 0.002501 | 58.111 | 54.474 | +3.48% | -0.12% | 1.42x | 8.0 | 2026-12-14T15:02:29.899876+00:00 | Not calibrated | MODERATE 49/100 | HIGH 66/100 | Watch | WATCH |
| 7 | MOG/USD | 6.1e-08 | 54.827 | 56.267 | +10.47% | +0.67% | 0.52x | 42.7 | 2026-12-14T15:02:29.899876+00:00 | Not calibrated | WEAK 42/100 | EXTREME 97/100 | Do nothing | WATCH |
| 8 | TIA/USD | 0.2435 | 53.559 | 54.670 | +3.48% | -0.21% | 0.99x | 4.1 | 2026-12-14T15:02:29.899876+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 9 | CAP/USD | 0.131314 | 46.493 | 49.708 | +2.54% | +0.01% | 0.67x | 6.0 | 2026-12-14T15:02:29.899876+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5643 | 45.282 | 40.149 | +1.44% | +0.00% | 1.51x | 5.3 | 2026-12-14T15:02:29.899876+00:00 | Not calibrated | MODERATE 58/100 | HIGH 60/100 | Watch | WATCH |
| 11 | SAPIEN/USD | 0.0396 | 43.763 | 59.103 | +10.09% | -2.95% | 0.94x | 35.6 | 2026-12-14T15:02:29.899876+00:00 | Not calibrated | WEAK 12/100 | EXTREME 89/100 | Do nothing | WATCH |
| 12 | UNI/USD | 4.0227 | 42.280 | 47.898 | +1.69% | +0.20% | 0.34x | 6.4 | 2026-12-14T15:02:29.899876+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 95.409 | 158.9894 | +0.14% | 1.60x |
| 2 | HYPE/USD | 72.325 | 63.11 | +0.10% | 1.84x |
| 3 | MON/USD | 71.157 | 0.00737 | -1.36% | 1.75x |
| 4 | TRUMP/USD | 69.760 | 0.8033 | -0.97% | 0.47x |
| 5 | SOL/USD | 59.490 | 57.94 | +0.44% | 1.78x |
| 6 | SAPIEN/USD | 59.103 | 0.0396 | -2.95% | 0.94x |
| 7 | MOG/USD | 56.267 | 6.1e-08 | +0.67% | 0.52x |
| 8 | TIA/USD | 54.670 | 0.2435 | -0.21% | 0.99x |
| 9 | PUMP/USD | 54.474 | 0.002501 | -0.12% | 1.42x |
| 10 | CAP/USD | 49.708 | 0.131314 | +0.01% | 0.67x |
| 11 | UNI/USD | 47.898 | 4.0227 | +0.20% | 0.34x |
| 12 | DOT/USD | 40.149 | 0.5643 | +0.00% | 1.51x |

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

- Persisted scans: 4123; predictions: 39648; observations: 2494401.
- Matured sampled outcomes across 1/6/24/48h: 117655; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49315788948 · **Generation:** 4123 · **Legacy run:** 49315788948
**Main quote time:** 2026-12-14T15:02:38.116965+00:00 · **Legacy report time:** 2026-12-14T15:03:37.631656+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 158.9894 | 102.08 | +0.14% | 1.60x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD ⭐ | 63.11 | 81.21 | +0.10% | 1.84x | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | MON/USD | 0.00737 | 71.84 | -1.36% | 1.75x | MODERATE 46/100 | VERY_HIGH 77/100 | Do nothing |
| 4 | SOL/USD ⭐ | 57.94 | 69.49 | +0.44% | 1.78x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 5 | TRUMP/USD | 0.8033 | 59.62 | -0.97% | 0.47x | WEAK 30/100 | EXTREME 87/100 | Do nothing |
| 6 | PUMP/USD | 0.002501 | 58.11 | -0.12% | 1.42x | MODERATE 49/100 | HIGH 66/100 | Watch |
| 7 | MOG/USD | 6.1e-08 | 54.83 | +0.67% | 0.52x | WEAK 42/100 | EXTREME 97/100 | Do nothing |
| 8 | TIA/USD | 0.2435 | 53.56 | -0.21% | 0.99x | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing |
| 9 | CAP/USD | 0.131314 | 46.49 | +0.01% | 0.67x | WEAK 43/100 | VERY_HIGH 75/100 | Watch |
| 10 | DOT/USD | 0.5643 | 45.28 | +0.00% | 1.51x | MODERATE 58/100 | HIGH 60/100 | Watch |
| 11 | SAPIEN/USD | 0.0396 | 43.76 | -2.95% | 0.94x | WEAK 12/100 | EXTREME 89/100 | Do nothing |
| 12 | UNI/USD | 4.0227 | 42.28 | +0.20% | 0.34x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 159.1667 | 87.81 | +0.14% | 1.60x | 7672 | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD ⭐ | 63.38 | 83.87 | +0.10% | 1.84x | 11572 | STRONG 87/100 | HIGH 55/100 | Watch |
| 3 | MORPHO/USD | 1.36125 | 69.54 | +0.09% | 3.79x | 1706 | STRONG 80/100 | HIGH 67/100 | Watch |
| 4 | SOL/USD ⭐ | 58.01 | 65.11 | +0.44% | 1.78x | 26240 | STRONG 88/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TAO/USD, HYPE/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
