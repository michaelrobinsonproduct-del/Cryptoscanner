# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T20:34:36.342502+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48398258601
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8605c60a705092a5e0c850bfa0f53b5b9587f52f (atomic ledger/results publication)
**Ledger generation:** 3586 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 49704.4 | 86.009 | 89.875 | +5.10% | -0.31% | 0.77x | 1.6 | 2026-12-09T20:34:27.452243+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 2 | HYPE/USD | 62 | 80.100 | 85.013 | +4.52% | -0.32% | 0.67x | 3.2 | 2026-12-09T20:34:27.452243+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | PEARL/USD | 1.4235 | 76.697 | 64.730 | +4.73% | -0.61% | 2.70x | 0.7 | 2026-12-09T20:34:27.452243+00:00 | Not calibrated | MODERATE 68/100 | HIGH 66/100 | Watch | WATCH |
| 4 | CAP/USD | 0.092662 | 74.466 | 76.554 | +11.13% | -0.72% | 1.15x | 12.5 | 2026-12-09T20:34:27.452243+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | ETH/USD | 1485.05 | 74.049 | 80.650 | +3.97% | -0.36% | 0.52x | 4.2 | 2026-12-09T20:34:27.452243+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | LINK/USD | 7.34176 | 71.436 | 58.160 | +1.04% | -0.34% | 2.50x | 8.3 | 2026-12-09T20:34:27.452243+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 61.1 | 61.726 | 70.018 | +2.38% | -0.60% | 0.47x | 3.3 | 2026-12-09T20:34:27.452243+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XRP/USD | 0.80295 | 61.336 | 66.885 | +1.83% | -0.47% | 0.68x | 1.9 | 2026-12-09T20:34:27.452243+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | LTC/USD | 35.36 | 53.523 | 59.534 | +1.20% | -0.25% | 0.53x | 5.7 | 2026-12-09T20:34:27.452243+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | BNB/USD | 452.05 | 51.973 | 45.547 | +1.37% | -0.52% | 1.90x | 3.8 | 2026-12-09T20:34:27.452243+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 11 | AAVE/USD | 90.14 | 50.678 | 57.745 | +1.84% | -0.66% | 0.62x | 6.7 | 2026-12-09T20:34:27.452243+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ADA/USD | 0.128465 | 47.585 | 56.827 | +0.74% | -0.84% | 0.50x | 6.7 | 2026-12-09T20:34:27.452243+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 89.875 | 49704.4 | -0.31% | 0.77x |
| 2 | HYPE/USD | 85.013 | 62 | -0.32% | 0.67x |
| 3 | ETH/USD | 80.650 | 1485.05 | -0.36% | 0.52x |
| 4 | CAP/USD | 76.554 | 0.092662 | -0.72% | 1.15x |
| 5 | SOL/USD | 70.018 | 61.1 | -0.60% | 0.47x |
| 6 | XRP/USD | 66.885 | 0.80295 | -0.47% | 0.68x |
| 7 | PEARL/USD | 64.730 | 1.4235 | -0.61% | 2.70x |
| 8 | LTC/USD | 59.534 | 35.36 | -0.25% | 0.53x |
| 9 | LINK/USD | 58.160 | 7.34176 | -0.34% | 2.50x |
| 10 | AAVE/USD | 57.745 | 90.14 | -0.66% | 0.62x |
| 11 | ADA/USD | 56.827 | 0.128465 | -0.84% | 0.50x |
| 12 | BNB/USD | 45.547 | 452.05 | -0.52% | 1.90x |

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

- Persisted scans: 3586; predictions: 33760; observations: 2172994.
- Matured sampled outcomes across 1/6/24/48h: 94747; gap abstentions: 36541. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48398258601 · **Generation:** 3586 · **Legacy run:** 48398258601
**Main quote time:** 2026-12-09T20:34:36.342502+00:00 · **Legacy report time:** 2026-12-09T20:35:15.226123+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 49704.4 | 86.01 | -0.31% | 0.77x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 2 | HYPE/USD | 62 | 80.10 | -0.32% | 0.67x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 3 | PEARL/USD | 1.4235 | 76.70 | -0.61% | 2.70x | MODERATE 68/100 | HIGH 66/100 | Watch |
| 4 | CAP/USD | 0.092662 | 74.47 | -0.72% | 1.15x | WEAK 42/100 | VERY_HIGH 74/100 | Watch |
| 5 | ETH/USD | 1485.05 | 74.05 | -0.36% | 0.52x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 6 | LINK/USD | 7.34176 | 71.44 | -0.34% | 2.50x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 61.1 | 61.73 | -0.60% | 0.47x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 8 | XRP/USD | 0.80295 | 61.34 | -0.47% | 0.68x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | LTC/USD | 35.36 | 53.52 | -0.25% | 0.53x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | BNB/USD | 452.05 | 51.97 | -0.52% | 1.90x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 11 | AAVE/USD | 90.14 | 50.68 | -0.66% | 0.62x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ADA/USD | 0.128465 | 47.58 | -0.84% | 0.50x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 49758.1 | 100.00 | +0.36% | 1.03x | 170385 | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | AERO/USD | 0.3258 | 81.31 | +0.59% | 2.79x | 3875 | STRONG 86/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
