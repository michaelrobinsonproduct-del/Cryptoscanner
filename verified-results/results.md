# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T11:24:25.897410+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49784420310
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3b8d40e22f6759637122a8c1402a96de538f9773 (atomic ledger/results publication)
**Ledger generation:** 4375 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BASED/USD | 0.05259 | 110.930 | 71.090 | +6.39% | +4.97% | 2.93x | 19.0 | 2026-12-16T11:24:18.067786+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | VVV/USD | 24.624 | 93.806 | 79.673 | +6.98% | +1.40% | 1.71x | 30.9 | 2026-12-16T11:24:18.067786+00:00 | Not calibrated | STRONG 82/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | TAO/USD | 151.7724 | 90.297 | 85.653 | +5.10% | -0.17% | 1.55x | 10.1 | 2026-12-16T11:24:18.067786+00:00 | Not calibrated | MODERATE 60/100 | HIGH 67/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.576e-06 | 78.075 | 63.637 | +3.44% | -0.11% | 2.63x | 8.4 | 2026-12-16T11:24:18.067786+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1442 | 77.987 | 63.397 | +5.03% | +0.98% | 1.97x | 6.9 | 2026-12-16T11:24:18.067786+00:00 | Not calibrated | STRONG 84/100 | HIGH 60/100 | Consider small entry | WATCH |
| 6 | SOL/USD | 55.28 | 71.697 | 59.969 | +0.84% | -0.16% | 2.25x | 1.8 | 2026-12-16T11:24:18.067786+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 7 | HYPE/USD | 64.2 | 69.176 | 77.930 | +3.50% | +0.02% | 0.12x | 3.1 | 2026-12-16T11:24:18.067786+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LTC/USD | 41.38 | 66.934 | 65.855 | +1.90% | +0.19% | 1.01x | 4.8 | 2026-12-16T11:24:18.067786+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 9 | TRUMP/USD | 0.8113 | 65.252 | 62.360 | +7.03% | -0.17% | 1.38x | 34.6 | 2026-12-16T11:24:18.067786+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 10 | TRX/USD | 0.281143 | 60.438 | 45.471 | +0.86% | -0.01% | 2.98x | 2.2 | 2026-12-16T11:24:18.067786+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 11 | LINK/USD | 6.95422 | 58.822 | 48.546 | +0.45% | -0.03% | 2.04x | 4.3 | 2026-12-16T11:24:18.067786+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 12 | INJ/USD | 4.774 | 57.271 | 47.409 | +2.10% | +0.25% | 1.86x | 4.2 | 2026-12-16T11:24:18.067786+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 85.653 | 151.7724 | -0.17% | 1.55x |
| 2 | VVV/USD | 79.673 | 24.624 | +1.40% | 1.71x |
| 3 | HYPE/USD | 77.930 | 64.2 | +0.02% | 0.12x |
| 4 | BASED/USD | 71.090 | 0.05259 | +4.97% | 2.93x |
| 5 | LTC/USD | 65.855 | 41.38 | +0.19% | 1.01x |
| 6 | PEPE/USD | 63.637 | 3.576e-06 | -0.11% | 2.63x |
| 7 | PONS/USD | 63.397 | 0.1442 | +0.98% | 1.97x |
| 8 | TRUMP/USD | 62.360 | 0.8113 | -0.17% | 1.38x |
| 9 | SOL/USD | 59.969 | 55.28 | -0.16% | 2.25x |
| 10 | LINK/USD | 48.546 | 6.95422 | -0.03% | 2.04x |
| 11 | INJ/USD | 47.409 | 4.774 | +0.25% | 1.86x |
| 12 | TRX/USD | 45.471 | 0.281143 | -0.01% | 2.98x |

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

- Persisted scans: 4375; predictions: 42394; observations: 2645028.
- Matured sampled outcomes across 1/6/24/48h: 124517; gap abstentions: 39731. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49784420310 · **Generation:** 4375 · **Legacy run:** 49784420310
**Main quote time:** 2026-12-16T11:24:25.897410+00:00 · **Legacy report time:** 2026-12-16T11:24:52.270459+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BASED/USD ⭐ | 0.05259 | 110.93 | +4.97% | 2.93x | STRONG 100/100 | VERY_HIGH 76/100 | Watch |
| 2 | VVV/USD ⭐ | 24.624 | 93.81 | +1.40% | 1.71x | STRONG 92/100 | HIGH 67/100 | Consider small entry |
| 3 | TAO/USD | 151.7724 | 90.30 | -0.17% | 1.55x | MODERATE 60/100 | HIGH 67/100 | Watch |
| 4 | PEPE/USD | 3.576e-06 | 78.08 | -0.11% | 2.63x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 5 | PONS/USD ⭐ | 0.1442 | 77.99 | +0.98% | 1.97x | STRONG 94/100 | HIGH 60/100 | Consider small entry |
| 6 | SOL/USD | 55.28 | 71.70 | -0.16% | 2.25x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 7 | HYPE/USD | 64.2 | 69.18 | +0.02% | 0.12x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 8 | LTC/USD | 41.38 | 66.93 | +0.19% | 1.01x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 9 | TRUMP/USD | 0.8113 | 65.25 | -0.17% | 1.38x | WEAK 43/100 | VERY_HIGH 78/100 | Watch |
| 10 | TRX/USD | 0.281143 | 60.44 | -0.01% | 2.98x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 11 | LINK/USD | 6.95422 | 58.82 | -0.03% | 2.04x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 12 | INJ/USD | 4.774 | 57.27 | +0.25% | 1.86x | STRONG 74/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BASED/USD ⭐ | 0.05241 | 89.23 | +4.97% | 2.93x | 4662 | STRONG 100/100 | VERY_HIGH 76/100 | Watch |
| 2 | VVV/USD ⭐ | 24.619 | 89.11 | +1.40% | 1.71x | 10064 | STRONG 90/100 | HIGH 67/100 | Consider small entry |
| 3 | MON/USD | 0.00754 | 84.04 | +1.08% | 7.17x | 4976 | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 4 | PONS/USD ⭐ | 0.1441 | 77.83 | +0.98% | 1.97x | 5536 | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 5 | PIEVERSE/USD | 4.5667 | 77.04 | +1.87% | 1.24x | 3091 | MODERATE 69/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** BASED/USD, VVV/USD, PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
