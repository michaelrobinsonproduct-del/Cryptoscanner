# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T06:07:18.435639+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48939128728
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9ded7c6e073ba72824ef93d4a8c9731e848613c0 (atomic ledger/results publication)
**Ledger generation:** 3872 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ARB/USD | 0.101 | 75.016 | 60.511 | +3.70% | -0.10% | 2.81x | 9.9 | 2026-12-12T06:07:10.030721+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XRP/USD | 0.77975 | 74.855 | 59.862 | +0.73% | -0.00% | 5.71x | 0.5 | 2026-12-12T06:07:10.030721+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 740.07 | 72.993 | 76.434 | +3.23% | +0.47% | 0.42x | 2.3 | 2026-12-12T06:07:10.030721+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ETH/USD | 1458.13 | 67.267 | 59.474 | +0.64% | +0.04% | 1.76x | 0.1 | 2026-12-12T06:07:10.030721+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SOL/USD | 57.87 | 64.652 | 61.222 | +1.01% | +0.19% | 1.25x | 1.7 | 2026-12-12T06:07:10.030721+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XLM/USD | 0.124402 | 64.366 | 56.909 | +0.83% | +0.45% | 1.52x | 1.7 | 2026-12-12T06:07:10.030721+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 7 | PONS/USD | 0.1305 | 63.497 | 68.744 | +9.21% | +0.23% | 0.36x | 15.3 | 2026-12-12T06:07:10.030721+00:00 | Not calibrated | MODERATE 57/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | XBT/USD | 47467.8 | 62.575 | 62.971 | +1.14% | -0.02% | 0.97x | 0.0 | 2026-12-12T06:07:10.030721+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 9 | AVAX/USD | 5.894 | 59.158 | 64.130 | +3.77% | -0.17% | 0.59x | 3.4 | 2026-12-12T06:07:10.030721+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | SYRUP/USD | 0.07161 | 58.786 | 63.105 | +6.69% | +0.56% | 0.29x | 26.6 | 2026-12-12T06:07:10.030721+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 94/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.269071 | 58.136 | 45.419 | +0.53% | +0.05% | 2.25x | 1.4 | 2026-12-12T06:07:10.030721+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 12 | HYPE/USD | 60 | 54.063 | 56.390 | +0.32% | +0.33% | 0.60x | 1.7 | 2026-12-12T06:07:10.030721+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 76.434 | 740.07 | +0.47% | 0.42x |
| 2 | PONS/USD | 68.744 | 0.1305 | +0.23% | 0.36x |
| 3 | AVAX/USD | 64.130 | 5.894 | -0.17% | 0.59x |
| 4 | SYRUP/USD | 63.105 | 0.07161 | +0.56% | 0.29x |
| 5 | XBT/USD | 62.971 | 47467.8 | -0.02% | 0.97x |
| 6 | SOL/USD | 61.222 | 57.87 | +0.19% | 1.25x |
| 7 | ARB/USD | 60.511 | 0.101 | -0.10% | 2.81x |
| 8 | XRP/USD | 59.862 | 0.77975 | -0.00% | 5.71x |
| 9 | ETH/USD | 59.474 | 1458.13 | +0.04% | 1.76x |
| 10 | XLM/USD | 56.909 | 0.124402 | +0.45% | 1.52x |
| 11 | HYPE/USD | 56.390 | 60 | +0.33% | 0.60x |
| 12 | TRX/USD | 45.419 | 0.269071 | +0.05% | 2.25x |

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

- Persisted scans: 3872; predictions: 36701; observations: 2343357.
- Matured sampled outcomes across 1/6/24/48h: 105981; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 778 (sampled only; not a success-rate estimate).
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

**Writer:** 48939128728 · **Generation:** 3872 · **Legacy run:** 48939128728
**Main quote time:** 2026-12-12T06:07:18.435639+00:00 · **Legacy report time:** 2026-12-12T06:07:50.715229+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ARB/USD | 0.101 | 75.02 | -0.10% | 2.81x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | XRP/USD | 0.77975 | 74.86 | -0.00% | 5.71x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 740.07 | 72.99 | +0.47% | 0.42x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 4 | ETH/USD | 1458.13 | 67.27 | +0.04% | 1.76x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD ⭐ | 57.87 | 64.65 | +0.19% | 1.25x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 6 | XLM/USD | 0.124402 | 64.37 | +0.45% | 1.52x | STRONG 77/100 | HIGH 55/100 | Watch |
| 7 | PONS/USD | 0.1305 | 63.50 | +0.23% | 0.36x | MODERATE 57/100 | EXTREME 88/100 | Do nothing |
| 8 | XBT/USD | 47467.8 | 62.58 | -0.02% | 0.97x | WEAK 36/100 | HIGH 68/100 | Watch |
| 9 | AVAX/USD | 5.894 | 59.16 | -0.17% | 0.59x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 10 | SYRUP/USD | 0.07161 | 58.79 | +0.56% | 0.29x | MODERATE 49/100 | EXTREME 94/100 | Do nothing |
| 11 | TRX/USD | 0.269071 | 58.14 | +0.05% | 2.25x | STRONG 74/100 | HIGH 55/100 | Watch |
| 12 | HYPE/USD | 60 | 54.06 | +0.33% | 0.60x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 57.85 | 61.83 | +0.19% | 1.25x | 36488 | MODERATE 66/100 | HIGH 62/100 | Watch |

**Same-run overlap:** SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
