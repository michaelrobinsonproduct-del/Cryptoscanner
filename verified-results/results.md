# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T04:17:31.160533+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50579270819
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e5fbe81595cfb47484d4982afd7ef13df6a7ffdb (atomic ledger/results publication)
**Ledger generation:** 4747 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.752 | 88.925 | 73.114 | +4.12% | +0.16% | 5.90x | 8.1 | 2026-12-20T04:17:27.355103+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 2 | STRK/USD | 0.04584 | 60.246 | 53.011 | +3.06% | -0.31% | 1.88x | 15.3 | 2026-12-20T04:17:27.355103+00:00 | Not calibrated | MODERATE 45/100 | HIGH 67/100 | Watch | WATCH |
| 3 | PEARL/USD | 1.4978 | 48.999 | 51.140 | +2.41% | -0.32% | 0.95x | 4.0 | 2026-12-20T04:17:27.355103+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 4 | ARB/USD | 0.1135 | 36.257 | 45.730 | +2.90% | -0.79% | 0.45x | 17.7 | 2026-12-20T04:17:27.355103+00:00 | Not calibrated | WEAK 18/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | RIVER/USD | 1.2174 | 27.357 | 28.924 | +1.65% | -1.40% | 1.54x | 30.4 | 2026-12-20T04:17:27.355103+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | PONS/USD | 0.1543 | 25.008 | 30.359 | +0.33% | -0.26% | 0.59x | 6.5 | 2026-12-20T04:17:27.355103+00:00 | Not calibrated | WEAK 18/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 73.114 | 29.752 | +0.16% | 5.90x |
| 2 | STRK/USD | 53.011 | 0.04584 | -0.31% | 1.88x |
| 3 | PEARL/USD | 51.140 | 1.4978 | -0.32% | 0.95x |
| 4 | ARB/USD | 45.730 | 0.1135 | -0.79% | 0.45x |
| 5 | PONS/USD | 30.359 | 0.1543 | -0.26% | 0.59x |
| 6 | RIVER/USD | 28.924 | 1.2174 | -1.40% | 1.54x |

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

- Persisted scans: 4747; predictions: 46721; observations: 2868405.
- Matured sampled outcomes across 1/6/24/48h: 137918; gap abstentions: 45313. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50579270819 · **Generation:** 4747 · **Legacy run:** 50579270819
**Main quote time:** 2026-12-20T04:17:31.160533+00:00 · **Legacy report time:** 2026-12-20T04:18:10.438884+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 29.752 | 88.92 | +0.16% | 5.90x | STRONG 99/100 | HIGH 55/100 | Watch |
| 2 | STRK/USD | 0.04584 | 60.25 | -0.31% | 1.88x | MODERATE 45/100 | HIGH 67/100 | Watch |
| 3 | PEARL/USD | 1.4978 | 49.00 | -0.32% | 0.95x | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing |
| 4 | ARB/USD | 0.1135 | 36.26 | -0.79% | 0.45x | WEAK 18/100 | EXTREME 87/100 | Do nothing |
| 5 | RIVER/USD | 1.2174 | 27.36 | -1.40% | 1.54x | WEAK 24/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | PONS/USD | 0.1543 | 25.01 | -0.26% | 0.59x | WEAK 18/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 29.752 | 89.47 | +0.16% | 5.90x | 7857 | STRONG 95/100 | HIGH 61/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
