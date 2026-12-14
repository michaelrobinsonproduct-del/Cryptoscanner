# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T21:47:55.231878+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49400478521
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 42d86b26fdfbed670f298ffd34fb82e274d6ca6f (atomic ledger/results publication)
**Ledger generation:** 4163 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.04131 | 89.426 | 77.797 | +7.55% | +2.09% | 1.12x | 19.4 | 2026-12-14T21:47:49.789389+00:00 | Not calibrated | STRONG 75/100 | HIGH 68/100 | Watch | WATCH |
| 2 | MON/USD | 0.00737 | 76.402 | 79.056 | +9.02% | +0.14% | 0.67x | 13.6 | 2026-12-14T21:47:49.789389+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | SAPIEN/USD | 0.03832 | 75.270 | 71.917 | +6.53% | +0.42% | 1.13x | 10.4 | 2026-12-14T21:47:49.789389+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | FIGHT/USD | 0.04001 | 68.284 | 64.350 | +5.79% | +0.94% | 0.92x | 20.0 | 2026-12-14T21:47:49.789389+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | HYPE/USD | 61.8 | 50.780 | 58.178 | +0.57% | -0.21% | 0.37x | 1.6 | 2026-12-14T21:47:49.789389+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | CC/USD | 0.07156 | 46.615 | 46.148 | +2.04% | +0.54% | 0.78x | 7.0 | 2026-12-14T21:47:49.789389+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |
| 7 | TRX/USD | 0.277899 | 39.073 | 41.242 | +0.62% | -0.01% | 0.79x | 1.5 | 2026-12-14T21:47:49.789389+00:00 | Not calibrated | WEAK 25/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 79.056 | 0.00737 | +0.14% | 0.67x |
| 2 | STRK/USD | 77.797 | 0.04131 | +2.09% | 1.12x |
| 3 | SAPIEN/USD | 71.917 | 0.03832 | +0.42% | 1.13x |
| 4 | FIGHT/USD | 64.350 | 0.04001 | +0.94% | 0.92x |
| 5 | HYPE/USD | 58.178 | 61.8 | -0.21% | 0.37x |
| 6 | CC/USD | 46.148 | 0.07156 | +0.54% | 0.78x |
| 7 | TRX/USD | 41.242 | 0.277899 | -0.01% | 0.79x |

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

- Persisted scans: 4163; predictions: 40054; observations: 2518472.
- Matured sampled outcomes across 1/6/24/48h: 119256; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49400478521 · **Generation:** 4163 · **Legacy run:** 49400478521
**Main quote time:** 2026-12-14T21:47:55.231878+00:00 · **Legacy report time:** 2026-12-14T21:48:23.857568+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04131 | 89.43 | +2.09% | 1.12x | STRONG 85/100 | HIGH 68/100 | Watch |
| 2 | MON/USD | 0.00737 | 76.40 | +0.14% | 0.67x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 3 | SAPIEN/USD ⭐ | 0.03832 | 75.27 | +0.42% | 1.13x | STRONG 78/100 | VERY_HIGH 73/100 | Watch |
| 4 | FIGHT/USD | 0.04001 | 68.28 | +0.94% | 0.92x | MODERATE 54/100 | VERY_HIGH 79/100 | Watch |
| 5 | HYPE/USD | 61.8 | 50.78 | -0.21% | 0.37x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | CC/USD | 0.07156 | 46.61 | +0.54% | 0.78x | MODERATE 53/100 | HIGH 67/100 | Watch |
| 7 | TRX/USD | 0.277899 | 39.07 | -0.01% | 0.79x | WEAK 25/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04124 | 84.23 | +2.09% | 1.12x | 6257 | STRONG 82/100 | HIGH 68/100 | Watch |
| 2 | SAPIEN/USD ⭐ | 0.03832 | 73.04 | +0.42% | 1.13x | 4980 | STRONG 77/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** STRK/USD, SAPIEN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
