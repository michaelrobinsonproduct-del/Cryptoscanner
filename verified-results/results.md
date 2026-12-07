# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T07:43:27.656689+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47773605308
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 8954e4769035696baa10179eacec1a74bdab8fd4 (atomic ledger/results publication)
**Ledger generation:** 3360 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06464 | 105.578 | 83.791 | +10.61% | +1.36% | 3.33x | 32.4 | 2026-12-07T07:43:21.125014+00:00 | Not calibrated | STRONG 95/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 3.686e-06 | 96.767 | 87.598 | +5.04% | +1.51% | 1.16x | 5.4 | 2026-12-07T07:43:21.125014+00:00 | Not calibrated | STRONG 83/100 | HIGH 62/100 | Watch | WATCH |
| 3 | XMR/USD | 309.29 | 83.564 | 74.155 | +3.71% | +0.46% | 1.71x | 13.6 | 2026-12-07T07:43:21.125014+00:00 | Not calibrated | STRONG 82/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | VVV/USD | 24.801 | 82.351 | 84.185 | +5.69% | -0.48% | 1.06x | 7.3 | 2026-12-07T07:43:21.125014+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ETH/USD | 1483.41 | 78.542 | 78.868 | +3.68% | +0.17% | 0.88x | 3.8 | 2026-12-07T07:43:21.125014+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 6 | SUI/USD | 0.5946 | 69.724 | 63.705 | +1.36% | -0.20% | 1.70x | 1.7 | 2026-12-07T07:43:21.125014+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XBT/USD | 47765.4 | 68.118 | 74.008 | +2.97% | +0.26% | 0.28x | 3.6 | 2026-12-07T07:43:21.125014+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XRP/USD | 0.7895 | 67.492 | 73.410 | +2.64% | -0.33% | 0.57x | 0.1 | 2026-12-07T07:43:21.125014+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XDG/USD | 0.049816 | 65.999 | 63.147 | +1.67% | +0.08% | 1.25x | 7.1 | 2026-12-07T07:43:21.125014+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SHIB/USD | 3.294e-06 | 60.447 | 42.864 | +1.82% | +0.52% | 3.97x | 6.1 | 2026-12-07T07:43:21.125014+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Watch | WATCH |
| 11 | LTC/USD | 34.99 | 59.735 | 59.829 | +0.89% | +0.14% | 0.92x | 2.9 | 2026-12-07T07:43:21.125014+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 12 | TAO/USD | 157.2877 | 58.814 | 60.222 | +1.37% | -0.11% | 0.92x | 8.7 | 2026-12-07T07:43:21.125014+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 87.598 | 3.686e-06 | +1.51% | 1.16x |
| 2 | VVV/USD | 84.185 | 24.801 | -0.48% | 1.06x |
| 3 | STRK/USD | 83.791 | 0.06464 | +1.36% | 3.33x |
| 4 | ETH/USD | 78.868 | 1483.41 | +0.17% | 0.88x |
| 5 | XMR/USD | 74.155 | 309.29 | +0.46% | 1.71x |
| 6 | XBT/USD | 74.008 | 47765.4 | +0.26% | 0.28x |
| 7 | XRP/USD | 73.410 | 0.7895 | -0.33% | 0.57x |
| 8 | SUI/USD | 63.705 | 0.5946 | -0.20% | 1.70x |
| 9 | XDG/USD | 63.147 | 0.049816 | +0.08% | 1.25x |
| 10 | TAO/USD | 60.222 | 157.2877 | -0.11% | 0.92x |
| 11 | LTC/USD | 59.829 | 34.99 | +0.14% | 0.92x |
| 12 | SHIB/USD | 42.864 | 3.294e-06 | +0.52% | 3.97x |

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

- Persisted scans: 3360; predictions: 31244; observations: 2037944.
- Matured sampled outcomes across 1/6/24/48h: 88453; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47773605308 · **Generation:** 3360 · **Legacy run:** 47773605308
**Main quote time:** 2026-12-07T07:43:27.656689+00:00 · **Legacy report time:** 2026-12-07T07:44:04.038474+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06464 | 105.58 | +1.36% | 3.33x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.686e-06 | 96.77 | +1.51% | 1.16x | STRONG 93/100 | HIGH 62/100 | Watch |
| 3 | XMR/USD ⭐ | 309.29 | 83.56 | +0.46% | 1.71x | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 4 | VVV/USD | 24.801 | 82.35 | -0.48% | 1.06x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 5 | ETH/USD | 1483.41 | 78.54 | +0.17% | 0.88x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 6 | SUI/USD | 0.5946 | 69.72 | -0.20% | 1.70x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 7 | XBT/USD | 47765.4 | 68.12 | +0.26% | 0.28x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 8 | XRP/USD | 0.7895 | 67.49 | -0.33% | 0.57x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 9 | XDG/USD ⭐ | 0.049816 | 66.00 | +0.08% | 1.25x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 10 | SHIB/USD | 3.294e-06 | 60.45 | +0.52% | 3.97x | STRONG 85/100 | HIGH 60/100 | Watch |
| 11 | LTC/USD | 34.99 | 59.73 | +0.14% | 0.92x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 12 | TAO/USD | 157.2877 | 58.81 | -0.11% | 0.92x | WEAK 34/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.0652 | 97.07 | +1.36% | 3.33x | 25869 | STRONG 99/100 | VERY_HIGH 77/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.698e-06 | 90.17 | +1.51% | 1.16x | 11113 | STRONG 90/100 | HIGH 62/100 | Watch |
| 3 | USELESS/USD | 0.08345 | 87.15 | +1.61% | 32.83x | 5247 | STRONG 89/100 | HIGH 67/100 | Consider small entry |
| 4 | XMR/USD ⭐ | 308.77 | 83.63 | +0.46% | 1.71x | 13777 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 5 | XDG/USD ⭐ | 0.0498622 | 64.92 | +0.08% | 1.25x | 15581 | MODERATE 67/100 | HIGH 62/100 | Watch |

**Same-run overlap:** STRK/USD, PEPE/USD, XMR/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
