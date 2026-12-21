# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T06:58:47.938035+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50746055664
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2767103c3a445cc096666e9f4be296bae6f80313 (atomic ledger/results publication)
**Ledger generation:** 4856 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | INJ/USD | 5.011 | 54.257 | 48.698 | +2.27% | -0.40% | 1.75x | 6.0 | 2026-12-21T06:58:42.641596+00:00 | Not calibrated | MODERATE 47/100 | HIGH 66/100 | Watch | WATCH |
| 2 | TAO/USD | 170.1848 | 50.963 | 51.857 | +0.51% | -0.19% | 1.01x | 7.3 | 2026-12-21T06:58:42.641596+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 3 | UNI/USD | 4.4495 | 38.646 | 44.417 | +0.95% | -0.20% | 0.52x | 3.4 | 2026-12-21T06:58:42.641596+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | PIEVERSE/USD | 3.8172 | 31.330 | 36.001 | +1.31% | +0.63% | 0.22x | 13.1 | 2026-12-21T06:58:42.641596+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | DCR/USD | 7.468 | 28.213 | 26.363 | +0.34% | -0.16% | 1.27x | 13.4 | 2026-12-21T06:58:42.641596+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 6 | SKY/USD | 0.04492 | 28.187 | 34.378 | +0.76% | -0.27% | 0.51x | 4.4 | 2026-12-21T06:58:42.641596+00:00 | Not calibrated | WEAK 19/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 51.857 | 170.1848 | -0.19% | 1.01x |
| 2 | INJ/USD | 48.698 | 5.011 | -0.40% | 1.75x |
| 3 | UNI/USD | 44.417 | 4.4495 | -0.20% | 0.52x |
| 4 | PIEVERSE/USD | 36.001 | 3.8172 | +0.63% | 0.22x |
| 5 | SKY/USD | 34.378 | 0.04492 | -0.27% | 0.51x |
| 6 | DCR/USD | 26.363 | 7.468 | -0.16% | 1.27x |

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

- Persisted scans: 4856; predictions: 47640; observations: 2934145.
- Matured sampled outcomes across 1/6/24/48h: 140667; gap abstentions: 46887. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50746055664 · **Generation:** 4856 · **Legacy run:** 50746055664
**Main quote time:** 2026-12-21T06:58:47.938035+00:00 · **Legacy report time:** 2026-12-21T06:59:31.236508+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD | 5.011 | 54.26 | -0.40% | 1.75x | MODERATE 47/100 | HIGH 66/100 | Watch |
| 2 | TAO/USD | 170.1848 | 50.96 | -0.19% | 1.01x | WEAK 35/100 | HIGH 68/100 | Watch |
| 3 | UNI/USD | 4.4495 | 38.65 | -0.20% | 0.52x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | PIEVERSE/USD | 3.8172 | 31.33 | +0.63% | 0.22x | WEAK 41/100 | VERY_HIGH 81/100 | Watch |
| 5 | DCR/USD | 7.468 | 28.21 | -0.16% | 1.27x | WEAK 19/100 | VERY_HIGH 79/100 | Do nothing |
| 6 | SKY/USD | 0.04492 | 28.19 | -0.27% | 0.51x | WEAK 19/100 | EXTREME 88/100 | Do nothing |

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
