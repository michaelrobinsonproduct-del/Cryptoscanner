# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T06:27:31.863655+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49733848636
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5fa8d43a387fe9b31426cd197f41f1a793b80d56 (atomic ledger/results publication)
**Ledger generation:** 4347 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 42.28 | 91.010 | 81.421 | +4.11% | +0.07% | 1.92x | 4.7 | 2026-12-16T06:27:23.949862+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ETH/USD | 1396.1 | 76.338 | 63.562 | +1.23% | -0.44% | 3.53x | 0.1 | 2026-12-16T06:27:23.949862+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HYPE/USD | 63.18 | 75.603 | 66.394 | +1.85% | +0.33% | 1.75x | 3.2 | 2026-12-16T06:27:23.949862+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | TRUMP/USD | 0.8164 | 73.872 | 68.332 | +7.70% | -0.12% | 1.61x | 19.5 | 2026-12-16T06:27:23.949862+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | TAO/USD | 150.4837 | 73.153 | 80.608 | +4.21% | -0.60% | 0.55x | 7.7 | 2026-12-16T06:27:23.949862+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | PONS/USD | 0.1487 | 65.315 | 69.752 | +8.30% | -0.47% | 0.79x | 13.5 | 2026-12-16T06:27:23.949862+00:00 | Not calibrated | WEAK 33/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | ZEC/USD | 627.52 | 64.772 | 64.700 | +1.71% | +0.30% | 0.85x | 4.5 | 2026-12-16T06:27:23.949862+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.516e-06 | 62.990 | 52.762 | +1.71% | +0.23% | 1.91x | 2.8 | 2026-12-16T06:27:23.949862+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XMR/USD | 358.65 | 61.305 | 72.182 | +2.67% | -0.75% | 0.29x | 3.1 | 2026-12-16T06:27:23.949862+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XBT/USD | 44435.9 | 58.745 | 58.109 | +0.45% | -0.41% | 1.27x | 0.0 | 2026-12-16T06:27:23.949862+00:00 | Not calibrated | WEAK 39/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SOL/USD | 55.42 | 58.215 | 61.759 | +1.09% | -0.25% | 0.77x | 1.8 | 2026-12-16T06:27:23.949862+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.280957 | 56.110 | 46.117 | +0.79% | -0.09% | 2.04x | 0.9 | 2026-12-16T06:27:23.949862+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 81.421 | 42.28 | +0.07% | 1.92x |
| 2 | TAO/USD | 80.608 | 150.4837 | -0.60% | 0.55x |
| 3 | XMR/USD | 72.182 | 358.65 | -0.75% | 0.29x |
| 4 | PONS/USD | 69.752 | 0.1487 | -0.47% | 0.79x |
| 5 | TRUMP/USD | 68.332 | 0.8164 | -0.12% | 1.61x |
| 6 | HYPE/USD | 66.394 | 63.18 | +0.33% | 1.75x |
| 7 | ZEC/USD | 64.700 | 627.52 | +0.30% | 0.85x |
| 8 | ETH/USD | 63.562 | 1396.1 | -0.44% | 3.53x |
| 9 | SOL/USD | 61.759 | 55.42 | -0.25% | 0.77x |
| 10 | XBT/USD | 58.109 | 44435.9 | -0.41% | 1.27x |
| 11 | PEPE/USD | 52.762 | 3.516e-06 | +0.23% | 1.91x |
| 12 | TRX/USD | 46.117 | 0.280957 | -0.09% | 2.04x |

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

- Persisted scans: 4347; predictions: 42058; observations: 2628262.
- Matured sampled outcomes across 1/6/24/48h: 123815; gap abstentions: 39289. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49733848636 · **Generation:** 4347 · **Legacy run:** 49733848636
**Main quote time:** 2026-12-16T06:27:31.863655+00:00 · **Legacy report time:** 2026-12-16T06:28:02.196096+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 42.28 | 91.01 | +0.07% | 1.92x | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD | 1396.1 | 76.34 | -0.44% | 3.53x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | HYPE/USD ⭐ | 63.18 | 75.60 | +0.33% | 1.75x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 4 | TRUMP/USD | 0.8164 | 73.87 | -0.12% | 1.61x | MODERATE 52/100 | VERY_HIGH 72/100 | Watch |
| 5 | TAO/USD | 150.4837 | 73.15 | -0.60% | 0.55x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 6 | PONS/USD | 0.1487 | 65.32 | -0.47% | 0.79x | WEAK 33/100 | EXTREME 86/100 | Do nothing |
| 7 | ZEC/USD | 627.52 | 64.77 | +0.30% | 0.85x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 8 | PEPE/USD | 3.516e-06 | 62.99 | +0.23% | 1.91x | STRONG 76/100 | HIGH 55/100 | Watch |
| 9 | XMR/USD | 358.65 | 61.30 | -0.75% | 0.29x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 10 | XBT/USD | 44435.9 | 58.75 | -0.41% | 1.27x | WEAK 39/100 | HIGH 61/100 | Watch |
| 11 | SOL/USD | 55.42 | 58.22 | -0.25% | 0.77x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 12 | TRX/USD | 0.280957 | 56.11 | -0.09% | 2.04x | MODERATE 58/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 42.3 | 99.18 | +0.07% | 1.92x | 20556 | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | ZBCN/USD | 0.001491 | 76.49 | +0.20% | 1.99x | 6902 | STRONG 73/100 | VERY_HIGH 72/100 | Watch |
| 3 | HYPE/USD ⭐ | 63.18 | 75.09 | +0.33% | 1.75x | 17306 | STRONG 93/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** LTC/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
