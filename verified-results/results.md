# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T11:04:45.607260+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51570729822
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f72384a911dac8e889a53d824632f819ca1d7ecb (atomic ledger/results publication)
**Ledger generation:** 5265 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 34.066 | 86.647 | 86.440 | +5.14% | +0.04% | 1.00x | 9.1 | 2026-12-24T11:04:38.335773+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03756 | 80.353 | 66.191 | +3.07% | +0.70% | 2.07x | 2.7 | 2026-12-24T11:04:38.335773+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 748.05 | 78.288 | 88.043 | +5.10% | -0.68% | 0.36x | 5.4 | 2026-12-24T11:04:38.335773+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | XRP/USD | 0.78431 | 76.789 | 64.013 | +1.30% | -0.44% | 2.87x | 0.1 | 2026-12-24T11:04:38.335773+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.002991 | 70.032 | 83.788 | +7.13% | -1.94% | 0.60x | 10.0 | 2026-12-24T11:04:38.335773+00:00 | Not calibrated | WEAK 35/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | WLD/USD | 0.2699 | 68.074 | 64.767 | +4.57% | +1.59% | 0.54x | 7.4 | 2026-12-24T11:04:38.335773+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | SOL/USD | 60.23 | 67.542 | 66.830 | +1.81% | -0.07% | 1.10x | 1.7 | 2026-12-24T11:04:38.335773+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ENA/USD | 0.1319 | 67.459 | 77.037 | +4.68% | -0.08% | 0.08x | 7.6 | 2026-12-24T11:04:38.335773+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.2623 | 67.364 | 68.540 | +2.22% | -0.02% | 0.89x | 4.0 | 2026-12-24T11:04:38.335773+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ETH/USD | 1561.28 | 65.067 | 71.833 | +2.41% | -0.18% | 0.41x | 0.1 | 2026-12-24T11:04:38.335773+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | HYPE/USD | 69.56 | 64.760 | 68.973 | +2.10% | -0.06% | 0.61x | 1.4 | 2026-12-24T11:04:38.335773+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XBT/USD | 48089.5 | 64.462 | 71.146 | +2.31% | -0.22% | 0.44x | 0.0 | 2026-12-24T11:04:38.335773+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 88.043 | 748.05 | -0.68% | 0.36x |
| 2 | VVV/USD | 86.440 | 34.066 | +0.04% | 1.00x |
| 3 | PUMP/USD | 83.788 | 0.002991 | -1.94% | 0.60x |
| 4 | ENA/USD | 77.037 | 0.1319 | -0.08% | 0.08x |
| 5 | ETH/USD | 71.833 | 1561.28 | -0.18% | 0.41x |
| 6 | XBT/USD | 71.146 | 48089.5 | -0.22% | 0.44x |
| 7 | HYPE/USD | 68.973 | 69.56 | -0.06% | 0.61x |
| 8 | NEAR/USD | 68.540 | 2.2623 | -0.02% | 0.89x |
| 9 | SOL/USD | 66.830 | 60.23 | -0.07% | 1.10x |
| 10 | NIGHT/USD | 66.191 | 0.03756 | +0.70% | 2.07x |
| 11 | WLD/USD | 64.767 | 0.2699 | +1.59% | 0.54x |
| 12 | XRP/USD | 64.013 | 0.78431 | -0.44% | 2.87x |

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

- Persisted scans: 5265; predictions: 50922; observations: 3179608.
- Matured sampled outcomes across 1/6/24/48h: 150498; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1099 (sampled only; not a success-rate estimate).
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

**Writer:** 51570729822 · **Generation:** 5265 · **Legacy run:** 51570729822
**Main quote time:** 2026-12-24T11:04:45.607260+00:00 · **Legacy report time:** 2026-12-24T11:05:26.151017+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 34.066 | 86.65 | +0.04% | 1.00x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 2 | NIGHT/USD | 0.03756 | 80.35 | +0.70% | 2.07x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD | 748.05 | 78.29 | -0.68% | 0.36x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 4 | XRP/USD | 0.78431 | 76.79 | -0.44% | 2.87x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 5 | PUMP/USD | 0.002991 | 70.03 | -1.94% | 0.60x | WEAK 35/100 | EXTREME 86/100 | Do nothing |
| 6 | WLD/USD | 0.2699 | 68.07 | +1.59% | 0.54x | MODERATE 64/100 | VERY_HIGH 75/100 | Watch |
| 7 | SOL/USD | 60.23 | 67.54 | -0.07% | 1.10x | WEAK 44/100 | HIGH 68/100 | Watch |
| 8 | ENA/USD | 0.1319 | 67.46 | -0.08% | 0.08x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 9 | NEAR/USD | 2.2623 | 67.36 | -0.02% | 0.89x | WEAK 39/100 | HIGH 68/100 | Watch |
| 10 | ETH/USD | 1561.28 | 65.07 | -0.18% | 0.41x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 11 | HYPE/USD | 69.56 | 64.76 | -0.06% | 0.61x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 12 | XBT/USD | 48089.5 | 64.46 | -0.22% | 0.44x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
