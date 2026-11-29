# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T18:29:33.650217+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46295056220
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** bb23ed536cbbe428c63ed7a63926f35c437ae451 (atomic ledger/results publication)
**Ledger generation:** 2337 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05514 | 99.626 | 83.431 | +4.71% | +1.29% | 1.97x | 9.1 | 2026-11-29T18:29:25.303647+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SOL/USD | 72.68 | 93.321 | 76.162 | +3.12% | +0.43% | 4.89x | 1.4 | 2026-11-29T18:29:25.303647+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 66.62 | 91.936 | 97.025 | +6.22% | +0.20% | 0.39x | 3.0 | 2026-11-29T18:29:25.303647+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | TAO/USD | 188.0792 | 90.702 | 73.222 | +3.45% | +0.50% | 6.34x | 9.9 | 2026-11-29T18:29:25.303647+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XBT/USD | 60829.4 | 90.562 | 72.765 | +2.54% | +0.56% | 3.70x | 0.0 | 2026-11-29T18:29:25.303647+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | PUMP/USD | 0.002718 | 88.430 | 72.310 | +7.05% | +0.22% | 4.78x | 14.7 | 2026-11-29T18:29:25.303647+00:00 | Not calibrated | STRONG 94/100 | HIGH 66/100 | Consider small entry | WATCH |
| 7 | ZEC/USD | 757.39 | 86.264 | 85.136 | +5.31% | +0.33% | 0.95x | 14.0 | 2026-11-29T18:29:25.303647+00:00 | Not calibrated | MODERATE 68/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ETH/USD | 1676.27 | 84.012 | 66.206 | +1.84% | +0.56% | 3.55x | 3.3 | 2026-11-29T18:29:25.303647+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | XRP/USD | 0.95388 | 81.657 | 64.854 | +1.56% | +0.36% | 5.95x | 2.1 | 2026-11-29T18:29:25.303647+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | PEPE/USD | 3.527e-06 | 79.054 | 73.207 | +4.47% | -0.11% | 1.64x | 5.7 | 2026-11-29T18:29:25.303647+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ZRO/USD | 1.135 | 78.253 | 67.330 | +7.08% | +0.89% | 1.65x | 26.5 | 2026-11-29T18:29:25.303647+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 12 | LINK/USD | 9.36354 | 71.822 | 67.363 | +3.58% | +0.27% | 1.31x | 7.0 | 2026-11-29T18:29:25.303647+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 97.025 | 66.62 | +0.20% | 0.39x |
| 2 | ZEC/USD | 85.136 | 757.39 | +0.33% | 0.95x |
| 3 | NIGHT/USD | 83.431 | 0.05514 | +1.29% | 1.97x |
| 4 | SOL/USD | 76.162 | 72.68 | +0.43% | 4.89x |
| 5 | TAO/USD | 73.222 | 188.0792 | +0.50% | 6.34x |
| 6 | PEPE/USD | 73.207 | 3.527e-06 | -0.11% | 1.64x |
| 7 | XBT/USD | 72.765 | 60829.4 | +0.56% | 3.70x |
| 8 | PUMP/USD | 72.310 | 0.002718 | +0.22% | 4.78x |
| 9 | LINK/USD | 67.363 | 9.36354 | +0.27% | 1.31x |
| 10 | ZRO/USD | 67.330 | 1.135 | +0.89% | 1.65x |
| 11 | ETH/USD | 66.206 | 1676.27 | +0.56% | 3.55x |
| 12 | XRP/USD | 64.854 | 0.95388 | +0.36% | 5.95x |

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

- Persisted scans: 2337; predictions: 20457; observations: 1415647.
- Matured sampled outcomes across 1/6/24/48h: 51879; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 167 (sampled only; not a success-rate estimate).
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

**Writer:** 46295056220 · **Generation:** 2337 · **Legacy run:** 46295056220
**Main quote time:** 2026-11-29T18:29:33.650217+00:00 · **Legacy report time:** 2026-11-29T18:30:28.369737+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05514 | 99.63 | +1.29% | 1.97x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 72.68 | 93.32 | +0.43% | 4.89x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD | 66.62 | 91.94 | +0.20% | 0.39x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 4 | TAO/USD ⭐ | 188.0792 | 90.70 | +0.50% | 6.34x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 60829.4 | 90.56 | +0.56% | 3.70x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | PUMP/USD ⭐ | 0.002718 | 88.43 | +0.22% | 4.78x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 7 | ZEC/USD ⭐ | 757.39 | 86.26 | +0.33% | 0.95x | STRONG 78/100 | HIGH 68/100 | Watch |
| 8 | ETH/USD ⭐ | 1676.27 | 84.01 | +0.56% | 3.55x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | XRP/USD | 0.95388 | 81.66 | +0.36% | 5.95x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 10 | PEPE/USD | 3.527e-06 | 79.05 | -0.11% | 1.64x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 11 | ZRO/USD | 1.135 | 78.25 | +0.89% | 1.65x | STRONG 74/100 | VERY_HIGH 72/100 | Watch |
| 12 | LINK/USD ⭐ | 9.36354 | 71.82 | +0.27% | 1.31x | STRONG 91/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05508 | 100.00 | +1.16% | 1.96x | 21307 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 72.57 | 94.95 | +0.71% | 6.38x | 35990 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD | 0.0584159 | 88.35 | +0.84% | 7.09x | 6810 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 4 | ZEC/USD ⭐ | 755.72 | 88.06 | +0.47% | 1.41x | 18878 | STRONG 99/100 | HIGH 55/100 | Watch |
| 5 | XBT/USD ⭐ | 60723.2 | 84.69 | +0.90% | 8.62x | 121949 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | TAO/USD ⭐ | 187.5267 | 83.60 | +0.45% | 6.13x | 7016 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 7 | PUMP/USD ⭐ | 0.002714 | 82.81 | +0.67% | 5.43x | 3034 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 8 | LINK/USD ⭐ | 9.32802 | 80.22 | +0.55% | 4.37x | 6216 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | JUP/USD | 0.24872 | 79.85 | +0.40% | 4.68x | 2534 | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 10 | ETH/USD ⭐ | 1673.23 | 79.20 | +0.75% | 4.81x | 35197 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD, SOL/USD, TAO/USD, XBT/USD, PUMP/USD, ZEC/USD, ETH/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
