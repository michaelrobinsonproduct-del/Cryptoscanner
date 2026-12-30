# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T06:50:12.391872+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52697098737
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7973e917b8d31402ab514e13d1137ff66bc9ecb2 (atomic ledger/results publication)
**Ledger generation:** 5908 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09839 | 113.579 | 97.018 | +9.83% | +1.96% | 1.68x | 5.1 | 2026-12-30T06:50:04.024367+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.04369 | 112.534 | 89.271 | +7.06% | +1.65% | 5.20x | 9.2 | 2026-12-30T06:50:04.024367+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PENGU/USD | 0.003571 | 98.258 | 90.615 | +8.97% | -0.22% | 1.88x | 2.8 | 2026-12-30T06:50:04.024367+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 4 | DASH/USD | 30.938 | 91.957 | 76.115 | +5.94% | +0.17% | 4.25x | 4.2 | 2026-12-30T06:50:04.024367+00:00 | Not calibrated | STRONG 91/100 | HIGH 60/100 | Watch | WATCH |
| 5 | ZEC/USD | 935.46 | 90.448 | 98.824 | +8.17% | -0.09% | 0.21x | 2.4 | 2026-12-30T06:50:04.024367+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | STRK/USD | 0.06406 | 88.761 | 89.740 | +9.17% | +1.50% | 0.15x | 7.8 | 2026-12-30T06:50:04.024367+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 60 | 77.180 | 62.430 | +1.18% | -0.05% | 4.24x | 1.7 | 2026-12-30T06:50:04.024367+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 8 | HYPE/USD | 65.7 | 71.800 | 63.420 | +1.42% | -0.06% | 1.87x | 3.0 | 2026-12-30T06:50:04.024367+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ETH/USD | 1570.18 | 70.897 | 69.724 | +2.21% | -0.18% | 1.21x | 1.5 | 2026-12-30T06:50:04.024367+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 10 | AVNT/USD | 0.04859 | 70.324 | 65.587 | +7.95% | +0.39% | 1.28x | 20.6 | 2026-12-30T06:50:04.024367+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 11 | SAGA/USD | 0.01166 | 68.029 | 67.162 | +8.87% | -0.09% | 1.13x | 17.1 | 2026-12-30T06:50:04.024367+00:00 | Not calibrated | WEAK 39/100 | EXTREME 86/100 | Do nothing | WATCH |
| 12 | SUI/USD | 0.5547 | 66.151 | 55.030 | +1.15% | -0.14% | 2.18x | 1.8 | 2026-12-30T06:50:04.024367+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 98.824 | 935.46 | -0.09% | 0.21x |
| 2 | CC/USD | 97.018 | 0.09839 | +1.96% | 1.68x |
| 3 | PENGU/USD | 90.615 | 0.003571 | -0.22% | 1.88x |
| 4 | STRK/USD | 89.740 | 0.06406 | +1.50% | 0.15x |
| 5 | NIGHT/USD | 89.271 | 0.04369 | +1.65% | 5.20x |
| 6 | DASH/USD | 76.115 | 30.938 | +0.17% | 4.25x |
| 7 | ETH/USD | 69.724 | 1570.18 | -0.18% | 1.21x |
| 8 | SAGA/USD | 67.162 | 0.01166 | -0.09% | 1.13x |
| 9 | AVNT/USD | 65.587 | 0.04859 | +0.39% | 1.28x |
| 10 | HYPE/USD | 63.420 | 65.7 | -0.06% | 1.87x |
| 11 | SOL/USD | 62.430 | 60 | -0.05% | 4.24x |
| 12 | SUI/USD | 55.030 | 0.5547 | -0.14% | 2.18x |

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

- Persisted scans: 5908; predictions: 56926; observations: 3567909.
- Matured sampled outcomes across 1/6/24/48h: 173504; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1163 (sampled only; not a success-rate estimate).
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

**Writer:** 52697098737 · **Generation:** 5908 · **Legacy run:** 52697098737
**Main quote time:** 2026-12-30T06:50:12.391872+00:00 · **Legacy report time:** 2026-12-30T06:50:59.741023+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09839 | 113.58 | +1.96% | 1.68x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.04369 | 112.53 | +1.65% | 5.20x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PENGU/USD | 0.003571 | 98.26 | -0.22% | 1.88x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 4 | DASH/USD ⭐ | 30.938 | 91.96 | +0.17% | 4.25x | STRONG 100/100 | HIGH 60/100 | Watch |
| 5 | ZEC/USD | 935.46 | 90.45 | -0.09% | 0.21x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 6 | STRK/USD | 0.06406 | 88.76 | +1.50% | 0.15x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD | 60 | 77.18 | -0.05% | 4.24x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 8 | HYPE/USD | 65.7 | 71.80 | -0.06% | 1.87x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 9 | ETH/USD | 1570.18 | 70.90 | -0.18% | 1.21x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 10 | AVNT/USD ⭐ | 0.04859 | 70.32 | +0.39% | 1.28x | STRONG 70/100 | VERY_HIGH 79/100 | Watch |
| 11 | SAGA/USD | 0.01166 | 68.03 | -0.09% | 1.13x | WEAK 39/100 | EXTREME 86/100 | Do nothing |
| 12 | SUI/USD | 0.5547 | 66.15 | -0.14% | 2.18x | MODERATE 63/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04357 | 100.00 | +1.65% | 5.20x | 26889 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DASH/USD ⭐ | 31.1 | 93.67 | +0.17% | 4.25x | 2228 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | CC/USD ⭐ | 0.09863 | 93.46 | +1.96% | 1.68x | 18044 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | AVNT/USD ⭐ | 0.04859 | 66.31 | +0.39% | 1.28x | 1858 | MODERATE 68/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** CC/USD, NIGHT/USD, DASH/USD, AVNT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
