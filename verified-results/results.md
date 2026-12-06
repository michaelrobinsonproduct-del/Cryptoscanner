# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T18:57:21.975417+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47688118162
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 4dd446cec60820331d10506b20b96d957671145e (atomic ledger/results publication)
**Ledger generation:** 3283 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 155.2703 | 108.857 | 97.376 | +7.73% | -0.29% | 2.29x | 5.2 | 2026-12-06T18:57:14.861415+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XDG/USD | 0.0491397 | 100.804 | 97.812 | +10.45% | -0.04% | 1.32x | 4.4 | 2026-12-06T18:57:14.861415+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1440.37 | 100.619 | 99.965 | +8.47% | -0.19% | 1.16x | 0.1 | 2026-12-06T18:57:14.861415+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 4 | AVAX/USD | 5.671 | 100.351 | 86.232 | +6.06% | -0.18% | 2.89x | 3.5 | 2026-12-06T18:57:14.861415+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5889 | 97.252 | 88.114 | +4.97% | -0.46% | 2.14x | 3.4 | 2026-12-06T18:57:14.861415+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 6 | BNB/USD | 457.41 | 97.005 | 85.945 | +7.69% | -0.21% | 2.21x | 3.9 | 2026-12-06T18:57:14.861415+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 61.56 | 96.932 | 99.188 | +8.86% | -0.08% | 0.81x | 1.6 | 2026-12-06T18:57:14.861415+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XBT/USD | 46018.4 | 95.441 | 99.989 | +6.95% | -0.24% | 0.67x | 0.0 | 2026-12-06T18:57:14.861415+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | HYPE/USD | 62.26 | 95.188 | 96.271 | +6.01% | +0.11% | 0.84x | 1.6 | 2026-12-06T18:57:14.861415+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 10 | DRV/USD | 0.36005 | 94.301 | 79.925 | +9.25% | -0.12% | 3.95x | 1.4 | 2026-12-06T18:57:14.861415+00:00 | Not calibrated | STRONG 77/100 | HIGH 66/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.9726 | 90.574 | 90.660 | +5.53% | -0.09% | 1.04x | 6.1 | 2026-12-06T18:57:14.861415+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 12 | UNI/USD | 4.0223 | 86.833 | 93.200 | +7.41% | +0.03% | 0.35x | 5.5 | 2026-12-06T18:57:14.861415+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.989 | 46018.4 | -0.24% | 0.67x |
| 2 | ETH/USD | 99.965 | 1440.37 | -0.19% | 1.16x |
| 3 | SOL/USD | 99.188 | 61.56 | -0.08% | 0.81x |
| 4 | XDG/USD | 97.812 | 0.0491397 | -0.04% | 1.32x |
| 5 | TAO/USD | 97.376 | 155.2703 | -0.29% | 2.29x |
| 6 | HYPE/USD | 96.271 | 62.26 | +0.11% | 0.84x |
| 7 | UNI/USD | 93.200 | 4.0223 | +0.03% | 0.35x |
| 8 | NEAR/USD | 90.660 | 2.9726 | -0.09% | 1.04x |
| 9 | SUI/USD | 88.114 | 0.5889 | -0.46% | 2.14x |
| 10 | AVAX/USD | 86.232 | 5.671 | -0.18% | 2.89x |
| 11 | BNB/USD | 85.945 | 457.41 | -0.21% | 2.21x |
| 12 | DRV/USD | 79.925 | 0.36005 | -0.12% | 3.95x |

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

- Persisted scans: 3283; predictions: 30357; observations: 1991131.
- Matured sampled outcomes across 1/6/24/48h: 85370; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 576 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47688118162 · **Generation:** 3283 · **Legacy run:** 47688118162
**Main quote time:** 2026-12-06T18:57:21.975417+00:00 · **Legacy report time:** 2026-12-06T18:57:57.908998+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 155.2703 | 108.86 | -0.29% | 2.29x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | XDG/USD | 0.0491397 | 100.80 | -0.04% | 1.32x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1440.37 | 100.62 | -0.19% | 1.16x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 4 | AVAX/USD | 5.671 | 100.35 | -0.18% | 2.89x | STRONG 80/100 | HIGH 61/100 | Watch |
| 5 | SUI/USD | 0.5889 | 97.25 | -0.46% | 2.14x | STRONG 79/100 | HIGH 61/100 | Watch |
| 6 | BNB/USD | 457.41 | 97.00 | -0.21% | 2.21x | STRONG 79/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 61.56 | 96.93 | -0.08% | 0.81x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 8 | XBT/USD | 46018.4 | 95.44 | -0.24% | 0.67x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 9 | HYPE/USD | 62.26 | 95.19 | +0.11% | 0.84x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 10 | DRV/USD | 0.36005 | 94.30 | -0.12% | 3.95x | STRONG 77/100 | HIGH 66/100 | Watch |
| 11 | NEAR/USD | 2.9726 | 90.57 | -0.09% | 1.04x | MODERATE 55/100 | HIGH 68/100 | Watch |
| 12 | UNI/USD | 4.0223 | 86.83 | +0.03% | 0.35x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |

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
