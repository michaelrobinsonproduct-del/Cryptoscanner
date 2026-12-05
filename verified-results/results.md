# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T10:09:51.496665+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47507482634
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** abf7c4d82a8931886875791a823287e85d2b2eef (atomic ledger/results publication)
**Ledger generation:** 3113 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BNB/USD | 443.87 | 93.379 | 75.699 | +3.30% | +0.54% | 2.92x | 4.7 | 2026-12-05T10:09:43.524578+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XLM/USD | 0.107609 | 85.770 | 79.280 | +3.73% | +0.94% | 1.18x | 3.6 | 2026-12-05T10:09:43.524578+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 3 | VVV/USD | 22.605 | 78.257 | 83.385 | +4.56% | +0.49% | 0.24x | 7.1 | 2026-12-05T10:09:43.524578+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.741 | 78.007 | 78.758 | +7.52% | +0.38% | 0.73x | 8.1 | 2026-12-05T10:09:43.524578+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003453 | 77.335 | 60.732 | +1.86% | +0.32% | 14.98x | 2.9 | 2026-12-05T10:09:43.524578+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XRP/USD | 0.76059 | 75.569 | 78.323 | +3.44% | +1.16% | 0.15x | 1.4 | 2026-12-05T10:09:43.524578+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | UNI/USD | 3.8338 | 72.306 | 74.186 | +3.10% | +0.96% | 0.33x | 5.0 | 2026-12-05T10:09:43.524578+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5666 | 68.014 | 68.122 | +2.13% | +0.48% | 0.75x | 3.5 | 2026-12-05T10:09:43.524578+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | HBAR/USD | 0.04493 | 67.526 | 67.243 | +2.07% | +0.63% | 0.71x | 4.5 | 2026-12-05T10:09:43.524578+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TAO/USD | 146.823 | 66.730 | 69.853 | +2.47% | +0.66% | 0.36x | 4.9 | 2026-12-05T10:09:43.524578+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SKY/USD | 0.04272 | 65.461 | 72.951 | +6.80% | +0.16% | 0.17x | 14.1 | 2026-12-05T10:09:43.524578+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | BILL/USD | 0.003537 | 65.385 | 72.064 | +11.23% | -0.28% | 0.47x | 11.3 | 2026-12-05T10:09:43.524578+00:00 | Not calibrated | WEAK 33/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 83.385 | 22.605 | +0.49% | 0.24x |
| 2 | XLM/USD | 79.280 | 0.107609 | +0.94% | 1.18x |
| 3 | TRUMP/USD | 78.758 | 0.741 | +0.38% | 0.73x |
| 4 | XRP/USD | 78.323 | 0.76059 | +1.16% | 0.15x |
| 5 | BNB/USD | 75.699 | 443.87 | +0.54% | 2.92x |
| 6 | UNI/USD | 74.186 | 3.8338 | +0.96% | 0.33x |
| 7 | SKY/USD | 72.951 | 0.04272 | +0.16% | 0.17x |
| 8 | BILL/USD | 72.064 | 0.003537 | -0.28% | 0.47x |
| 9 | TAO/USD | 69.853 | 146.823 | +0.66% | 0.36x |
| 10 | SUI/USD | 68.122 | 0.5666 | +0.48% | 0.75x |
| 11 | HBAR/USD | 67.243 | 0.04493 | +0.63% | 0.71x |
| 12 | PENGU/USD | 60.732 | 0.003453 | +0.32% | 14.98x |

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

- Persisted scans: 3113; predictions: 28355; observations: 1887937.
- Matured sampled outcomes across 1/6/24/48h: 78241; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 418 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47507482634 · **Generation:** 3113 · **Legacy run:** 47507482634
**Main quote time:** 2026-12-05T10:09:51.496665+00:00 · **Legacy report time:** 2026-12-05T10:10:15.138851+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BNB/USD ⭐ | 443.87 | 93.38 | +0.54% | 2.92x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XLM/USD ⭐ | 0.107609 | 85.77 | +0.94% | 1.18x | STRONG 88/100 | HIGH 62/100 | Watch |
| 3 | VVV/USD | 22.605 | 78.26 | +0.49% | 0.24x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 4 | TRUMP/USD | 0.741 | 78.01 | +0.38% | 0.73x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 5 | PENGU/USD | 0.003453 | 77.34 | +0.32% | 14.98x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 6 | XRP/USD | 0.76059 | 75.57 | +1.16% | 0.15x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 7 | UNI/USD | 3.8338 | 72.31 | +0.96% | 0.33x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 8 | SUI/USD | 0.5666 | 68.01 | +0.48% | 0.75x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 9 | HBAR/USD | 0.04493 | 67.53 | +0.63% | 0.71x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 10 | TAO/USD | 146.823 | 66.73 | +0.66% | 0.36x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 11 | SKY/USD | 0.04272 | 65.46 | +0.16% | 0.17x | MODERATE 48/100 | VERY_HIGH 81/100 | Watch |
| 12 | BILL/USD | 0.003537 | 65.39 | -0.28% | 0.47x | WEAK 33/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BNB/USD ⭐ | 443.69 | 94.22 | +0.76% | 2.35x | 20059 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XLM/USD ⭐ | 0.107521 | 91.46 | +0.90% | 1.22x | 32024 | STRONG 91/100 | HIGH 62/100 | Watch |

**Same-run overlap:** BNB/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
