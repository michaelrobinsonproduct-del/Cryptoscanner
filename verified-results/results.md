# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T02:05:20.723089+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50567150700
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** abb99e369b642285fc35cb827685ebccb036906d (atomic ledger/results publication)
**Ledger generation:** 4738 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.79 | 63.649 | 71.994 | +4.25% | +0.00% | 0.16x | 8.7 | 2026-12-20T02:05:13.479745+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | RIVER/USD | 1.2488 | 53.127 | 53.060 | +4.28% | +0.35% | 0.83x | 20.9 | 2026-12-20T02:05:13.479745+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1588 | 48.799 | 47.948 | +3.25% | -0.81% | 1.49x | 12.6 | 2026-12-20T02:05:13.479745+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | DCR/USD | 7.662 | 32.267 | 34.059 | +0.68% | -0.17% | 0.91x | 3.9 | 2026-12-20T02:05:13.479745+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | GALA/USD | 0.001002 | 18.833 | 25.006 | +2.04% | +0.00% | 0.38x | 40.1 | 2026-12-20T02:05:13.479745+00:00 | Not calibrated | WEAK 14/100 | EXTREME 100/100 | Do nothing | WATCH |
| 6 | USELESS/USD | 0.11371 | 16.527 | 26.130 | +0.31% | -0.64% | 0.36x | 22.0 | 2026-12-20T02:05:13.479745+00:00 | Not calibrated | WEAK 3/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 71.994 | 29.79 | +0.00% | 0.16x |
| 2 | RIVER/USD | 53.060 | 1.2488 | +0.35% | 0.83x |
| 3 | PONS/USD | 47.948 | 0.1588 | -0.81% | 1.49x |
| 4 | DCR/USD | 34.059 | 7.662 | -0.17% | 0.91x |
| 5 | USELESS/USD | 26.130 | 0.11371 | -0.64% | 0.36x |
| 6 | GALA/USD | 25.006 | 0.001002 | +0.00% | 0.38x |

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

- Persisted scans: 4738; predictions: 46679; observations: 2862987.
- Matured sampled outcomes across 1/6/24/48h: 137634; gap abstentions: 45194. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50567150700 · **Generation:** 4738 · **Legacy run:** 50567150700
**Main quote time:** 2026-12-20T02:05:20.723089+00:00 · **Legacy report time:** 2026-12-20T02:05:55.766682+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 29.79 | 63.65 | +0.00% | 0.16x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 2 | RIVER/USD | 1.2488 | 53.13 | +0.35% | 0.83x | MODERATE 47/100 | VERY_HIGH 79/100 | Watch |
| 3 | PONS/USD | 0.1588 | 48.80 | -0.81% | 1.49x | WEAK 39/100 | VERY_HIGH 79/100 | Watch |
| 4 | DCR/USD | 7.662 | 32.27 | -0.17% | 0.91x | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | GALA/USD | 0.001002 | 18.83 | +0.00% | 0.38x | WEAK 14/100 | EXTREME 100/100 | Do nothing |
| 6 | USELESS/USD | 0.11371 | 16.53 | -0.64% | 0.36x | WEAK 3/100 | EXTREME 93/100 | Do nothing |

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
