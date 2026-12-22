# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T06:13:16.078871+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50987526650
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4dd6e4b38a0eee29a1055b6c9d8a9668be0d9452 (atomic ledger/results publication)
**Ledger generation:** 4979 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.72965 | 60.898 | 61.457 | +3.57% | +0.12% | 0.88x | 14.1 | 2026-12-22T06:13:08.039007+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.14936 | 54.144 | 57.272 | +1.14% | -0.97% | 1.17x | 11.4 | 2026-12-22T06:13:08.039007+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 3 | BCH/USD | 178.85 | 46.422 | 45.409 | +1.36% | -0.60% | 1.40x | 3.4 | 2026-12-22T06:13:08.039007+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 4 | CAP/USD | 0.096526 | 46.282 | 36.089 | +1.07% | +0.51% | 1.77x | 6.0 | 2026-12-22T06:13:08.039007+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |
| 5 | GRASS/USD | 0.303 | 44.103 | 47.991 | +3.24% | -2.36% | 1.79x | 13.2 | 2026-12-22T06:13:08.039007+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | WLD/USD | 0.2399 | 42.990 | 33.878 | +0.33% | -0.58% | 2.20x | 8.3 | 2026-12-22T06:13:08.039007+00:00 | Not calibrated | MODERATE 51/100 | HIGH 66/100 | Watch | WATCH |
| 7 | CC/USD | 0.08201 | 41.084 | 47.704 | +2.18% | +0.21% | 0.23x | 7.3 | 2026-12-22T06:13:08.039007+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | DCR/USD | 7.415 | 32.535 | 39.372 | +1.58% | -0.16% | 0.40x | 6.7 | 2026-12-22T06:13:08.039007+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | SYRUP/USD | 0.06166 | 27.310 | 35.637 | +1.78% | -0.47% | 0.40x | 16.2 | 2026-12-22T06:13:08.039007+00:00 | Not calibrated | WEAK 14/100 | EXTREME 94/100 | Do nothing | WATCH |
| 10 | FET/USD | 0.0795 | 15.904 | 27.062 | +0.63% | -0.63% | 0.20x | 25.2 | 2026-12-22T06:13:08.039007+00:00 | Not calibrated | WEAK 3/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 61.457 | 0.72965 | +0.12% | 0.88x |
| 2 | ONDO/USD | 57.272 | 0.14936 | -0.97% | 1.17x |
| 3 | GRASS/USD | 47.991 | 0.303 | -2.36% | 1.79x |
| 4 | CC/USD | 47.704 | 0.08201 | +0.21% | 0.23x |
| 5 | BCH/USD | 45.409 | 178.85 | -0.60% | 1.40x |
| 6 | DCR/USD | 39.372 | 7.415 | -0.16% | 0.40x |
| 7 | CAP/USD | 36.089 | 0.096526 | +0.51% | 1.77x |
| 8 | SYRUP/USD | 35.637 | 0.06166 | -0.47% | 0.40x |
| 9 | WLD/USD | 33.878 | 0.2399 | -0.58% | 2.20x |
| 10 | FET/USD | 27.062 | 0.0795 | -0.63% | 0.20x |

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

- Persisted scans: 4979; predictions: 48446; observations: 3008430.
- Matured sampled outcomes across 1/6/24/48h: 142171; gap abstentions: 48642. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 995 (sampled only; not a success-rate estimate).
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

**Writer:** 50987526650 · **Generation:** 4979 · **Legacy run:** 50987526650
**Main quote time:** 2026-12-22T06:13:16.078871+00:00 · **Legacy report time:** 2026-12-22T06:14:04.163306+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.72965 | 60.90 | +0.12% | 0.88x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 2 | ONDO/USD | 0.14936 | 54.14 | -0.97% | 1.17x | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing |
| 3 | BCH/USD | 178.85 | 46.42 | -0.60% | 1.40x | WEAK 43/100 | HIGH 61/100 | Watch |
| 4 | CAP/USD ⭐ | 0.096526 | 46.28 | +0.51% | 1.77x | STRONG 78/100 | HIGH 67/100 | Consider small entry |
| 5 | GRASS/USD | 0.303 | 44.10 | -2.36% | 1.79x | WEAK 37/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | WLD/USD | 0.2399 | 42.99 | -0.58% | 2.20x | MODERATE 51/100 | HIGH 66/100 | Watch |
| 7 | CC/USD | 0.08201 | 41.08 | +0.21% | 0.23x | MODERATE 51/100 | VERY_HIGH 75/100 | Watch |
| 8 | DCR/USD | 7.415 | 32.53 | -0.16% | 0.40x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | SYRUP/USD | 0.06166 | 27.31 | -0.47% | 0.40x | WEAK 14/100 | EXTREME 94/100 | Do nothing |
| 10 | FET/USD | 0.0795 | 15.90 | -0.63% | 0.20x | WEAK 3/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD | 0.034 | 76.99 | +0.28% | 1.56x | 8206 | MODERATE 68/100 | VERY_HIGH 82/100 | Watch |
| 2 | CAP/USD ⭐ | 0.096734 | 54.25 | +0.51% | 1.77x | 3390 | STRONG 82/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
