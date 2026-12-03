# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T21:18:53.153205+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47204507786
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 0dce3e6e4adbcf7d29c629e969f58712da71a101 (atomic ledger/results publication)
**Ledger generation:** 2910 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.4177 | 96.779 | 96.194 | +8.79% | +0.01% | 1.06x | 7.6 | 2026-12-03T21:18:44.679684+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.0507 | 95.511 | 96.490 | +6.33% | +0.10% | 0.85x | 2.0 | 2026-12-03T21:18:44.679684+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 3 | PEARL/USD | 1.5262 | 79.642 | 69.908 | +4.28% | +1.78% | 1.08x | 17.7 | 2026-12-03T21:18:44.679684+00:00 | Not calibrated | STRONG 70/100 | HIGH 68/100 | Watch | WATCH |
| 4 | INJ/USD | 6.24 | 71.176 | 76.090 | +3.59% | +0.03% | 0.49x | 8.0 | 2026-12-03T21:18:44.679684+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PAXG/USD | 3719.09 | 70.679 | 71.486 | +2.47% | -0.14% | 0.99x | 1.6 | 2026-12-03T21:18:44.679684+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.8132 | 63.029 | 67.996 | +4.85% | -0.40% | 0.70x | 14.8 | 2026-12-03T21:18:44.679684+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 7 | XAUT/USD | 3717.9 | 59.098 | 61.121 | +2.36% | -0.13% | 0.86x | 0.3 | 2026-12-03T21:18:44.679684+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 8 | MORPHO/USD | 1.61034 | 53.042 | 58.550 | +4.30% | -0.53% | 0.72x | 16.4 | 2026-12-03T21:18:44.679684+00:00 | Not calibrated | WEAK 27/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | XPL/USD | 0.04678 | 50.422 | 50.255 | +2.93% | +1.17% | 0.43x | 8.6 | 2026-12-03T21:18:44.679684+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | HYPE/USD | 64.39 | 42.844 | 55.627 | +0.31% | -1.18% | 0.31x | 3.1 | 2026-12-03T21:18:44.679684+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | OP/USD | 0.07298 | 39.929 | 43.298 | +1.83% | -0.17% | 0.75x | 6.9 | 2026-12-03T21:18:44.679684+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | BAT/USD | 0.07113 | 26.299 | 30.834 | +0.42% | -0.14% | 0.62x | 8.5 | 2026-12-03T21:18:44.679684+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 96.490 | 0.0507 | +0.10% | 0.85x |
| 2 | NEAR/USD | 96.194 | 3.4177 | +0.01% | 1.06x |
| 3 | INJ/USD | 76.090 | 6.24 | +0.03% | 0.49x |
| 4 | PAXG/USD | 71.486 | 3719.09 | -0.14% | 0.99x |
| 5 | PEARL/USD | 69.908 | 1.5262 | +1.78% | 1.08x |
| 6 | TRUMP/USD | 67.996 | 0.8132 | -0.40% | 0.70x |
| 7 | XAUT/USD | 61.121 | 3717.9 | -0.13% | 0.86x |
| 8 | MORPHO/USD | 58.550 | 1.61034 | -0.53% | 0.72x |
| 9 | HYPE/USD | 55.627 | 64.39 | -1.18% | 0.31x |
| 10 | XPL/USD | 50.255 | 0.04678 | +1.17% | 0.43x |
| 11 | OP/USD | 43.298 | 0.07298 | -0.17% | 0.75x |
| 12 | BAT/USD | 30.834 | 0.07113 | -0.14% | 0.62x |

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

- Persisted scans: 2910; predictions: 26601; observations: 1765151.
- Matured sampled outcomes across 1/6/24/48h: 73426; gap abstentions: 28371. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47204507786 · **Generation:** 2910 · **Legacy run:** 47204507786
**Main quote time:** 2026-12-03T21:18:53.153205+00:00 · **Legacy report time:** 2026-12-03T21:19:43.431099+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.4177 | 96.78 | +0.01% | 1.06x | STRONG 73/100 | HIGH 62/100 | Watch |
| 2 | NIGHT/USD | 0.0507 | 95.51 | +0.10% | 0.85x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 3 | PEARL/USD ⭐ | 1.5262 | 79.64 | +1.78% | 1.08x | STRONG 80/100 | HIGH 68/100 | Watch |
| 4 | INJ/USD | 6.24 | 71.18 | +0.03% | 0.49x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 5 | PAXG/USD | 3719.09 | 70.68 | -0.14% | 0.99x | WEAK 40/100 | HIGH 68/100 | Watch |
| 6 | TRUMP/USD | 0.8132 | 63.03 | -0.40% | 0.70x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |
| 7 | XAUT/USD | 3717.9 | 59.10 | -0.13% | 0.86x | WEAK 35/100 | HIGH 68/100 | Watch |
| 8 | MORPHO/USD | 1.61034 | 53.04 | -0.53% | 0.72x | WEAK 27/100 | EXTREME 87/100 | Do nothing |
| 9 | XPL/USD | 0.04678 | 50.42 | +1.17% | 0.43x | MODERATE 55/100 | VERY_HIGH 75/100 | Watch |
| 10 | HYPE/USD | 64.39 | 42.84 | -1.18% | 0.31x | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | OP/USD | 0.07298 | 39.93 | -0.17% | 0.75x | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | BAT/USD | 0.07113 | 26.30 | -0.14% | 0.62x | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.5331 | 87.01 | +1.78% | 1.08x | 18963 | STRONG 84/100 | HIGH 68/100 | Watch |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
