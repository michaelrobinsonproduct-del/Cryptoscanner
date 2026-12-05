# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T17:25:03.624357+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47547166255
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** f19b06df7b37e5d201aa4e20ceb0a8b17f65c7c6 (atomic ledger/results publication)
**Ledger generation:** 3148 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HBAR/USD | 0.04658 | 106.501 | 92.489 | +5.82% | -0.20% | 2.94x | 6.4 | 2026-12-05T17:24:55.591669+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XLM/USD | 0.109928 | 103.959 | 92.007 | +5.96% | -0.61% | 4.27x | 9.5 | 2026-12-05T17:24:55.591669+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ENA/USD | 0.0899 | 94.778 | 89.791 | +5.76% | +0.12% | 1.44x | 11.1 | 2026-12-05T17:24:55.591669+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PEPE/USD | 2.974e-06 | 93.279 | 93.284 | +6.94% | -0.07% | 1.03x | 13.4 | 2026-12-05T17:24:55.591669+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | WLD/USD | 0.1957 | 92.677 | 60.078 | +2.68% | +4.27% | 2.13x | 5.1 | 2026-12-05T17:24:55.591669+00:00 | Not calibrated | STRONG 100/100 | HIGH 65/100 | Consider small entry | WATCH |
| 6 | PENGU/USD | 0.003447 | 91.946 | 61.654 | +1.68% | +3.06% | 5.12x | 2.9 | 2026-12-05T17:24:55.591669+00:00 | Not calibrated | STRONG 100/100 | HIGH 65/100 | Consider small entry | WATCH |
| 7 | PI/USD | 0.04763 | 86.697 | 62.182 | +4.64% | +2.30% | 2.30x | 2.1 | 2026-12-05T17:24:55.591669+00:00 | Not calibrated | STRONG 98/100 | HIGH 67/100 | Consider small entry | WATCH |
| 8 | CC/USD | 0.06651 | 82.174 | 66.867 | +3.04% | +0.06% | 2.77x | 10.5 | 2026-12-05T17:24:55.591669+00:00 | Not calibrated | STRONG 81/100 | HIGH 61/100 | Watch | WATCH |
| 9 | BILL/USD | 0.003417 | 80.569 | 74.562 | +7.45% | -0.27% | 1.73x | 5.8 | 2026-12-05T17:24:55.591669+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 10 | PYTH/USD | 0.03975 | 80.190 | 63.759 | +5.35% | +0.29% | 2.54x | 12.5 | 2026-12-05T17:24:55.591669+00:00 | Not calibrated | STRONG 90/100 | HIGH 66/100 | Consider small entry | WATCH |
| 11 | TRUMP/USD | 0.7429 | 78.986 | 75.662 | +7.79% | -0.01% | 1.34x | 12.1 | 2026-12-05T17:24:55.591669+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |
| 12 | SKY/USD | 0.04273 | 74.305 | 71.574 | +6.83% | +0.14% | 1.20x | 18.7 | 2026-12-05T17:24:55.591669+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 93.284 | 2.974e-06 | -0.07% | 1.03x |
| 2 | HBAR/USD | 92.489 | 0.04658 | -0.20% | 2.94x |
| 3 | XLM/USD | 92.007 | 0.109928 | -0.61% | 4.27x |
| 4 | ENA/USD | 89.791 | 0.0899 | +0.12% | 1.44x |
| 5 | TRUMP/USD | 75.662 | 0.7429 | -0.01% | 1.34x |
| 6 | BILL/USD | 74.562 | 0.003417 | -0.27% | 1.73x |
| 7 | SKY/USD | 71.574 | 0.04273 | +0.14% | 1.20x |
| 8 | CC/USD | 66.867 | 0.06651 | +0.06% | 2.77x |
| 9 | PYTH/USD | 63.759 | 0.03975 | +0.29% | 2.54x |
| 10 | PI/USD | 62.182 | 0.04763 | +2.30% | 2.30x |
| 11 | PENGU/USD | 61.654 | 0.003447 | +3.06% | 5.12x |
| 12 | WLD/USD | 60.078 | 0.1957 | +4.27% | 2.13x |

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

- Persisted scans: 3148; predictions: 28741; observations: 1909182.
- Matured sampled outcomes across 1/6/24/48h: 79760; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 423 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47547166255 · **Generation:** 3148 · **Legacy run:** 47547166255
**Main quote time:** 2026-12-05T17:25:03.624357+00:00 · **Legacy report time:** 2026-12-05T17:25:28.981199+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HBAR/USD ⭐ | 0.04658 | 106.50 | -0.20% | 2.94x | STRONG 90/100 | HIGH 61/100 | Watch |
| 2 | XLM/USD ⭐ | 0.109928 | 103.96 | -0.61% | 4.27x | STRONG 90/100 | HIGH 61/100 | Watch |
| 3 | ENA/USD ⭐ | 0.0899 | 94.78 | +0.12% | 1.44x | STRONG 87/100 | HIGH 61/100 | Watch |
| 4 | PEPE/USD ⭐ | 2.974e-06 | 93.28 | -0.07% | 1.03x | MODERATE 62/100 | VERY_HIGH 74/100 | Watch |
| 5 | WLD/USD | 0.1957 | 92.68 | +4.27% | 2.13x | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 6 | PENGU/USD | 0.003447 | 91.95 | +3.06% | 5.12x | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 7 | PI/USD | 0.04763 | 86.70 | +2.30% | 2.30x | STRONG 98/100 | HIGH 67/100 | Consider small entry |
| 8 | CC/USD | 0.06651 | 82.17 | +0.06% | 2.77x | STRONG 81/100 | HIGH 61/100 | Watch |
| 9 | BILL/USD ⭐ | 0.003417 | 80.57 | -0.27% | 1.73x | STRONG 70/100 | HIGH 66/100 | Watch |
| 10 | PYTH/USD ⭐ | 0.03975 | 80.19 | +0.29% | 2.54x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 11 | TRUMP/USD ⭐ | 0.7429 | 78.99 | -0.01% | 1.34x | MODERATE 64/100 | HIGH 67/100 | Watch |
| 12 | SKY/USD ⭐ | 0.04273 | 74.31 | +0.14% | 1.20x | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.0896 | 100.00 | +3.82% | 3.47x | 11613 | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | HBAR/USD ⭐ | 0.04641 | 100.00 | +2.36% | 4.05x | 35562 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD | 24.247 | 100.00 | +4.37% | 2.98x | 19273 | STRONG 95/100 | VERY_HIGH 77/100 | Watch |
| 4 | XLM/USD ⭐ | 0.109699 | 99.16 | +2.05% | 4.73x | 34687 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 5 | ASTER/USD | 0.38966 | 92.78 | +2.62% | 3.11x | 8703 | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 6 | PEPE/USD ⭐ | 2.967e-06 | 92.23 | +2.13% | 1.21x | 16620 | STRONG 86/100 | HIGH 68/100 | Watch |
| 7 | PYTH/USD ⭐ | 0.03972 | 87.53 | +3.11% | 5.57x | 3659 | STRONG 94/100 | VERY_HIGH 82/100 | Watch |
| 8 | TRUMP/USD ⭐ | 0.7416 | 87.40 | +3.21% | 2.34x | 5082 | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 9 | LIGHTER/USD | 2.136 | 86.02 | +2.84% | 1.53x | 10512 | STRONG 78/100 | HIGH 67/100 | Consider small entry |
| 10 | SKY/USD ⭐ | 0.04268 | 83.74 | +2.25% | 1.86x | 7083 | STRONG 92/100 | HIGH 66/100 | Consider small entry |
| 11 | BILL/USD ⭐ | 0.003417 | 83.67 | +1.39% | 3.78x | 3502 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 12 | PONS/USD | 0.0831 | 81.46 | +4.65% | 1.66x | 3905 | STRONG 81/100 | VERY_HIGH 83/100 | Watch |

**Same-run overlap:** HBAR/USD, XLM/USD, ENA/USD, PEPE/USD, BILL/USD, PYTH/USD, TRUMP/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
