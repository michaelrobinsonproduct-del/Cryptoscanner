# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T04:04:36.073634+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48468534307
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9825bb2657a648093fc48ec8866b2602744f6997 (atomic ledger/results publication)
**Ledger generation:** 3628 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 362.53 | 70.100 | 62.196 | +1.48% | -0.02% | 1.80x | 6.3 | 2026-12-10T04:04:29.816714+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 25.566 | 64.589 | 65.474 | +2.86% | +0.08% | 0.87x | 11.0 | 2026-12-10T04:04:29.816714+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ZEC/USD | 803.93 | 56.965 | 58.954 | +1.16% | +0.27% | 0.67x | 8.3 | 2026-12-10T04:04:29.816714+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | TRUST/USD | 0.0809 | 54.574 | 65.116 | +5.20% | -1.42% | 0.65x | 28.4 | 2026-12-10T04:04:29.816714+00:00 | Not calibrated | WEAK 22/100 | EXTREME 92/100 | Do nothing | WATCH |
| 5 | TAO/USD | 151.1448 | 51.268 | 56.952 | +0.68% | +0.05% | 0.41x | 5.6 | 2026-12-10T04:04:29.816714+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | FET/USD | 0.0886 | 50.481 | 49.138 | +1.96% | +0.34% | 0.96x | 22.6 | 2026-12-10T04:04:29.816714+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.4506 | 37.812 | 32.902 | +0.83% | +0.38% | 1.30x | 11.0 | 2026-12-10T04:04:29.816714+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 8 | CC/USD | 0.07038 | 31.980 | 35.625 | +0.30% | -0.07% | 0.67x | 2.8 | 2026-12-10T04:04:29.816714+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | ZAMA/USD | 0.04121 | 30.793 | 36.741 | +1.38% | +0.56% | 0.13x | 7.3 | 2026-12-10T04:04:29.816714+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | EUL/USD | 0.736 | 17.207 | 21.992 | +1.24% | +0.00% | 0.52x | 35.5 | 2026-12-10T04:04:29.816714+00:00 | Not calibrated | WEAK 14/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 65.474 | 25.566 | +0.08% | 0.87x |
| 2 | TRUST/USD | 65.116 | 0.0809 | -1.42% | 0.65x |
| 3 | XMR/USD | 62.196 | 362.53 | -0.02% | 1.80x |
| 4 | ZEC/USD | 58.954 | 803.93 | +0.27% | 0.67x |
| 5 | TAO/USD | 56.952 | 151.1448 | +0.05% | 0.41x |
| 6 | FET/USD | 49.138 | 0.0886 | +0.34% | 0.96x |
| 7 | ZAMA/USD | 36.741 | 0.04121 | +0.56% | 0.13x |
| 8 | CC/USD | 35.625 | 0.07038 | -0.07% | 0.67x |
| 9 | PEARL/USD | 32.902 | 1.4506 | +0.38% | 1.30x |
| 10 | EUL/USD | 21.992 | 0.736 | +0.00% | 0.52x |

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

- Persisted scans: 3628; predictions: 34105; observations: 2198110.
- Matured sampled outcomes across 1/6/24/48h: 96073; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 637 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48468534307 · **Generation:** 3628 · **Legacy run:** 48468534307
**Main quote time:** 2026-12-10T04:04:36.073634+00:00 · **Legacy report time:** 2026-12-10T04:05:15.221078+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 362.53 | 70.10 | -0.02% | 1.80x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 25.566 | 64.59 | +0.08% | 0.87x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 3 | ZEC/USD | 803.93 | 56.97 | +0.27% | 0.67x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 4 | TRUST/USD | 0.0809 | 54.57 | -1.42% | 0.65x | WEAK 22/100 | EXTREME 92/100 | Do nothing |
| 5 | TAO/USD | 151.1448 | 51.27 | +0.05% | 0.41x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 6 | FET/USD | 0.0886 | 50.48 | +0.34% | 0.96x | MODERATE 45/100 | VERY_HIGH 74/100 | Watch |
| 7 | PEARL/USD | 1.4506 | 37.81 | +0.38% | 1.30x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 8 | CC/USD | 0.07038 | 31.98 | -0.07% | 0.67x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | ZAMA/USD | 0.04121 | 30.79 | +0.56% | 0.13x | MODERATE 45/100 | VERY_HIGH 82/100 | Watch |
| 10 | EUL/USD | 0.736 | 17.21 | +0.00% | 0.52x | WEAK 14/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 363.39 | 59.86 | +0.23% | 1.07x | 8173 | STRONG 75/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
