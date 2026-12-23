# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T20:22:01.773372+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51428689418
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7ac5a31ba35270476e63a8951dd43ef2c884469f (atomic ledger/results publication)
**Ledger generation:** 5191 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.451 | 114.570 | 93.132 | +6.39% | +1.29% | 2.63x | 9.6 | 2026-12-23T20:21:55.650722+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.002806 | 102.938 | 85.443 | +6.81% | +0.50% | 2.50x | 3.6 | 2026-12-23T20:21:55.650722+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ENA/USD | 0.1263 | 78.274 | 67.190 | +3.87% | -0.78% | 4.92x | 15.8 | 2026-12-23T20:21:55.650722+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |
| 4 | ONDO/USD | 0.16149 | 61.291 | 57.324 | +2.98% | -1.02% | 1.90x | 11.2 | 2026-12-23T20:21:55.650722+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 5 | VIRTUAL/USD | 0.3058 | 56.360 | 50.952 | +3.42% | -0.29% | 1.69x | 9.8 | 2026-12-23T20:21:55.650722+00:00 | Not calibrated | MODERATE 48/100 | HIGH 66/100 | Watch | WATCH |
| 6 | PLUME/USD | 0.00802 | 54.129 | 37.251 | +2.69% | +0.38% | 3.42x | 25.0 | 2026-12-23T20:21:55.650722+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | XPL/USD | 0.0244 | 48.937 | 34.961 | +0.83% | -0.20% | 2.98x | 4.1 | 2026-12-23T20:21:55.650722+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | WLD/USD | 0.2536 | 40.750 | 45.648 | +1.81% | -0.59% | 0.80x | 7.9 | 2026-12-23T20:21:55.650722+00:00 | Not calibrated | WEAK 25/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | XTEN/USD | 0.1699 | 40.089 | 25.384 | +1.74% | -0.06% | 8.68x | 35.4 | 2026-12-23T20:21:55.650722+00:00 | Not calibrated | WEAK 35/100 | EXTREME 85/100 | Do nothing | WATCH |
| 10 | KAS/USD | 0.02274 | 33.212 | 35.056 | +2.02% | -0.96% | 1.29x | 26.4 | 2026-12-23T20:21:55.650722+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 78/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 93.132 | 31.451 | +1.29% | 2.63x |
| 2 | PUMP/USD | 85.443 | 0.002806 | +0.50% | 2.50x |
| 3 | ENA/USD | 67.190 | 0.1263 | -0.78% | 4.92x |
| 4 | ONDO/USD | 57.324 | 0.16149 | -1.02% | 1.90x |
| 5 | VIRTUAL/USD | 50.952 | 0.3058 | -0.29% | 1.69x |
| 6 | WLD/USD | 45.648 | 0.2536 | -0.59% | 0.80x |
| 7 | PLUME/USD | 37.251 | 0.00802 | +0.38% | 3.42x |
| 8 | KAS/USD | 35.056 | 0.02274 | -0.96% | 1.29x |
| 9 | XPL/USD | 34.961 | 0.0244 | -0.20% | 2.98x |
| 10 | XTEN/USD | 25.384 | 0.1699 | -0.06% | 8.68x |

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

- Persisted scans: 5191; predictions: 50151; observations: 3135043.
- Matured sampled outcomes across 1/6/24/48h: 147901; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1072 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51428689418 · **Generation:** 5191 · **Legacy run:** 51428689418
**Main quote time:** 2026-12-23T20:22:01.773372+00:00 · **Legacy report time:** 2026-12-23T20:22:53.061386+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 31.451 | 114.57 | +1.29% | 2.63x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.002806 | 102.94 | +0.50% | 2.50x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ENA/USD | 0.1263 | 78.27 | -0.78% | 4.92x | MODERATE 64/100 | HIGH 67/100 | Watch |
| 4 | ONDO/USD | 0.16149 | 61.29 | -1.02% | 1.90x | MODERATE 46/100 | VERY_HIGH 71/100 | Watch |
| 5 | VIRTUAL/USD | 0.3058 | 56.36 | -0.29% | 1.69x | MODERATE 48/100 | HIGH 66/100 | Watch |
| 6 | PLUME/USD | 0.00802 | 54.13 | +0.38% | 3.42x | STRONG 72/100 | VERY_HIGH 79/100 | Watch |
| 7 | XPL/USD | 0.0244 | 48.94 | -0.20% | 2.98x | MODERATE 54/100 | VERY_HIGH 73/100 | Watch |
| 8 | WLD/USD | 0.2536 | 40.75 | -0.59% | 0.80x | WEAK 25/100 | HIGH 68/100 | Do nothing |
| 9 | XTEN/USD | 0.1699 | 40.09 | -0.06% | 8.68x | WEAK 35/100 | EXTREME 85/100 | Do nothing |
| 10 | KAS/USD | 0.02274 | 33.21 | -0.96% | 1.29x | WEAK 17/100 | VERY_HIGH 78/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 31.381 | 94.26 | +1.29% | 2.63x | 9492 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.002796 | 85.54 | +0.50% | 2.50x | 6289 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** VVV/USD, PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
