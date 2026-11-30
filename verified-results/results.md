# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T14:04:21.467298+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46434053001
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** a6b0465434eb0fcaa3299898cc5ac6b7ac95a7f0 (atomic ledger/results publication)
**Ledger generation:** 2453 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SKY/USD | 0.05005 | 100.331 | 77.181 | +6.83% | +1.63% | 3.70x | 4.0 | 2026-11-30T14:04:12.585116+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | XDG/USD | 0.0577671 | 68.692 | 55.132 | +0.57% | -0.29% | 10.71x | 3.0 | 2026-11-30T14:04:12.585116+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 3 | DRV/USD | 0.37861 | 58.012 | 45.540 | +2.02% | -0.51% | 5.16x | 8.2 | 2026-11-30T14:04:12.585116+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 4 | SYRUP/USD | 0.07386 | 56.552 | 62.121 | +7.50% | +0.14% | 0.38x | 28.4 | 2026-11-30T14:04:12.585116+00:00 | Not calibrated | WEAK 38/100 | EXTREME 94/100 | Do nothing | WATCH |
| 5 | SHIB/USD | 3.637e-06 | 50.561 | 39.924 | +1.34% | -0.87% | 3.14x | 5.5 | 2026-11-30T14:04:12.585116+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 6 | 2Z/USD | 0.01658 | 49.637 | 53.218 | +5.74% | -0.60% | 0.94x | 36.2 | 2026-11-30T14:04:12.585116+00:00 | Not calibrated | WEAK 15/100 | EXTREME 92/100 | Do nothing | WATCH |
| 7 | USELESS/USD | 0.07889 | 47.774 | 66.980 | +9.18% | -2.34% | 0.25x | 26.7 | 2026-11-30T14:04:12.585116+00:00 | Not calibrated | WEAK 19/100 | EXTREME 97/100 | Do nothing | WATCH |
| 8 | PONS/USD | 0.1211 | 46.981 | 33.218 | +1.25% | -0.25% | 15.91x | 16.5 | 2026-11-30T14:04:12.585116+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | CAP/USD | 0.093895 | 43.139 | 48.952 | +2.88% | -0.32% | 0.58x | 5.8 | 2026-11-30T14:04:12.585116+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | AAVE/USD | 92.05 | 38.313 | 36.398 | +0.48% | -0.77% | 1.57x | 5.4 | 2026-11-30T14:04:12.585116+00:00 | Not calibrated | WEAK 39/100 | HIGH 66/100 | Watch | WATCH |
| 11 | ATOM/USD | 1.1789 | 37.090 | 35.587 | +1.49% | +0.20% | 1.05x | 12.7 | 2026-11-30T14:04:12.585116+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 12 | XCN/USD | 0.00297 | 34.980 | 28.266 | +1.02% | -1.00% | 2.17x | 33.7 | 2026-11-30T14:04:12.585116+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 77/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SKY/USD | 77.181 | 0.05005 | +1.63% | 3.70x |
| 2 | USELESS/USD | 66.980 | 0.07889 | -2.34% | 0.25x |
| 3 | SYRUP/USD | 62.121 | 0.07386 | +0.14% | 0.38x |
| 4 | XDG/USD | 55.132 | 0.0577671 | -0.29% | 10.71x |
| 5 | 2Z/USD | 53.218 | 0.01658 | -0.60% | 0.94x |
| 6 | CAP/USD | 48.952 | 0.093895 | -0.32% | 0.58x |
| 7 | DRV/USD | 45.540 | 0.37861 | -0.51% | 5.16x |
| 8 | SHIB/USD | 39.924 | 3.637e-06 | -0.87% | 3.14x |
| 9 | AAVE/USD | 36.398 | 92.05 | -0.77% | 1.57x |
| 10 | ATOM/USD | 35.587 | 1.1789 | +0.20% | 1.05x |
| 11 | PONS/USD | 33.218 | 0.1211 | -0.25% | 15.91x |
| 12 | XCN/USD | 28.266 | 0.00297 | -1.00% | 2.17x |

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

- Persisted scans: 2453; predictions: 21779; observations: 1486283.
- Matured sampled outcomes across 1/6/24/48h: 56275; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 187 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46434053001 · **Generation:** 2453 · **Legacy run:** 46434053001
**Main quote time:** 2026-11-30T14:04:21.467298+00:00 · **Legacy report time:** 2026-11-30T14:05:14.440948+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.05005 | 100.33 | +1.63% | 3.70x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | XDG/USD | 0.0577671 | 68.69 | -0.29% | 10.71x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 3 | DRV/USD | 0.37861 | 58.01 | -0.51% | 5.16x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 4 | SYRUP/USD | 0.07386 | 56.55 | +0.14% | 0.38x | WEAK 38/100 | EXTREME 94/100 | Do nothing |
| 5 | SHIB/USD | 3.637e-06 | 50.56 | -0.87% | 3.14x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 6 | 2Z/USD ⭐ | 0.01658 | 49.64 | -0.60% | 0.94x | WEAK 25/100 | EXTREME 92/100 | Do nothing |
| 7 | USELESS/USD | 0.07889 | 47.77 | -2.34% | 0.25x | WEAK 19/100 | EXTREME 97/100 | Do nothing |
| 8 | PONS/USD | 0.1211 | 46.98 | -0.25% | 15.91x | MODERATE 48/100 | VERY_HIGH 72/100 | Watch |
| 9 | CAP/USD | 0.093895 | 43.14 | -0.32% | 0.58x | WEAK 27/100 | EXTREME 88/100 | Do nothing |
| 10 | AAVE/USD | 92.05 | 38.31 | -0.77% | 1.57x | WEAK 39/100 | HIGH 66/100 | Watch |
| 11 | ATOM/USD | 1.1789 | 37.09 | +0.20% | 1.05x | MODERATE 49/100 | VERY_HIGH 80/100 | Watch |
| 12 | XCN/USD | 0.00297 | 34.98 | -1.00% | 2.17x | WEAK 37/100 | VERY_HIGH 77/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.05029 | 87.11 | +2.19% | 3.68x | 4749 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | 2Z/USD ⭐ | 0.01662 | 66.47 | +0.24% | 1.11x | 1640 | STRONG 78/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** SKY/USD, 2Z/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
