# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T07:35:18.522808+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49744210097
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** eec1e80f2164fdbf50e5bcff74e60118887f3ca2 (atomic ledger/results publication)
**Ledger generation:** 4353 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 150.8347 | 100.731 | 82.029 | +4.45% | +0.76% | 2.49x | 8.2 | 2026-12-16T07:35:10.163002+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | LTC/USD | 42.1 | 92.338 | 79.495 | +3.67% | +1.13% | 1.72x | 2.4 | 2026-12-16T07:35:10.163002+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ZBCN/USD | 0.00155 | 83.345 | 59.452 | +11.19% | +3.20% | 1.79x | 38.9 | 2026-12-16T07:35:10.163002+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | SOL/USD | 55.29 | 77.459 | 60.097 | +0.86% | +0.47% | 10.29x | 1.8 | 2026-12-16T07:35:10.163002+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | PONS/USD | 0.1459 | 75.326 | 68.491 | +6.26% | +0.34% | 1.51x | 13.7 | 2026-12-16T07:35:10.163002+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.8124 | 72.705 | 71.165 | +7.18% | -0.25% | 1.28x | 14.8 | 2026-12-16T07:35:10.163002+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | ETH/USD | 1390.56 | 70.936 | 60.750 | +0.83% | +0.26% | 1.89x | 0.1 | 2026-12-16T07:35:10.163002+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | VVV/USD | 23.875 | 68.915 | 71.572 | +3.72% | -0.23% | 0.85x | 6.3 | 2026-12-16T07:35:10.163002+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 9 | HYPE/USD | 63.09 | 68.601 | 65.378 | +1.71% | +0.11% | 1.27x | 3.2 | 2026-12-16T07:35:10.163002+00:00 | Not calibrated | MODERATE 59/100 | HIGH 55/100 | Watch | WATCH |
| 10 | INJ/USD | 4.74 | 57.778 | 43.025 | +1.37% | +0.17% | 2.39x | 4.2 | 2026-12-16T07:35:10.163002+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 11 | ADA/USD | 0.120236 | 51.162 | 43.946 | +0.65% | +0.50% | 1.47x | 5.5 | 2026-12-16T07:35:10.163002+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 12 | TRX/USD | 0.28201 | 49.906 | 48.589 | +1.17% | +0.10% | 1.08x | 0.9 | 2026-12-16T07:35:10.163002+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 82.029 | 150.8347 | +0.76% | 2.49x |
| 2 | LTC/USD | 79.495 | 42.1 | +1.13% | 1.72x |
| 3 | VVV/USD | 71.572 | 23.875 | -0.23% | 0.85x |
| 4 | TRUMP/USD | 71.165 | 0.8124 | -0.25% | 1.28x |
| 5 | PONS/USD | 68.491 | 0.1459 | +0.34% | 1.51x |
| 6 | HYPE/USD | 65.378 | 63.09 | +0.11% | 1.27x |
| 7 | ETH/USD | 60.750 | 1390.56 | +0.26% | 1.89x |
| 8 | SOL/USD | 60.097 | 55.29 | +0.47% | 10.29x |
| 9 | ZBCN/USD | 59.452 | 0.00155 | +3.20% | 1.79x |
| 10 | TRX/USD | 48.589 | 0.28201 | +0.10% | 1.08x |
| 11 | ADA/USD | 43.946 | 0.120236 | +0.50% | 1.47x |
| 12 | INJ/USD | 43.025 | 4.74 | +0.17% | 2.39x |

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

- Persisted scans: 4353; predictions: 42130; observations: 2631849.
- Matured sampled outcomes across 1/6/24/48h: 123965; gap abstentions: 39418. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49744210097 · **Generation:** 4353 · **Legacy run:** 49744210097
**Main quote time:** 2026-12-16T07:35:18.522808+00:00 · **Legacy report time:** 2026-12-16T07:35:47.373689+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 150.8347 | 100.73 | +0.76% | 2.49x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 42.1 | 92.34 | +1.13% | 1.72x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZBCN/USD ⭐ | 0.00155 | 83.35 | +3.20% | 1.79x | STRONG 82/100 | VERY_HIGH 82/100 | Watch |
| 4 | SOL/USD | 55.29 | 77.46 | +0.47% | 10.29x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 5 | PONS/USD ⭐ | 0.1459 | 75.33 | +0.34% | 1.51x | STRONG 88/100 | VERY_HIGH 73/100 | Watch |
| 6 | TRUMP/USD | 0.8124 | 72.70 | -0.25% | 1.28x | WEAK 41/100 | VERY_HIGH 72/100 | Watch |
| 7 | ETH/USD ⭐ | 1390.56 | 70.94 | +0.26% | 1.89x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 8 | VVV/USD | 23.875 | 68.92 | -0.23% | 0.85x | WEAK 39/100 | HIGH 68/100 | Watch |
| 9 | HYPE/USD ⭐ | 63.09 | 68.60 | +0.11% | 1.27x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 10 | INJ/USD | 4.74 | 57.78 | +0.17% | 2.39x | STRONG 74/100 | HIGH 60/100 | Watch |
| 11 | ADA/USD | 0.120236 | 51.16 | +0.50% | 1.47x | STRONG 71/100 | HIGH 55/100 | Watch |
| 12 | TRX/USD | 0.28201 | 49.91 | +0.10% | 1.08x | MODERATE 50/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 42.11 | 97.84 | +1.13% | 1.72x | 20568 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 150.8289 | 93.24 | +0.76% | 2.49x | 8406 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZBCN/USD ⭐ | 0.00155 | 83.51 | +3.20% | 1.79x | 7689 | STRONG 87/100 | VERY_HIGH 82/100 | Watch |
| 4 | PONS/USD ⭐ | 0.1457 | 73.98 | +0.34% | 1.51x | 5377 | STRONG 87/100 | VERY_HIGH 73/100 | Watch |
| 5 | HYPE/USD ⭐ | 63.16 | 68.93 | +0.11% | 1.27x | 16254 | MODERATE 69/100 | HIGH 55/100 | Watch |
| 6 | DOT/USD | 0.546 | 66.17 | +0.76% | 1.79x | 12786 | STRONG 78/100 | HIGH 60/100 | Watch |
| 7 | ETH/USD ⭐ | 1390.07 | 64.67 | +0.26% | 1.89x | 42277 | STRONG 87/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TAO/USD, LTC/USD, ZBCN/USD, PONS/USD, ETH/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
