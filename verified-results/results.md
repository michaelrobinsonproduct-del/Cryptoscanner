# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T07:18:29.871402+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50594863069
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 71810c0f4246622fab166d1311eefb1c3cda3465 (atomic ledger/results publication)
**Ledger generation:** 4759 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.04825 | 84.753 | 80.260 | +8.48% | +0.90% | 1.00x | 12.4 | 2026-12-20T07:18:23.683060+00:00 | Not calibrated | MODERATE 67/100 | HIGH 68/100 | Watch | WATCH |
| 2 | VVV/USD | 29.48 | 67.954 | 66.507 | +3.17% | -0.74% | 1.51x | 7.1 | 2026-12-20T07:18:23.683060+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 3 | RIVER/USD | 1.2686 | 63.294 | 64.427 | +5.93% | -3.23% | 2.78x | 19.7 | 2026-12-20T07:18:23.683060+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | EIGEN/USD | 0.0871 | 60.711 | 36.441 | +3.08% | +1.85% | 3.66x | 34.4 | 2026-12-20T07:18:23.683060+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1588 | 45.187 | 47.791 | +3.25% | -0.44% | 0.96x | 12.6 | 2026-12-20T07:18:23.683060+00:00 | Not calibrated | WEAK 23/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | PROS/USD | 0.6079 | 39.510 | 37.191 | +1.25% | +0.65% | 0.91x | 6.6 | 2026-12-20T07:18:23.683060+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.10536 | 39.268 | 40.232 | +0.84% | +0.32% | 0.74x | 10.4 | 2026-12-20T07:18:23.683060+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | USELESS/USD | 0.11601 | 35.037 | 37.104 | +2.34% | -0.56% | 1.07x | 28.5 | 2026-12-20T07:18:23.683060+00:00 | Not calibrated | WEAK 18/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 80.260 | 0.04825 | +0.90% | 1.00x |
| 2 | VVV/USD | 66.507 | 29.48 | -0.74% | 1.51x |
| 3 | RIVER/USD | 64.427 | 1.2686 | -3.23% | 2.78x |
| 4 | PONS/USD | 47.791 | 0.1588 | -0.44% | 0.96x |
| 5 | ALGO/USD | 40.232 | 0.10536 | +0.32% | 0.74x |
| 6 | PROS/USD | 37.191 | 0.6079 | +0.65% | 0.91x |
| 7 | USELESS/USD | 37.104 | 0.11601 | -0.56% | 1.07x |
| 8 | EIGEN/USD | 36.441 | 0.0871 | +1.85% | 3.66x |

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

- Persisted scans: 4759; predictions: 46798; observations: 2875629.
- Matured sampled outcomes across 1/6/24/48h: 138271; gap abstentions: 45455. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50594863069 · **Generation:** 4759 · **Legacy run:** 50594863069
**Main quote time:** 2026-12-20T07:18:29.871402+00:00 · **Legacy report time:** 2026-12-20T07:19:01.906605+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.04825 | 84.75 | +0.90% | 1.00x | MODERATE 67/100 | HIGH 68/100 | Watch |
| 2 | VVV/USD | 29.48 | 67.95 | -0.74% | 1.51x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 3 | RIVER/USD | 1.2686 | 63.29 | -3.23% | 2.78x | MODERATE 57/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | EIGEN/USD | 0.0871 | 60.71 | +1.85% | 3.66x | STRONG 75/100 | VERY_HIGH 72/100 | Watch |
| 5 | PONS/USD | 0.1588 | 45.19 | -0.44% | 0.96x | WEAK 23/100 | EXTREME 86/100 | Do nothing |
| 6 | PROS/USD | 0.6079 | 39.51 | +0.65% | 0.91x | MODERATE 50/100 | HIGH 67/100 | Watch |
| 7 | ALGO/USD | 0.10536 | 39.27 | +0.32% | 0.74x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 8 | USELESS/USD | 0.11601 | 35.04 | -0.56% | 1.07x | WEAK 18/100 | EXTREME 85/100 | Do nothing |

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
