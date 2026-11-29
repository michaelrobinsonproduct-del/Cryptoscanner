# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T13:18:53.300006+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46266410504
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 0b4fb36444c3a847f6c775c39ae4fe11a8dc8ee9 (atomic ledger/results publication)
**Ledger generation:** 2305 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05355 | 69.086 | 62.161 | +1.69% | +0.71% | 1.33x | 9.3 | 2026-11-29T13:18:46.821223+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 2 | HYPE/USD | 63.18 | 61.160 | 59.342 | +0.73% | +0.13% | 1.12x | 1.6 | 2026-11-29T13:18:46.821223+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 3 | MELANIA/USD | 0.0484 | 61.035 | 55.182 | +9.01% | -1.83% | 4.28x | 41.2 | 2026-11-29T13:18:46.821223+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 99/100 | Do nothing | WATCH |
| 4 | LINK/USD | 9.18476 | 58.558 | 54.028 | +1.60% | +0.13% | 1.39x | 4.0 | 2026-11-29T13:18:46.821223+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SOL/USD | 70.72 | 57.727 | 56.677 | +0.34% | -0.06% | 1.13x | 1.4 | 2026-11-29T13:18:46.821223+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ZEC/USD | 722.33 | 53.807 | 55.871 | +0.43% | -0.03% | 0.81x | 4.3 | 2026-11-29T13:18:46.821223+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | SENT/USD | 0.025536 | 52.754 | 38.024 | +1.29% | +0.46% | 2.24x | 4.3 | 2026-11-29T13:18:46.821223+00:00 | Not calibrated | STRONG 81/100 | HIGH 67/100 | Watch | WATCH |
| 8 | SYRUP/USD | 0.06611 | 36.532 | 30.070 | +1.04% | +0.27% | 1.51x | 16.6 | 2026-11-29T13:18:46.821223+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.394e-06 | 35.120 | 43.847 | +0.53% | +0.00% | 0.13x | 8.8 | 2026-11-29T13:18:46.821223+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TIA/USD | 0.3275 | 32.344 | 31.637 | +0.49% | +0.09% | 1.02x | 6.1 | 2026-11-29T13:18:46.821223+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 62.161 | 0.05355 | +0.71% | 1.33x |
| 2 | HYPE/USD | 59.342 | 63.18 | +0.13% | 1.12x |
| 3 | SOL/USD | 56.677 | 70.72 | -0.06% | 1.13x |
| 4 | ZEC/USD | 55.871 | 722.33 | -0.03% | 0.81x |
| 5 | MELANIA/USD | 55.182 | 0.0484 | -1.83% | 4.28x |
| 6 | LINK/USD | 54.028 | 9.18476 | +0.13% | 1.39x |
| 7 | PEPE/USD | 43.847 | 3.394e-06 | +0.00% | 0.13x |
| 8 | SENT/USD | 38.024 | 0.025536 | +0.46% | 2.24x |
| 9 | TIA/USD | 31.637 | 0.3275 | +0.09% | 1.02x |
| 10 | SYRUP/USD | 30.070 | 0.06611 | +0.27% | 1.51x |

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

- Persisted scans: 2305; predictions: 20073; observations: 1396159.
- Matured sampled outcomes across 1/6/24/48h: 50909; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46266410504 · **Generation:** 2305 · **Legacy run:** 46266410504
**Main quote time:** 2026-11-29T13:18:53.300006+00:00 · **Legacy report time:** 2026-11-29T13:19:55.772509+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05355 | 69.09 | +0.71% | 1.33x | STRONG 90/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD ⭐ | 63.18 | 61.16 | +0.13% | 1.12x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 3 | MELANIA/USD | 0.0484 | 61.04 | -1.83% | 4.28x | MODERATE 46/100 | EXTREME 99/100 | Do nothing |
| 4 | LINK/USD ⭐ | 9.18476 | 58.56 | +0.13% | 1.39x | STRONG 74/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD | 70.72 | 57.73 | -0.06% | 1.13x | WEAK 39/100 | HIGH 68/100 | Watch |
| 6 | ZEC/USD | 722.33 | 53.81 | -0.03% | 0.81x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 7 | SENT/USD ⭐ | 0.025536 | 52.75 | +0.46% | 2.24x | STRONG 91/100 | HIGH 67/100 | Consider small entry |
| 8 | SYRUP/USD | 0.06611 | 36.53 | +0.27% | 1.51x | MODERATE 58/100 | VERY_HIGH 73/100 | Watch |
| 9 | PEPE/USD | 3.394e-06 | 35.12 | +0.00% | 0.13x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 10 | TIA/USD | 0.3275 | 32.34 | +0.09% | 1.02x | WEAK 41/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05363 | 73.86 | +0.71% | 1.33x | 21617 | STRONG 92/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD ⭐ | 63.18 | 58.49 | +0.13% | 1.12x | 13795 | MODERATE 64/100 | HIGH 62/100 | Watch |
| 3 | LINK/USD ⭐ | 9.19246 | 56.18 | +0.13% | 1.39x | 5527 | STRONG 73/100 | HIGH 55/100 | Watch |
| 4 | SENT/USD ⭐ | 0.025536 | 44.48 | +0.46% | 2.24x | 5191 | STRONG 82/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** NIGHT/USD, HYPE/USD, LINK/USD, SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
