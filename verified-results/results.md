# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T19:07:24.633815+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49367997615
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bae9d029164f3ae28f25c26d66d915188aa6580f (atomic ledger/results publication)
**Ledger generation:** 4147 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.7692 | 77.918 | 62.593 | +4.98% | +0.07% | 2.89x | 11.7 | 2026-12-14T19:07:17.806730+00:00 | Not calibrated | STRONG 79/100 | HIGH 66/100 | Watch | WATCH |
| 2 | LTC/USD | 40.46 | 76.276 | 59.667 | +1.10% | +0.32% | 8.86x | 2.5 | 2026-12-14T19:07:17.806730+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | STRK/USD | 0.04153 | 65.332 | 71.656 | +8.12% | +0.12% | 0.31x | 28.8 | 2026-12-14T19:07:17.806730+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | BAT/USD | 0.06006 | 64.604 | 59.225 | +5.68% | +0.57% | 1.25x | 25.0 | 2026-12-14T19:07:17.806730+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | ARB/USD | 0.1009 | 55.847 | 41.342 | +2.23% | -0.10% | 14.11x | 19.9 | 2026-12-14T19:07:17.806730+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | HYPE/USD | 61.81 | 53.952 | 58.292 | +0.59% | -0.39% | 0.76x | 1.6 | 2026-12-14T19:07:17.806730+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | TAO/USD | 149.2 | 52.109 | 59.378 | +0.63% | +0.12% | 0.21x | 0.0 | 2026-12-14T19:07:17.806730+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | TRX/USD | 0.277824 | 42.229 | 41.648 | +0.59% | -0.02% | 1.07x | 0.0 | 2026-12-14T19:07:17.806730+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | ENA/USD | 0.101 | 38.573 | 37.712 | +0.30% | -0.59% | 1.38x | 9.9 | 2026-12-14T19:07:17.806730+00:00 | Not calibrated | WEAK 39/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 71.656 | 0.04153 | +0.12% | 0.31x |
| 2 | TRUMP/USD | 62.593 | 0.7692 | +0.07% | 2.89x |
| 3 | LTC/USD | 59.667 | 40.46 | +0.32% | 8.86x |
| 4 | TAO/USD | 59.378 | 149.2 | +0.12% | 0.21x |
| 5 | BAT/USD | 59.225 | 0.06006 | +0.57% | 1.25x |
| 6 | HYPE/USD | 58.292 | 61.81 | -0.39% | 0.76x |
| 7 | TRX/USD | 41.648 | 0.277824 | -0.02% | 1.07x |
| 8 | ARB/USD | 41.342 | 0.1009 | -0.10% | 14.11x |
| 9 | ENA/USD | 37.712 | 0.101 | -0.59% | 1.38x |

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

- Persisted scans: 4147; predictions: 39929; observations: 2508845.
- Matured sampled outcomes across 1/6/24/48h: 118625; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49367997615 · **Generation:** 4147 · **Legacy run:** 49367997615
**Main quote time:** 2026-12-14T19:07:24.633815+00:00 · **Legacy report time:** 2026-12-14T19:07:47.565755+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.7692 | 77.92 | +0.07% | 2.89x | STRONG 89/100 | HIGH 66/100 | Watch |
| 2 | LTC/USD ⭐ | 40.46 | 76.28 | +0.32% | 8.86x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | STRK/USD | 0.04153 | 65.33 | +0.12% | 0.31x | WEAK 43/100 | VERY_HIGH 82/100 | Watch |
| 4 | BAT/USD ⭐ | 0.06006 | 64.60 | +0.57% | 1.25x | MODERATE 67/100 | VERY_HIGH 72/100 | Watch |
| 5 | ARB/USD | 0.1009 | 55.85 | -0.10% | 14.11x | MODERATE 53/100 | VERY_HIGH 72/100 | Watch |
| 6 | HYPE/USD | 61.81 | 53.95 | -0.39% | 0.76x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 7 | TAO/USD | 149.2 | 52.11 | +0.12% | 0.21x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 8 | TRX/USD | 0.277824 | 42.23 | -0.02% | 1.07x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 9 | ENA/USD | 0.101 | 38.57 | -0.59% | 1.38x | WEAK 39/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.7692 | 79.89 | +0.07% | 2.89x | 3334 | STRONG 90/100 | HIGH 66/100 | Watch |
| 2 | BAT/USD ⭐ | 0.06006 | 68.86 | +0.57% | 1.25x | 2037 | STRONG 74/100 | HIGH 66/100 | Watch |
| 3 | LTC/USD ⭐ | 40.47 | 63.50 | +0.32% | 8.86x | 13698 | STRONG 97/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TRUMP/USD, LTC/USD, BAT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
