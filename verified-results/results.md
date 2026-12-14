# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T19:38:56.590467+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49374205827
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c0ec2d3beecb79c044bcd6eb063dd3ad6e2f8a07 (atomic ledger/results publication)
**Ledger generation:** 4150 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 149.5421 | 71.434 | 58.069 | +0.86% | -0.33% | 6.86x | 5.9 | 2026-12-14T19:38:47.715315+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | STRK/USD | 0.04161 | 66.601 | 78.064 | +8.33% | -1.82% | 0.76x | 16.8 | 2026-12-14T19:38:47.715315+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 3 | HYPE/USD | 62.25 | 59.766 | 63.310 | +1.30% | -0.40% | 0.85x | 1.6 | 2026-12-14T19:38:47.715315+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 4 | FIGHT/USD | 0.03912 | 58.303 | 47.215 | +3.44% | +0.41% | 1.90x | 20.5 | 2026-12-14T19:38:47.715315+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | CRO/USD | 0.03692 | 55.683 | 64.736 | +11.98% | -0.35% | 0.27x | 27.1 | 2026-12-14T19:38:47.715315+00:00 | Not calibrated | WEAK 23/100 | EXTREME 93/100 | Do nothing | WATCH |
| 6 | TRUMP/USD | 0.7587 | 49.591 | 50.519 | +3.55% | -0.81% | 1.31x | 15.8 | 2026-12-14T19:38:47.715315+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | LTC/USD | 40.47 | 49.199 | 58.744 | +1.12% | -0.25% | 0.17x | 4.9 | 2026-12-14T19:38:47.715315+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.07047 | 42.639 | 34.993 | +0.48% | +0.55% | 1.49x | 7.1 | 2026-12-14T19:38:47.715315+00:00 | Not calibrated | MODERATE 66/100 | HIGH 60/100 | Watch | WATCH |
| 9 | TRX/USD | 0.277961 | 40.661 | 42.019 | +0.64% | -0.06% | 0.90x | 0.0 | 2026-12-14T19:38:47.715315+00:00 | Not calibrated | WEAK 25/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | ALGO/USD | 0.09385 | 32.801 | 41.568 | +0.97% | -0.07% | 0.16x | 13.9 | 2026-12-14T19:38:47.715315+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 78.064 | 0.04161 | -1.82% | 0.76x |
| 2 | CRO/USD | 64.736 | 0.03692 | -0.35% | 0.27x |
| 3 | HYPE/USD | 63.310 | 62.25 | -0.40% | 0.85x |
| 4 | LTC/USD | 58.744 | 40.47 | -0.25% | 0.17x |
| 5 | TAO/USD | 58.069 | 149.5421 | -0.33% | 6.86x |
| 6 | TRUMP/USD | 50.519 | 0.7587 | -0.81% | 1.31x |
| 7 | FIGHT/USD | 47.215 | 0.03912 | +0.41% | 1.90x |
| 8 | TRX/USD | 42.019 | 0.277961 | -0.06% | 0.90x |
| 9 | ALGO/USD | 41.568 | 0.09385 | -0.07% | 0.16x |
| 10 | CC/USD | 34.993 | 0.07047 | +0.55% | 1.49x |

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

- Persisted scans: 4150; predictions: 39960; observations: 2510648.
- Matured sampled outcomes across 1/6/24/48h: 118757; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49374205827 · **Generation:** 4150 · **Legacy run:** 49374205827
**Main quote time:** 2026-12-14T19:38:56.590467+00:00 · **Legacy report time:** 2026-12-14T19:39:24.943444+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 149.5421 | 71.43 | -0.33% | 6.86x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | STRK/USD | 0.04161 | 66.60 | -1.82% | 0.76x | WEAK 33/100 | VERY_HIGH 78/100 | Do nothing |
| 3 | HYPE/USD | 62.25 | 59.77 | -0.40% | 0.85x | WEAK 35/100 | HIGH 68/100 | Watch |
| 4 | FIGHT/USD ⭐ | 0.03912 | 58.30 | +0.41% | 1.90x | STRONG 74/100 | VERY_HIGH 72/100 | Watch |
| 5 | CRO/USD | 0.03692 | 55.68 | -0.35% | 0.27x | WEAK 23/100 | EXTREME 93/100 | Do nothing |
| 6 | TRUMP/USD | 0.7587 | 49.59 | -0.81% | 1.31x | WEAK 40/100 | VERY_HIGH 72/100 | Watch |
| 7 | LTC/USD | 40.47 | 49.20 | -0.25% | 0.17x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | CC/USD | 0.07047 | 42.64 | +0.55% | 1.49x | MODERATE 66/100 | HIGH 60/100 | Watch |
| 9 | TRX/USD | 0.277961 | 40.66 | -0.06% | 0.90x | WEAK 25/100 | HIGH 68/100 | Do nothing |
| 10 | ALGO/USD | 0.09385 | 32.80 | -0.07% | 0.16x | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD ⭐ | 0.03912 | 67.44 | +0.41% | 1.90x | 2316 | STRONG 79/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** FIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
