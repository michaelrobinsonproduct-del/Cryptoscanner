# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T00:34:41.341152+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50700637722
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 19a8b49d2774d66298fc40cd3c10c0d3d246adb7 (atomic ledger/results publication)
**Ledger generation:** 4829 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10815 | 79.075 | 62.623 | +1.75% | +0.29% | 47.88x | 9.3 | 2026-12-21T00:34:36.374514+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.0545 | 57.090 | 47.842 | +1.23% | +1.16% | 1.35x | 23.9 | 2026-12-21T00:34:36.374514+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1542 | 40.340 | 33.314 | +0.65% | -0.39% | 1.90x | 6.5 | 2026-12-21T00:34:36.374514+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 4 | RIVER/USD | 1.1713 | 29.215 | 31.609 | +0.61% | +0.55% | 0.49x | 10.3 | 2026-12-21T00:34:36.374514+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 3.7829 | 27.213 | 30.614 | +0.40% | +0.09% | 0.62x | 12.4 | 2026-12-21T00:34:36.374514+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 62.623 | 0.10815 | +0.29% | 47.88x |
| 2 | STRK/USD | 47.842 | 0.0545 | +1.16% | 1.35x |
| 3 | PONS/USD | 33.314 | 0.1542 | -0.39% | 1.90x |
| 4 | RIVER/USD | 31.609 | 1.1713 | +0.55% | 0.49x |
| 5 | PIEVERSE/USD | 30.614 | 3.7829 | +0.09% | 0.62x |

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

- Persisted scans: 4829; predictions: 47495; observations: 2917839.
- Matured sampled outcomes across 1/6/24/48h: 140562; gap abstentions: 46136. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50700637722 · **Generation:** 4829 · **Legacy run:** 50700637722
**Main quote time:** 2026-12-21T00:34:41.341152+00:00 · **Legacy report time:** 2026-12-21T00:35:14.458620+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10815 | 79.08 | +0.29% | 47.88x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.0545 | 57.09 | +1.16% | 1.35x | STRONG 74/100 | HIGH 67/100 | Watch |
| 3 | PONS/USD | 0.1542 | 40.34 | -0.39% | 1.90x | WEAK 40/100 | HIGH 66/100 | Watch |
| 4 | RIVER/USD | 1.1713 | 29.22 | +0.55% | 0.49x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |
| 5 | PIEVERSE/USD | 3.7829 | 27.21 | +0.09% | 0.62x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10814 | 63.56 | +1.59% | 1.23x | 12205 | STRONG 77/100 | HIGH 62/100 | Watch |
| 2 | STRK/USD ⭐ | 0.05428 | 54.88 | +0.80% | 3.92x | 9092 | STRONG 82/100 | HIGH 67/100 | Consider small entry |
| 3 | AUD/USD | 0.64725 | 41.31 | +0.07% | 1.17x | 4699 | MODERATE 46/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ALGO/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
