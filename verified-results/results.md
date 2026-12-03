# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T05:24:10.094791+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47041745408
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 846aa0f4ea378b050abb981f19d39da9b9e1b4c6 (atomic ledger/results publication)
**Ledger generation:** 2823 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.10081 | 53.095 | 55.035 | +4.07% | -1.11% | 1.36x | 22.8 | 2026-12-03T05:24:05.535906+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.1608 | 46.040 | 54.238 | +0.61% | -1.19% | 0.78x | 10.1 | 2026-12-03T05:24:05.535906+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 3 | SENT/USD | 0.026605 | 41.169 | 39.768 | +1.60% | -0.67% | 1.48x | 6.4 | 2026-12-03T05:24:05.535906+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04802 | 37.314 | 44.262 | +0.71% | -0.58% | 0.59x | 10.4 | 2026-12-03T05:24:05.535906+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | TRUMP/USD | 0.7791 | 27.200 | 28.191 | +0.45% | +0.21% | 0.80x | 27.0 | 2026-12-03T05:24:05.535906+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | CAP/USD | 0.092506 | 26.829 | 34.260 | +0.53% | -0.06% | 0.29x | 6.1 | 2026-12-03T05:24:05.535906+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 55.035 | 0.10081 | -1.11% | 1.36x |
| 2 | NEAR/USD | 54.238 | 3.1608 | -1.19% | 0.78x |
| 3 | NIGHT/USD | 44.262 | 0.04802 | -0.58% | 0.59x |
| 4 | SENT/USD | 39.768 | 0.026605 | -0.67% | 1.48x |
| 5 | CAP/USD | 34.260 | 0.092506 | -0.06% | 0.29x |
| 6 | TRUMP/USD | 28.191 | 0.7791 | +0.21% | 0.80x |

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

- Persisted scans: 2823; predictions: 25908; observations: 1712119.
- Matured sampled outcomes across 1/6/24/48h: 72251; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 383 (sampled only; not a success-rate estimate).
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

**Writer:** 47041745408 · **Generation:** 2823 · **Legacy run:** 47041745408
**Main quote time:** 2026-12-03T05:24:10.094791+00:00 · **Legacy report time:** 2026-12-03T05:25:00.210325+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.10081 | 53.10 | -1.11% | 1.36x | WEAK 37/100 | VERY_HIGH 77/100 | Watch |
| 2 | NEAR/USD | 3.1608 | 46.04 | -1.19% | 0.78x | WEAK 23/100 | VERY_HIGH 78/100 | Do nothing |
| 3 | SENT/USD | 0.026605 | 41.17 | -0.67% | 1.48x | WEAK 41/100 | HIGH 66/100 | Watch |
| 4 | NIGHT/USD | 0.04802 | 37.31 | -0.58% | 0.59x | WEAK 19/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | TRUMP/USD | 0.7791 | 27.20 | +0.21% | 0.80x | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | CAP/USD | 0.092506 | 26.83 | -0.06% | 0.29x | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
