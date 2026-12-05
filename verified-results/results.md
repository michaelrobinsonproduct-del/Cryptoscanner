# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T11:45:33.237639+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47515583542
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 3cb44bbd5be673a9cccf6f74a0835ed1feb605fa (atomic ledger/results publication)
**Ledger generation:** 3121 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 23.283 | 112.861 | 96.133 | +7.70% | +0.35% | 4.01x | 7.7 | 2026-12-05T11:45:27.284947+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SKY/USD | 0.04295 | 86.731 | 70.916 | +7.38% | +1.08% | 2.04x | 18.6 | 2026-12-05T11:45:27.284947+00:00 | Not calibrated | STRONG 93/100 | HIGH 66/100 | Consider small entry | WATCH |
| 3 | ASTER/USD | 0.37085 | 76.406 | 78.350 | +8.93% | +1.04% | 0.29x | 13.2 | 2026-12-05T11:45:27.284947+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | CT/USD | 0.1327 | 72.007 | 61.488 | +6.93% | -0.90% | 4.79x | 30.1 | 2026-12-05T11:45:27.284947+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 85/100 | Do nothing | WATCH |
| 5 | TON/USD | 0.727 | 70.910 | 73.504 | +5.82% | -0.14% | 0.81x | 13.8 | 2026-12-05T11:45:27.284947+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | XLM/USD | 0.10674 | 68.850 | 73.730 | +2.89% | +0.09% | 0.47x | 3.0 | 2026-12-05T11:45:27.284947+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | EVAA/USD | 0.4927 | 64.911 | 62.327 | +6.53% | +1.09% | 0.71x | 32.5 | 2026-12-05T11:45:27.284947+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | BILL/USD | 0.003424 | 60.714 | 70.420 | +7.67% | -0.44% | 0.25x | 14.5 | 2026-12-05T11:45:27.284947+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | UNI/USD | 3.7932 | 58.464 | 66.124 | +2.00% | -0.38% | 0.42x | 5.8 | 2026-12-05T11:45:27.284947+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | PUMP/USD | 0.002226 | 51.083 | 57.217 | +1.09% | -0.13% | 0.45x | 9.0 | 2026-12-05T11:45:27.284947+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | BNB/USD | 433.75 | 50.714 | 59.161 | +0.94% | -0.42% | 0.37x | 4.8 | 2026-12-05T11:45:27.284947+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TAO/USD | 145.2228 | 49.144 | 59.562 | +1.35% | -0.75% | 0.33x | 9.8 | 2026-12-05T11:45:27.284947+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 96.133 | 23.283 | +0.35% | 4.01x |
| 2 | ASTER/USD | 78.350 | 0.37085 | +1.04% | 0.29x |
| 3 | XLM/USD | 73.730 | 0.10674 | +0.09% | 0.47x |
| 4 | TON/USD | 73.504 | 0.727 | -0.14% | 0.81x |
| 5 | SKY/USD | 70.916 | 0.04295 | +1.08% | 2.04x |
| 6 | BILL/USD | 70.420 | 0.003424 | -0.44% | 0.25x |
| 7 | UNI/USD | 66.124 | 3.7932 | -0.38% | 0.42x |
| 8 | EVAA/USD | 62.327 | 0.4927 | +1.09% | 0.71x |
| 9 | CT/USD | 61.488 | 0.1327 | -0.90% | 4.79x |
| 10 | TAO/USD | 59.562 | 145.2228 | -0.75% | 0.33x |
| 11 | BNB/USD | 59.161 | 433.75 | -0.42% | 0.37x |
| 12 | PUMP/USD | 57.217 | 0.002226 | -0.13% | 0.45x |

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

- Persisted scans: 3121; predictions: 28451; observations: 1892793.
- Matured sampled outcomes across 1/6/24/48h: 78573; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 418 (sampled only; not a success-rate estimate).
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

**Writer:** 47515583542 · **Generation:** 3121 · **Legacy run:** 47515583542
**Main quote time:** 2026-12-05T11:45:33.237639+00:00 · **Legacy report time:** 2026-12-05T11:46:08.559220+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.283 | 112.86 | +0.35% | 4.01x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SKY/USD ⭐ | 0.04295 | 86.73 | +1.08% | 2.04x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 3 | ASTER/USD | 0.37085 | 76.41 | +1.04% | 0.29x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 4 | CT/USD | 0.1327 | 72.01 | -0.90% | 4.79x | MODERATE 56/100 | EXTREME 85/100 | Do nothing |
| 5 | TON/USD | 0.727 | 70.91 | -0.14% | 0.81x | WEAK 35/100 | VERY_HIGH 74/100 | Watch |
| 6 | XLM/USD | 0.10674 | 68.85 | +0.09% | 0.47x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 7 | EVAA/USD | 0.4927 | 64.91 | +1.09% | 0.71x | MODERATE 52/100 | EXTREME 87/100 | Do nothing |
| 8 | BILL/USD | 0.003424 | 60.71 | -0.44% | 0.25x | WEAK 30/100 | EXTREME 87/100 | Do nothing |
| 9 | UNI/USD | 3.7932 | 58.46 | -0.38% | 0.42x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | PUMP/USD | 0.002226 | 51.08 | -0.13% | 0.45x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | BNB/USD | 433.75 | 50.71 | -0.42% | 0.37x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TAO/USD | 145.2228 | 49.14 | -0.75% | 0.33x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.272 | 94.04 | +0.35% | 4.01x | 14864 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SKY/USD ⭐ | 0.04288 | 80.55 | +1.08% | 2.04x | 6119 | STRONG 95/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** VVV/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
