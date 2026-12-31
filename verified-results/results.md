# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T15:50:31.119453+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52993114812
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0dbc2190e7eb46ad458660a65e5110f19b4dbcec (atomic ledger/results publication)
**Ledger generation:** 6064 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 70.63 | 96.857 | 98.585 | +6.74% | -0.37% | 1.01x | 2.8 | 2026-12-31T15:50:24.620892+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 2 | STRK/USD | 0.07948 | 88.716 | 96.856 | +8.00% | +0.01% | 0.18x | 6.3 | 2026-12-31T15:50:24.620892+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ACU/USD | 0.1135 | 88.522 | 75.433 | +7.99% | +0.18% | 2.22x | 8.8 | 2026-12-31T15:50:24.620892+00:00 | Not calibrated | STRONG 89/100 | HIGH 60/100 | Watch | WATCH |
| 4 | ZEC/USD | 1030.48 | 84.243 | 93.637 | +5.87% | -0.75% | 0.43x | 4.9 | 2026-12-31T15:50:24.620892+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ATOM/USD | 0.9707 | 66.310 | 73.542 | +5.99% | +0.00% | 0.28x | 2.1 | 2026-12-31T15:50:24.620892+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | ETH/USD | 1618.77 | 65.320 | 64.856 | +1.52% | -0.46% | 1.28x | 1.5 | 2026-12-31T15:50:24.620892+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.003602 | 60.628 | 70.382 | +3.45% | -1.26% | 0.66x | 8.3 | 2026-12-31T15:50:24.620892+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 8 | XBT/USD | 50099.7 | 56.067 | 57.123 | +0.30% | -0.32% | 1.05x | 0.0 | 2026-12-31T15:50:24.620892+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 9 | LTC/USD | 40.8 | 53.985 | 63.704 | +1.59% | -0.46% | 0.26x | 4.9 | 2026-12-31T15:50:24.620892+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ADA/USD | 0.126983 | 48.508 | 52.670 | +0.37% | -0.49% | 0.83x | 6.7 | 2026-12-31T15:50:24.620892+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | PAXG/USD | 3552.37 | 45.333 | 50.626 | +1.29% | -0.12% | 0.53x | 1.5 | 2026-12-31T15:50:24.620892+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | BNB/USD | 466.88 | 42.064 | 40.264 | +0.67% | -0.36% | 1.36x | 2.1 | 2026-12-31T15:50:24.620892+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 98.585 | 70.63 | -0.37% | 1.01x |
| 2 | STRK/USD | 96.856 | 0.07948 | +0.01% | 0.18x |
| 3 | ZEC/USD | 93.637 | 1030.48 | -0.75% | 0.43x |
| 4 | ACU/USD | 75.433 | 0.1135 | +0.18% | 2.22x |
| 5 | ATOM/USD | 73.542 | 0.9707 | +0.00% | 0.28x |
| 6 | PUMP/USD | 70.382 | 0.003602 | -1.26% | 0.66x |
| 7 | ETH/USD | 64.856 | 1618.77 | -0.46% | 1.28x |
| 8 | LTC/USD | 63.704 | 40.8 | -0.46% | 0.26x |
| 9 | XBT/USD | 57.123 | 50099.7 | -0.32% | 1.05x |
| 10 | ADA/USD | 52.670 | 0.126983 | -0.49% | 0.83x |
| 11 | PAXG/USD | 50.626 | 3552.37 | -0.12% | 0.53x |
| 12 | BNB/USD | 40.264 | 466.88 | -0.36% | 1.36x |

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

- Persisted scans: 6064; predictions: 58788; observations: 3662263.
- Matured sampled outcomes across 1/6/24/48h: 181075; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1273 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52993114812 · **Generation:** 6064 · **Legacy run:** 52993114812
**Main quote time:** 2026-12-31T15:50:31.119453+00:00 · **Legacy report time:** 2026-12-31T15:51:12.183616+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 70.63 | 96.86 | -0.37% | 1.01x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 2 | STRK/USD | 0.07948 | 88.72 | +0.01% | 0.18x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 3 | ACU/USD ⭐ | 0.1135 | 88.52 | +0.18% | 2.22x | STRONG 99/100 | HIGH 60/100 | Watch |
| 4 | ZEC/USD | 1030.48 | 84.24 | -0.75% | 0.43x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 5 | ATOM/USD | 0.9707 | 66.31 | +0.00% | 0.28x | MODERATE 53/100 | VERY_HIGH 75/100 | Watch |
| 6 | ETH/USD | 1618.77 | 65.32 | -0.46% | 1.28x | WEAK 43/100 | HIGH 61/100 | Watch |
| 7 | PUMP/USD | 0.003602 | 60.63 | -1.26% | 0.66x | WEAK 35/100 | VERY_HIGH 80/100 | Do nothing |
| 8 | XBT/USD | 50099.7 | 56.07 | -0.32% | 1.05x | WEAK 38/100 | HIGH 68/100 | Watch |
| 9 | LTC/USD | 40.8 | 53.98 | -0.46% | 0.26x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ADA/USD | 0.126983 | 48.51 | -0.49% | 0.83x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 11 | PAXG/USD | 3552.37 | 45.33 | -0.12% | 0.53x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | BNB/USD | 466.88 | 42.06 | -0.36% | 1.36x | WEAK 41/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ACU/USD ⭐ | 0.1129 | 78.29 | +0.18% | 2.22x | 13308 | STRONG 94/100 | HIGH 60/100 | Watch |

**Same-run overlap:** ACU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
