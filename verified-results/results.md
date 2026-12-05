# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T07:40:24.684839+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47494737994
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 55a70ec5f52393e4be9c33602858fdea3c436424 (atomic ledger/results publication)
**Ledger generation:** 3099 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 22.675 | 101.210 | 85.658 | +4.88% | +0.11% | 3.97x | 7.1 | 2026-12-05T07:40:18.072449+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.0023 | 96.449 | 79.923 | +4.45% | +0.31% | 12.31x | 8.7 | 2026-12-05T07:40:18.072449+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ALGO/USD | 0.10825 | 88.667 | 66.952 | +2.83% | +1.34% | 6.10x | 15.7 | 2026-12-05T07:40:18.072449+00:00 | Not calibrated | STRONG 94/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | TRUMP/USD | 0.739 | 83.172 | 75.811 | +7.23% | -0.79% | 2.13x | 16.2 | 2026-12-05T07:40:18.072449+00:00 | Not calibrated | MODERATE 67/100 | HIGH 67/100 | Watch | WATCH |
| 5 | ENA/USD | 0.0881 | 79.104 | 69.166 | +3.65% | -0.67% | 2.33x | 22.7 | 2026-12-05T07:40:18.072449+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | CC/USD | 0.06926 | 78.590 | 82.451 | +7.30% | +0.12% | 0.56x | 10.1 | 2026-12-05T07:40:18.072449+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | BILL/USD | 0.003456 | 77.909 | 68.983 | +8.68% | +1.11% | 1.34x | 17.4 | 2026-12-05T07:40:18.072449+00:00 | Not calibrated | STRONG 79/100 | HIGH 66/100 | Watch | WATCH |
| 8 | W/USD | 0.007178 | 74.040 | 64.298 | +4.76% | +0.41% | 1.77x | 5.6 | 2026-12-05T07:40:18.072449+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Consider small entry | WATCH |
| 9 | BNB/USD | 440.57 | 71.646 | 71.443 | +2.53% | -0.02% | 1.03x | 2.5 | 2026-12-05T07:40:18.072449+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 10 | TAO/USD | 146.4098 | 68.095 | 68.180 | +2.18% | -0.41% | 1.19x | 4.2 | 2026-12-05T07:40:18.072449+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 11 | HBAR/USD | 0.04484 | 65.334 | 66.924 | +1.86% | -0.66% | 1.17x | 2.2 | 2026-12-05T07:40:18.072449+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 12 | UNI/USD | 3.8265 | 65.292 | 72.285 | +2.90% | -0.09% | 0.34x | 6.0 | 2026-12-05T07:40:18.072449+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 85.658 | 22.675 | +0.11% | 3.97x |
| 2 | CC/USD | 82.451 | 0.06926 | +0.12% | 0.56x |
| 3 | PUMP/USD | 79.923 | 0.0023 | +0.31% | 12.31x |
| 4 | TRUMP/USD | 75.811 | 0.739 | -0.79% | 2.13x |
| 5 | UNI/USD | 72.285 | 3.8265 | -0.09% | 0.34x |
| 6 | BNB/USD | 71.443 | 440.57 | -0.02% | 1.03x |
| 7 | ENA/USD | 69.166 | 0.0881 | -0.67% | 2.33x |
| 8 | BILL/USD | 68.983 | 0.003456 | +1.11% | 1.34x |
| 9 | TAO/USD | 68.180 | 146.4098 | -0.41% | 1.19x |
| 10 | ALGO/USD | 66.952 | 0.10825 | +1.34% | 6.10x |
| 11 | HBAR/USD | 66.924 | 0.04484 | -0.66% | 1.17x |
| 12 | W/USD | 64.298 | 0.007178 | +0.41% | 1.77x |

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

- Persisted scans: 3099; predictions: 28187; observations: 1879439.
- Matured sampled outcomes across 1/6/24/48h: 77802; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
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

**Writer:** 47494737994 · **Generation:** 3099 · **Legacy run:** 47494737994
**Main quote time:** 2026-12-05T07:40:24.684839+00:00 · **Legacy report time:** 2026-12-05T07:40:53.875718+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 22.675 | 101.21 | +0.11% | 3.97x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.0023 | 96.45 | +0.31% | 12.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ALGO/USD | 0.10825 | 88.67 | +1.34% | 6.10x | STRONG 94/100 | HIGH 61/100 | Consider small entry |
| 4 | TRUMP/USD | 0.739 | 83.17 | -0.79% | 2.13x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 5 | ENA/USD | 0.0881 | 79.10 | -0.67% | 2.33x | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |
| 6 | CC/USD | 0.06926 | 78.59 | +0.12% | 0.56x | MODERATE 54/100 | VERY_HIGH 76/100 | Watch |
| 7 | BILL/USD | 0.003456 | 77.91 | +1.11% | 1.34x | STRONG 79/100 | HIGH 66/100 | Watch |
| 8 | W/USD ⭐ | 0.007178 | 74.04 | +0.41% | 1.77x | STRONG 92/100 | HIGH 60/100 | Consider small entry |
| 9 | BNB/USD | 440.57 | 71.65 | -0.02% | 1.03x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 10 | TAO/USD | 146.4098 | 68.09 | -0.41% | 1.19x | WEAK 44/100 | HIGH 68/100 | Watch |
| 11 | HBAR/USD | 0.04484 | 65.33 | -0.66% | 1.17x | WEAK 43/100 | HIGH 68/100 | Watch |
| 12 | UNI/USD | 3.8265 | 65.29 | -0.09% | 0.34x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 22.675 | 98.61 | +0.11% | 3.97x | 13903 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.002296 | 92.77 | +0.31% | 12.31x | 10118 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | W/USD ⭐ | 0.007178 | 77.64 | +0.41% | 1.77x | 3730 | STRONG 94/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** VVV/USD, PUMP/USD, W/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
