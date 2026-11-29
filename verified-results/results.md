# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T12:20:05.483638+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46261229409
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** f2d79c1ed0c561466028211914dd24aa34fa5ca5 (atomic ledger/results publication)
**Ledger generation:** 2299 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05387 | 80.041 | 66.440 | +2.30% | -0.28% | 4.77x | 9.3 | 2026-11-29T12:19:58.633702+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.394e-06 | 61.625 | 43.524 | +0.53% | +0.62% | 5.87x | 8.8 | 2026-11-29T12:19:58.633702+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 3 | LINK/USD | 9.15241 | 43.238 | 50.747 | +1.24% | +0.07% | 0.22x | 5.0 | 2026-11-29T12:19:58.633702+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ARX/USD | 0.1673 | 33.130 | 46.211 | +4.56% | -2.77% | 1.08x | 33.2 | 2026-11-29T12:19:58.633702+00:00 | Not calibrated | WEAK 17/100 | EXTREME 96/100 | Do nothing | WATCH |
| 5 | SENT/USD | 0.025406 | 24.628 | 32.787 | +0.77% | -0.48% | 0.42x | 7.5 | 2026-11-29T12:19:58.633702+00:00 | Not calibrated | WEAK 17/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 66.440 | 0.05387 | -0.28% | 4.77x |
| 2 | LINK/USD | 50.747 | 9.15241 | +0.07% | 0.22x |
| 3 | ARX/USD | 46.211 | 0.1673 | -2.77% | 1.08x |
| 4 | PEPE/USD | 43.524 | 3.394e-06 | +0.62% | 5.87x |
| 5 | SENT/USD | 32.787 | 0.025406 | -0.48% | 0.42x |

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

- Persisted scans: 2299; predictions: 20029; observations: 1392505.
- Matured sampled outcomes across 1/6/24/48h: 50724; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46261229409 · **Generation:** 2299 · **Legacy run:** 46261229409
**Main quote time:** 2026-11-29T12:20:05.483638+00:00 · **Legacy report time:** 2026-11-29T12:21:08.672809+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05387 | 80.04 | -0.28% | 4.77x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.394e-06 | 61.62 | +0.62% | 5.87x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | LINK/USD | 9.15241 | 43.24 | +0.07% | 0.22x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 4 | ARX/USD | 0.1673 | 33.13 | -2.77% | 1.08x | WEAK 17/100 | EXTREME 96/100 | Do nothing |
| 5 | SENT/USD | 0.025406 | 24.63 | -0.48% | 0.42x | WEAK 17/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05387 | 75.38 | +0.94% | 5.47x | 22413 | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 2 | EVAA/USD | 2.7298 | 54.87 | +2.89% | 3.05x | 2814 | STRONG 72/100 | VERY_HIGH 72/100 | Watch |
| 3 | PEPE/USD ⭐ | 3.398e-06 | 47.52 | +0.38% | 4.80x | 5678 | STRONG 89/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
