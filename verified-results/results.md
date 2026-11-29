# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T12:38:31.581040+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46262992853
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** e3683fc2ce3e4a7ded53615935f7beb5d694845d (atomic ledger/results publication)
**Ledger generation:** 2301 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.391e-06 | 59.665 | 43.192 | +0.44% | +0.29% | 5.97x | 8.8 | 2026-11-29T12:38:24.352874+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.0534 | 59.579 | 62.027 | +1.41% | -1.00% | 1.26x | 5.6 | 2026-11-29T12:38:24.352874+00:00 | Not calibrated | WEAK 40/100 | HIGH 65/100 | Watch | WATCH |
| 3 | LIGHTER/USD | 2.652 | 53.883 | 49.750 | +3.88% | -0.53% | 1.68x | 18.9 | 2026-11-29T12:38:24.352874+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | ICP/USD | 1.9 | 45.933 | 33.358 | +0.69% | -0.26% | 2.39x | 10.5 | 2026-11-29T12:38:24.352874+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | LINK/USD | 9.13061 | 40.484 | 49.988 | +1.00% | -0.26% | 0.18x | 3.1 | 2026-11-29T12:38:24.352874+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | SENT/USD | 0.025384 | 24.985 | 32.370 | +0.68% | -0.35% | 0.44x | 7.1 | 2026-11-29T12:38:24.352874+00:00 | Not calibrated | WEAK 17/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 62.027 | 0.0534 | -1.00% | 1.26x |
| 2 | LINK/USD | 49.988 | 9.13061 | -0.26% | 0.18x |
| 3 | LIGHTER/USD | 49.750 | 2.652 | -0.53% | 1.68x |
| 4 | PEPE/USD | 43.192 | 3.391e-06 | +0.29% | 5.97x |
| 5 | ICP/USD | 33.358 | 1.9 | -0.26% | 2.39x |
| 6 | SENT/USD | 32.370 | 0.025384 | -0.35% | 0.44x |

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

- Persisted scans: 2301; predictions: 20041; observations: 1393723.
- Matured sampled outcomes across 1/6/24/48h: 50776; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46262992853 · **Generation:** 2301 · **Legacy run:** 46262992853
**Main quote time:** 2026-11-29T12:38:31.581040+00:00 · **Legacy report time:** 2026-11-29T12:39:15.212604+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.391e-06 | 59.67 | +0.29% | 5.97x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD | 0.0534 | 59.58 | -1.00% | 1.26x | WEAK 40/100 | HIGH 65/100 | Watch |
| 3 | LIGHTER/USD | 2.652 | 53.88 | -0.53% | 1.68x | WEAK 42/100 | VERY_HIGH 72/100 | Watch |
| 4 | ICP/USD | 1.9 | 45.93 | -0.26% | 2.39x | MODERATE 48/100 | VERY_HIGH 72/100 | Watch |
| 5 | LINK/USD | 9.13061 | 40.48 | -0.26% | 0.18x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | SENT/USD | 0.025384 | 24.98 | -0.35% | 0.44x | WEAK 17/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.391e-06 | 44.92 | +0.29% | 5.97x | 5761 | STRONG 87/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
