# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T05:12:49.747381+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47754202546
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 8b3f0f6275af4d0479de3a9ba965d1742589a8ae (atomic ledger/results publication)
**Ledger generation:** 3345 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1488.86 | 96.883 | 81.945 | +4.07% | +0.51% | 2.24x | 3.0 | 2026-12-07T05:12:43.601036+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 24.23 | 84.402 | 61.909 | +3.26% | +1.50% | 23.70x | 12.0 | 2026-12-07T05:12:43.601036+00:00 | Not calibrated | STRONG 92/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | LINK/USD | 7.71561 | 84.285 | 67.055 | +2.26% | +0.45% | 8.31x | 7.5 | 2026-12-07T05:12:43.601036+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | PEPE/USD | 3.575e-06 | 81.348 | 65.366 | +1.88% | +0.20% | 3.52x | 5.6 | 2026-12-07T05:12:43.601036+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XRP/USD | 0.78433 | 74.807 | 67.940 | +1.97% | +0.09% | 1.64x | 1.7 | 2026-12-07T05:12:43.601036+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0498907 | 74.354 | 67.118 | +1.82% | +0.15% | 1.65x | 1.3 | 2026-12-07T05:12:43.601036+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XBT/USD | 47592 | 72.045 | 70.586 | +2.60% | +0.11% | 1.09x | 5.2 | 2026-12-07T05:12:43.601036+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.04638 | 65.710 | 59.527 | +2.20% | -0.11% | 1.67x | 2.2 | 2026-12-07T05:12:43.601036+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 9 | BNB/USD | 463.92 | 65.397 | 49.574 | +1.27% | +0.16% | 11.37x | 3.0 | 2026-12-07T05:12:43.601036+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SOL/USD | 61.93 | 65.389 | 63.121 | +1.28% | +0.21% | 1.12x | 1.6 | 2026-12-07T05:12:43.601036+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 11 | LTC/USD | 35.7 | 64.330 | 69.980 | +2.94% | +0.48% | 0.20x | 11.2 | 2026-12-07T05:12:43.601036+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | PONS/USD | 0.0995 | 63.558 | 64.745 | +6.30% | +0.82% | 0.47x | 20.1 | 2026-12-07T05:12:43.601036+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 81.945 | 1488.86 | +0.51% | 2.24x |
| 2 | XBT/USD | 70.586 | 47592 | +0.11% | 1.09x |
| 3 | LTC/USD | 69.980 | 35.7 | +0.48% | 0.20x |
| 4 | XRP/USD | 67.940 | 0.78433 | +0.09% | 1.64x |
| 5 | XDG/USD | 67.118 | 0.0498907 | +0.15% | 1.65x |
| 6 | LINK/USD | 67.055 | 7.71561 | +0.45% | 8.31x |
| 7 | PEPE/USD | 65.366 | 3.575e-06 | +0.20% | 3.52x |
| 8 | PONS/USD | 64.745 | 0.0995 | +0.82% | 0.47x |
| 9 | SOL/USD | 63.121 | 61.93 | +0.21% | 1.12x |
| 10 | VVV/USD | 61.909 | 24.23 | +1.50% | 23.70x |
| 11 | NIGHT/USD | 59.527 | 0.04638 | -0.11% | 1.67x |
| 12 | BNB/USD | 49.574 | 463.92 | +0.16% | 11.37x |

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

- Persisted scans: 3345; predictions: 31064; observations: 2028824.
- Matured sampled outcomes across 1/6/24/48h: 87798; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47754202546 · **Generation:** 3345 · **Legacy run:** 47754202546
**Main quote time:** 2026-12-07T05:12:49.747381+00:00 · **Legacy report time:** 2026-12-07T05:13:19.116768+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1488.86 | 96.88 | +0.51% | 2.24x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.23 | 84.40 | +1.50% | 23.70x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | LINK/USD ⭐ | 7.71561 | 84.29 | +0.45% | 8.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PEPE/USD ⭐ | 3.575e-06 | 81.35 | +0.20% | 3.52x | STRONG 96/100 | HIGH 55/100 | Watch |
| 5 | XRP/USD ⭐ | 0.78433 | 74.81 | +0.09% | 1.64x | STRONG 82/100 | HIGH 55/100 | Watch |
| 6 | XDG/USD ⭐ | 0.0498907 | 74.35 | +0.15% | 1.65x | STRONG 82/100 | HIGH 55/100 | Watch |
| 7 | XBT/USD ⭐ | 47592 | 72.04 | +0.11% | 1.09x | STRONG 71/100 | HIGH 62/100 | Watch |
| 8 | NIGHT/USD | 0.04638 | 65.71 | -0.11% | 1.67x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 9 | BNB/USD | 463.92 | 65.40 | +0.16% | 11.37x | STRONG 78/100 | HIGH 55/100 | Watch |
| 10 | SOL/USD | 61.93 | 65.39 | +0.21% | 1.12x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 11 | LTC/USD | 35.7 | 64.33 | +0.48% | 0.20x | MODERATE 57/100 | VERY_HIGH 76/100 | Watch |
| 12 | PONS/USD | 0.0995 | 63.56 | +0.82% | 0.47x | MODERATE 52/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1487.68 | 95.12 | +0.51% | 2.24x | 54799 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.178 | 79.96 | +1.50% | 23.70x | 7617 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | MORPHO/USD | 1.27393 | 79.89 | +3.39% | 3.46x | 3496 | STRONG 85/100 | EXTREME 89/100 | Do nothing |
| 4 | XBT/USD ⭐ | 47582.3 | 78.35 | +0.11% | 1.09x | 189865 | STRONG 74/100 | HIGH 62/100 | Watch |
| 5 | XDG/USD ⭐ | 0.0499064 | 75.58 | +0.15% | 1.65x | 15108 | STRONG 83/100 | HIGH 55/100 | Watch |
| 6 | XRP/USD ⭐ | 0.78417 | 74.62 | +0.09% | 1.64x | 44746 | STRONG 82/100 | HIGH 55/100 | Watch |
| 7 | LINK/USD ⭐ | 7.70641 | 72.01 | +0.45% | 8.31x | 13146 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | PEPE/USD ⭐ | 3.575e-06 | 71.96 | +0.20% | 3.52x | 10683 | STRONG 91/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD, VVV/USD, LINK/USD, PEPE/USD, XRP/USD, XDG/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
