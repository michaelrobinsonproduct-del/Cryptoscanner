# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T18:52:50.202336+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50664984998
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5640dc77b7c9c656ac694c1647b3ac67743467f6 (atomic ledger/results publication)
**Ledger generation:** 4808 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.395 | 112.053 | 94.103 | +9.87% | +1.94% | 1.82x | 11.8 | 2026-12-20T18:52:42.325168+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.11597 | 93.165 | 85.582 | +11.00% | +1.53% | 0.99x | 11.2 | 2026-12-20T18:52:42.325168+00:00 | Not calibrated | STRONG 72/100 | HIGH 68/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.0413 | 86.652 | 82.650 | +5.87% | +0.86% | 0.97x | 2.4 | 2026-12-20T18:52:42.325168+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 4 | PROS/USD | 0.6616 | 70.368 | 74.499 | +10.19% | +0.29% | 0.44x | 6.0 | 2026-12-20T18:52:42.325168+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | HYPE/USD | 66.78 | 68.534 | 57.304 | +0.44% | +0.97% | 1.64x | 1.5 | 2026-12-20T18:52:42.325168+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PIEVERSE/USD | 3.9789 | 63.914 | 72.402 | +10.66% | -0.01% | 0.16x | 13.1 | 2026-12-20T18:52:42.325168+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | APR/USD | 0.02283 | 60.690 | 65.233 | +8.05% | -0.22% | 0.66x | 22.0 | 2026-12-20T18:52:42.325168+00:00 | Not calibrated | WEAK 25/100 | EXTREME 100/100 | Do nothing | WATCH |
| 8 | LTC/USD | 44.19 | 59.345 | 58.647 | +0.84% | +0.57% | 0.78x | 4.5 | 2026-12-20T18:52:42.325168+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XMR/USD | 382.72 | 55.431 | 56.374 | +0.63% | +0.12% | 0.85x | 6.0 | 2026-12-20T18:52:42.325168+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 10 | LINK/USD | 7.95379 | 52.636 | 48.905 | +0.66% | +0.59% | 1.08x | 7.4 | 2026-12-20T18:52:42.325168+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 11 | PEARL/USD | 1.5108 | 51.991 | 50.779 | +3.30% | +0.35% | 0.95x | 13.9 | 2026-12-20T18:52:42.325168+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | PONS/USD | 0.1565 | 38.921 | 38.028 | +1.76% | +0.84% | 0.67x | 12.8 | 2026-12-20T18:52:42.325168+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.103 | 31.395 | +1.94% | 1.82x |
| 2 | ALGO/USD | 85.582 | 0.11597 | +1.53% | 0.99x |
| 3 | NIGHT/USD | 82.650 | 0.0413 | +0.86% | 0.97x |
| 4 | PROS/USD | 74.499 | 0.6616 | +0.29% | 0.44x |
| 5 | PIEVERSE/USD | 72.402 | 3.9789 | -0.01% | 0.16x |
| 6 | APR/USD | 65.233 | 0.02283 | -0.22% | 0.66x |
| 7 | LTC/USD | 58.647 | 44.19 | +0.57% | 0.78x |
| 8 | HYPE/USD | 57.304 | 66.78 | +0.97% | 1.64x |
| 9 | XMR/USD | 56.374 | 382.72 | +0.12% | 0.85x |
| 10 | PEARL/USD | 50.779 | 1.5108 | +0.35% | 0.95x |
| 11 | LINK/USD | 48.905 | 7.95379 | +0.59% | 1.08x |
| 12 | PONS/USD | 38.028 | 0.1565 | +0.84% | 0.67x |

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

- Persisted scans: 4808; predictions: 47291; observations: 2905170.
- Matured sampled outcomes across 1/6/24/48h: 139688; gap abstentions: 45966. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50664984998 · **Generation:** 4808 · **Legacy run:** 50664984998
**Main quote time:** 2026-12-20T18:52:50.202336+00:00 · **Legacy report time:** 2026-12-20T18:53:22.819452+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 31.395 | 112.05 | +1.94% | 1.82x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ALGO/USD | 0.11597 | 93.17 | +1.53% | 0.99x | STRONG 72/100 | HIGH 68/100 | Watch |
| 3 | NIGHT/USD | 0.0413 | 86.65 | +0.86% | 0.97x | STRONG 73/100 | HIGH 62/100 | Watch |
| 4 | PROS/USD | 0.6616 | 70.37 | +0.29% | 0.44x | MODERATE 65/100 | VERY_HIGH 75/100 | Watch |
| 5 | HYPE/USD ⭐ | 66.78 | 68.53 | +0.97% | 1.64x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 6 | PIEVERSE/USD | 3.9789 | 63.91 | -0.01% | 0.16x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 7 | APR/USD | 0.02283 | 60.69 | -0.22% | 0.66x | WEAK 25/100 | EXTREME 100/100 | Do nothing |
| 8 | LTC/USD | 44.19 | 59.35 | +0.57% | 0.78x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 9 | XMR/USD | 382.72 | 55.43 | +0.12% | 0.85x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 10 | LINK/USD | 7.95379 | 52.64 | +0.59% | 1.08x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 11 | PEARL/USD | 1.5108 | 51.99 | +0.35% | 0.95x | MODERATE 51/100 | VERY_HIGH 73/100 | Watch |
| 12 | PONS/USD | 0.1565 | 38.92 | +0.84% | 0.67x | WEAK 44/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 31.43 | 94.12 | +1.94% | 1.82x | 13907 | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 2 | GEN/USD | 0.02583 | 83.07 | +8.62% | 1.95x | 2687 | STRONG 72/100 | VERY_HIGH 82/100 | Watch |
| 3 | HYPE/USD ⭐ | 66.82 | 60.42 | +0.97% | 1.64x | 8153 | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD | 60.37 | 54.90 | +0.65% | 1.52x | 27341 | STRONG 72/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
