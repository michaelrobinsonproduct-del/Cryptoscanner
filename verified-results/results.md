# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T01:48:36.709585+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46212570246
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** d3862e19ddf81f071e3e2a6c201875464eb86d84 (atomic ledger/results publication)
**Ledger generation:** 2235 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05477 | 94.100 | 81.220 | +4.01% | +1.22% | 1.68x | 3.7 | 2026-11-29T01:48:28.679002+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | LTC/USD | 44.04 | 67.376 | 52.148 | +0.62% | +0.05% | 4.00x | 2.3 | 2026-11-29T01:48:28.679002+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 3 | BCH/USD | 212.56 | 56.120 | 38.397 | +0.53% | +0.54% | 5.95x | 6.1 | 2026-11-29T01:48:28.679002+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.413e-06 | 44.389 | 45.034 | +1.10% | +0.15% | 0.86x | 8.8 | 2026-11-29T01:48:28.679002+00:00 | Not calibrated | WEAK 42/100 | HIGH 62/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.762 | 40.667 | 40.792 | +0.93% | +0.40% | 0.79x | 13.1 | 2026-11-29T01:48:28.679002+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ONDO/USD | 0.29023 | 38.258 | 40.183 | +1.39% | -0.27% | 0.94x | 10.3 | 2026-11-29T01:48:28.679002+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 7 | SYRUP/USD | 0.06654 | 31.460 | 34.724 | +1.70% | +1.04% | 0.16x | 16.5 | 2026-11-29T01:48:28.679002+00:00 | Not calibrated | WEAK 41/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | SEI/USD | 0.03712 | 25.583 | 28.752 | +0.32% | +0.08% | 0.64x | 10.8 | 2026-11-29T01:48:28.679002+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | TON/USD | 0.959 | 24.279 | 29.570 | +0.42% | +0.21% | 0.37x | 10.4 | 2026-11-29T01:48:28.679002+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | TIA/USD | 0.3271 | 21.406 | 30.565 | +0.37% | +0.03% | 0.07x | 6.1 | 2026-11-29T01:48:28.679002+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | TEL/USD | 0.00231 | 13.584 | 21.657 | +0.48% | -0.26% | 0.32x | 26.0 | 2026-11-29T01:48:28.679002+00:00 | Not calibrated | WEAK 2/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 81.220 | 0.05477 | +1.22% | 1.68x |
| 2 | LTC/USD | 52.148 | 44.04 | +0.05% | 4.00x |
| 3 | PEPE/USD | 45.034 | 3.413e-06 | +0.15% | 0.86x |
| 4 | TRUMP/USD | 40.792 | 0.762 | +0.40% | 0.79x |
| 5 | ONDO/USD | 40.183 | 0.29023 | -0.27% | 0.94x |
| 6 | BCH/USD | 38.397 | 212.56 | +0.54% | 5.95x |
| 7 | SYRUP/USD | 34.724 | 0.06654 | +1.04% | 0.16x |
| 8 | TIA/USD | 30.565 | 0.3271 | +0.03% | 0.07x |
| 9 | TON/USD | 29.570 | 0.959 | +0.21% | 0.37x |
| 10 | SEI/USD | 28.752 | 0.03712 | +0.08% | 0.64x |
| 11 | TEL/USD | 21.657 | 0.00231 | -0.26% | 0.32x |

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

- Persisted scans: 2235; predictions: 19640; observations: 1353548.
- Matured sampled outcomes across 1/6/24/48h: 48608; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46212570246 · **Generation:** 2235 · **Legacy run:** 46212570246
**Main quote time:** 2026-11-29T01:48:36.709585+00:00 · **Legacy report time:** 2026-11-29T01:49:38.225685+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05477 | 94.10 | +1.22% | 1.68x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD | 44.04 | 67.38 | +0.05% | 4.00x | STRONG 79/100 | HIGH 55/100 | Watch |
| 3 | BCH/USD ⭐ | 212.56 | 56.12 | +0.54% | 5.95x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 4 | PEPE/USD | 3.413e-06 | 44.39 | +0.15% | 0.86x | WEAK 42/100 | HIGH 62/100 | Watch |
| 5 | TRUMP/USD | 0.762 | 40.67 | +0.40% | 0.79x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 6 | ONDO/USD | 0.29023 | 38.26 | -0.27% | 0.94x | WEAK 19/100 | VERY_HIGH 79/100 | Do nothing |
| 7 | SYRUP/USD | 0.06654 | 31.46 | +1.04% | 0.16x | WEAK 41/100 | EXTREME 88/100 | Do nothing |
| 8 | SEI/USD | 0.03712 | 25.58 | +0.08% | 0.64x | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | TON/USD | 0.959 | 24.28 | +0.21% | 0.37x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |
| 10 | TIA/USD | 0.3271 | 21.41 | +0.03% | 0.07x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | TEL/USD | 0.00231 | 13.58 | -0.26% | 0.32x | WEAK 2/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05481 | 91.37 | +1.22% | 1.68x | 18005 | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 2 | BCH/USD ⭐ | 212.44 | 44.76 | +0.54% | 5.95x | 2767 | STRONG 87/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD, BCH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
