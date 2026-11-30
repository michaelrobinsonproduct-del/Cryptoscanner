# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T20:20:57.411969+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46504871546
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 2788e1fe62fe50d73d776578653596a9ecc6795e (atomic ledger/results publication)
**Ledger generation:** 2489 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BASED/USD | 0.04239 | 66.922 | 66.481 | +7.62% | -0.19% | 1.14x | 18.9 | 2026-11-30T20:20:48.358331+00:00 | Not calibrated | WEAK 38/100 | EXTREME 86/100 | Do nothing | WATCH |
| 2 | ZEC/USD | 766.18 | 65.072 | 67.674 | +2.10% | -0.04% | 0.76x | 4.1 | 2026-11-30T20:20:48.358331+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 3 | 2Z/USD | 0.01672 | 59.962 | 55.839 | +6.63% | +0.30% | 1.26x | 41.9 | 2026-11-30T20:20:48.358331+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.7392 | 59.796 | 61.514 | +4.26% | -0.51% | 1.08x | 8.1 | 2026-11-30T20:20:48.358331+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | AAVE/USD | 92.58 | 32.830 | 40.860 | +1.06% | +0.00% | 0.20x | 5.4 | 2026-11-30T20:20:48.358331+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | DOT/USD | 0.6335 | 29.887 | 35.441 | +0.44% | -0.13% | 0.51x | 1.6 | 2026-11-30T20:20:48.358331+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 7 | W/USD | 0.0089 | 25.413 | 32.702 | +0.45% | +0.23% | 0.16x | 3.4 | 2026-11-30T20:20:48.358331+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 67.674 | 766.18 | -0.04% | 0.76x |
| 2 | BASED/USD | 66.481 | 0.04239 | -0.19% | 1.14x |
| 3 | TRUMP/USD | 61.514 | 0.7392 | -0.51% | 1.08x |
| 4 | 2Z/USD | 55.839 | 0.01672 | +0.30% | 1.26x |
| 5 | AAVE/USD | 40.860 | 92.58 | +0.00% | 0.20x |
| 6 | DOT/USD | 35.441 | 0.6335 | -0.13% | 0.51x |
| 7 | W/USD | 32.702 | 0.0089 | +0.23% | 0.16x |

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

- Persisted scans: 2489; predictions: 22187; observations: 1508238.
- Matured sampled outcomes across 1/6/24/48h: 57793; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 17; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46504871546 · **Generation:** 2489 · **Legacy run:** 46504871546
**Main quote time:** 2026-11-30T20:20:57.411969+00:00 · **Legacy report time:** 2026-11-30T20:21:42.302170+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BASED/USD | 0.04239 | 66.92 | -0.19% | 1.14x | WEAK 38/100 | EXTREME 86/100 | Do nothing |
| 2 | ZEC/USD | 766.18 | 65.07 | -0.04% | 0.76x | WEAK 38/100 | HIGH 68/100 | Watch |
| 3 | 2Z/USD ⭐ | 0.01672 | 59.96 | +0.30% | 1.26x | MODERATE 60/100 | VERY_HIGH 82/100 | Watch |
| 4 | TRUMP/USD | 0.7392 | 59.80 | -0.51% | 1.08x | WEAK 40/100 | VERY_HIGH 73/100 | Watch |
| 5 | AAVE/USD | 92.58 | 32.83 | +0.00% | 0.20x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |
| 6 | DOT/USD | 0.6335 | 29.89 | -0.13% | 0.51x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |
| 7 | W/USD | 0.0089 | 25.41 | +0.23% | 0.16x | WEAK 43/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | 2Z/USD ⭐ | 0.01672 | 69.52 | +0.30% | 1.26x | 2218 | STRONG 75/100 | HIGH 66/100 | Watch |

**Same-run overlap:** 2Z/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
