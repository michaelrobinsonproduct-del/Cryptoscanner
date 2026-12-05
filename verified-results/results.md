# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T22:30:50.107431+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47576722679
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 99befe767212f67b3b384a45d8aeeb15448b9023 (atomic ledger/results publication)
**Ledger generation:** 3172 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.11322 | 121.341 | 97.880 | +9.14% | +1.69% | 2.89x | 4.2 | 2026-12-05T22:30:43.639581+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 3.001e-06 | 96.244 | 98.334 | +7.91% | +0.17% | 0.71x | 3.3 | 2026-12-05T22:30:43.639581+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | VVV/USD | 23.646 | 92.254 | 96.826 | +9.38% | +0.13% | 0.48x | 6.3 | 2026-12-05T22:30:43.639581+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.7538 | 85.692 | 80.387 | +9.37% | -0.12% | 1.59x | 1.3 | 2026-12-05T22:30:43.639581+00:00 | Not calibrated | MODERATE 63/100 | HIGH 66/100 | Watch | WATCH |
| 5 | CC/USD | 0.06869 | 82.791 | 90.624 | +6.41% | -0.23% | 0.33x | 8.7 | 2026-12-05T22:30:43.639581+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | BILL/USD | 0.003545 | 82.599 | 71.501 | +11.48% | +1.69% | 1.26x | 11.3 | 2026-12-05T22:30:43.639581+00:00 | Not calibrated | STRONG 71/100 | HIGH 66/100 | Watch | WATCH |
| 7 | ENA/USD | 0.089 | 80.969 | 82.317 | +4.71% | +0.11% | 0.81x | 11.2 | 2026-12-05T22:30:43.639581+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 8 | TAO/USD | 145.4941 | 80.029 | 62.885 | +1.54% | +0.43% | 2.53x | 5.8 | 2026-12-05T22:30:43.639581+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | UNI/USD | 3.7853 | 67.767 | 65.155 | +1.79% | -0.21% | 1.36x | 4.8 | 2026-12-05T22:30:43.639581+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 10 | SKY/USD | 0.0442 | 66.596 | 74.312 | +10.50% | -0.02% | 0.24x | 11.4 | 2026-12-05T22:30:43.639581+00:00 | Not calibrated | WEAK 33/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | DOT/USD | 0.5127 | 61.603 | 48.242 | +0.95% | +0.20% | 2.24x | 2.0 | 2026-12-05T22:30:43.639581+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 12 | PENGU/USD | 0.003441 | 59.570 | 58.312 | +1.50% | +0.15% | 1.05x | 5.8 | 2026-12-05T22:30:43.639581+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 98.334 | 3.001e-06 | +0.17% | 0.71x |
| 2 | XLM/USD | 97.880 | 0.11322 | +1.69% | 2.89x |
| 3 | VVV/USD | 96.826 | 23.646 | +0.13% | 0.48x |
| 4 | CC/USD | 90.624 | 0.06869 | -0.23% | 0.33x |
| 5 | ENA/USD | 82.317 | 0.089 | +0.11% | 0.81x |
| 6 | TRUMP/USD | 80.387 | 0.7538 | -0.12% | 1.59x |
| 7 | SKY/USD | 74.312 | 0.0442 | -0.02% | 0.24x |
| 8 | BILL/USD | 71.501 | 0.003545 | +1.69% | 1.26x |
| 9 | UNI/USD | 65.155 | 3.7853 | -0.21% | 1.36x |
| 10 | TAO/USD | 62.885 | 145.4941 | +0.43% | 2.53x |
| 11 | PENGU/USD | 58.312 | 0.003441 | +0.15% | 1.05x |
| 12 | DOT/USD | 48.242 | 0.5127 | +0.20% | 2.24x |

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

- Persisted scans: 3172; predictions: 29026; observations: 1923750.
- Matured sampled outcomes across 1/6/24/48h: 80821; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 435 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47576722679 · **Generation:** 3172 · **Legacy run:** 47576722679
**Main quote time:** 2026-12-05T22:30:50.107431+00:00 · **Legacy report time:** 2026-12-05T22:31:24.294031+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.11322 | 121.34 | +1.69% | 2.89x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD | 3.001e-06 | 96.24 | +0.17% | 0.71x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 3 | VVV/USD | 23.646 | 92.25 | +0.13% | 0.48x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 4 | TRUMP/USD | 0.7538 | 85.69 | -0.12% | 1.59x | MODERATE 63/100 | HIGH 66/100 | Watch |
| 5 | CC/USD | 0.06869 | 82.79 | -0.23% | 0.33x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 6 | BILL/USD ⭐ | 0.003545 | 82.60 | +1.69% | 1.26x | STRONG 81/100 | HIGH 66/100 | Watch |
| 7 | ENA/USD | 0.089 | 80.97 | +0.11% | 0.81x | MODERATE 55/100 | HIGH 68/100 | Watch |
| 8 | TAO/USD | 145.4941 | 80.03 | +0.43% | 2.53x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 9 | UNI/USD | 3.7853 | 67.77 | -0.21% | 1.36x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 10 | SKY/USD | 0.0442 | 66.60 | -0.02% | 0.24x | WEAK 33/100 | EXTREME 87/100 | Do nothing |
| 11 | DOT/USD | 0.5127 | 61.60 | +0.20% | 2.24x | STRONG 76/100 | HIGH 55/100 | Watch |
| 12 | PENGU/USD | 0.003441 | 59.57 | +0.15% | 1.05x | MODERATE 55/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.113394 | 97.98 | +1.69% | 2.89x | 31107 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | BILL/USD ⭐ | 0.003561 | 77.42 | +1.69% | 1.26x | 2963 | STRONG 79/100 | HIGH 66/100 | Watch |

**Same-run overlap:** XLM/USD, BILL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
