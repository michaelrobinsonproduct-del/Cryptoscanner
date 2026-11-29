# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T01:58:20.643320+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46213314357
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** df539b5763148fc6dc3339ac4a0073c4401b4930 (atomic ledger/results publication)
**Ledger generation:** 2236 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.0546 | 84.196 | 78.040 | +3.68% | +0.18% | 1.52x | 5.5 | 2026-11-29T01:58:14.125193+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 2 | BCH/USD | 212.32 | 54.811 | 39.269 | +0.42% | +0.11% | 3.55x | 2.8 | 2026-11-29T01:58:14.125193+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 3 | LTC/USD | 43.93 | 47.827 | 49.365 | +0.37% | +0.02% | 0.83x | 4.6 | 2026-11-29T01:58:14.125193+00:00 | Not calibrated | WEAK 44/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ONDO/USD | 0.29089 | 45.016 | 43.308 | +1.62% | -0.54% | 1.44x | 7.9 | 2026-11-29T01:58:14.125193+00:00 | Not calibrated | WEAK 43/100 | HIGH 66/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.766 | 39.533 | 38.101 | +1.46% | +0.66% | 0.81x | 26.1 | 2026-11-29T01:58:14.125193+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.403e-06 | 34.206 | 42.820 | +0.80% | -0.06% | 0.17x | 8.8 | 2026-11-29T01:58:14.125193+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | SEI/USD | 0.03718 | 28.169 | 31.247 | +0.49% | +0.05% | 0.67x | 8.1 | 2026-11-29T01:58:14.125193+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing | WATCH |
| 8 | SYRUP/USD | 0.06647 | 26.804 | 32.452 | +1.59% | +0.56% | 0.15x | 19.6 | 2026-11-29T01:58:14.125193+00:00 | Not calibrated | WEAK 38/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | GALA/USD | 0.001373 | 20.613 | 21.852 | +0.29% | +0.07% | 0.84x | 22.0 | 2026-11-29T01:58:14.125193+00:00 | Not calibrated | WEAK 20/100 | EXTREME 86/100 | Do nothing | WATCH |
| 10 | TEL/USD | 0.002319 | 12.588 | 17.938 | +0.87% | +0.04% | 0.44x | 39.0 | 2026-11-29T01:58:14.125193+00:00 | Not calibrated | WEAK 11/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 78.040 | 0.0546 | +0.18% | 1.52x |
| 2 | LTC/USD | 49.365 | 43.93 | +0.02% | 0.83x |
| 3 | ONDO/USD | 43.308 | 0.29089 | -0.54% | 1.44x |
| 4 | PEPE/USD | 42.820 | 3.403e-06 | -0.06% | 0.17x |
| 5 | BCH/USD | 39.269 | 212.32 | +0.11% | 3.55x |
| 6 | TRUMP/USD | 38.101 | 0.766 | +0.66% | 0.81x |
| 7 | SYRUP/USD | 32.452 | 0.06647 | +0.56% | 0.15x |
| 8 | SEI/USD | 31.247 | 0.03718 | +0.05% | 0.67x |
| 9 | GALA/USD | 21.852 | 0.001373 | +0.07% | 0.84x |
| 10 | TEL/USD | 17.938 | 0.002319 | +0.04% | 0.44x |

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

- Persisted scans: 2236; predictions: 19650; observations: 1354156.
- Matured sampled outcomes across 1/6/24/48h: 48641; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 46213314357 · **Generation:** 2236 · **Legacy run:** 46213314357
**Main quote time:** 2026-11-29T01:58:20.643320+00:00 · **Legacy report time:** 2026-11-29T01:59:20.824943+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.0546 | 84.20 | +0.18% | 1.52x | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | BCH/USD ⭐ | 212.32 | 54.81 | +0.11% | 3.55x | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | LTC/USD | 43.93 | 47.83 | +0.02% | 0.83x | WEAK 44/100 | HIGH 62/100 | Watch |
| 4 | ONDO/USD | 0.29089 | 45.02 | -0.54% | 1.44x | WEAK 43/100 | HIGH 66/100 | Watch |
| 5 | TRUMP/USD | 0.766 | 39.53 | +0.66% | 0.81x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 6 | PEPE/USD | 3.403e-06 | 34.21 | -0.06% | 0.17x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | SEI/USD | 0.03718 | 28.17 | +0.05% | 0.67x | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing |
| 8 | SYRUP/USD | 0.06647 | 26.80 | +0.56% | 0.15x | WEAK 38/100 | EXTREME 88/100 | Do nothing |
| 9 | GALA/USD | 0.001373 | 20.61 | +0.07% | 0.84x | WEAK 20/100 | EXTREME 86/100 | Do nothing |
| 10 | TEL/USD | 0.002319 | 12.59 | +0.04% | 0.44x | WEAK 11/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05462 | 95.65 | +0.18% | 1.52x | 18137 | STRONG 93/100 | HIGH 55/100 | Watch |
| 2 | BCH/USD ⭐ | 212.46 | 46.41 | +0.11% | 3.55x | 2778 | STRONG 78/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD, BCH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
