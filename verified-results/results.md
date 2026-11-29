# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T03:48:46.419888+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46221722778
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 479ecce5816cb3c172fa7f6e6fd0ab7c42d85262 (atomic ledger/results publication)
**Ledger generation:** 2247 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05607 | 94.487 | 99.108 | +6.48% | +0.39% | 0.34x | 1.8 | 2026-11-29T03:48:40.542243+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ZEC/USD | 724.6 | 50.906 | 58.709 | +0.75% | -0.01% | 0.22x | 3.0 | 2026-11-29T03:48:40.542243+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | PUMP/USD | 0.002565 | 50.228 | 35.423 | +1.02% | -0.04% | 2.97x | 7.8 | 2026-11-29T03:48:40.542243+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 4 | LINK/USD | 9.11108 | 49.485 | 45.485 | +0.79% | +0.12% | 1.34x | 3.8 | 2026-11-29T03:48:40.542243+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |
| 5 | FUN/USD | 0.01047 | 47.921 | 51.257 | +3.56% | +0.38% | 0.47x | 9.6 | 2026-11-29T03:48:40.542243+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | ASTER/USD | 0.49567 | 40.785 | 37.425 | +1.07% | -0.09% | 1.38x | 5.0 | 2026-11-29T03:48:40.542243+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 7 | WIF/USD | 0.1357 | 34.212 | 30.026 | +0.30% | +0.52% | 1.16x | 7.4 | 2026-11-29T03:48:40.542243+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | ONDO/USD | 0.28789 | 33.191 | 34.348 | +0.57% | -0.81% | 1.29x | 11.1 | 2026-11-29T03:48:40.542243+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 9 | TRUMP/USD | 0.759 | 31.523 | 31.544 | +0.53% | +0.00% | 1.00x | 26.4 | 2026-11-29T03:48:40.542243+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 10 | SYRUP/USD | 0.06726 | 30.383 | 38.756 | +2.80% | -0.40% | 0.36x | 23.9 | 2026-11-29T03:48:40.542243+00:00 | Not calibrated | WEAK 10/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 99.108 | 0.05607 | +0.39% | 0.34x |
| 2 | ZEC/USD | 58.709 | 724.6 | -0.01% | 0.22x |
| 3 | FUN/USD | 51.257 | 0.01047 | +0.38% | 0.47x |
| 4 | LINK/USD | 45.485 | 9.11108 | +0.12% | 1.34x |
| 5 | SYRUP/USD | 38.756 | 0.06726 | -0.40% | 0.36x |
| 6 | ASTER/USD | 37.425 | 0.49567 | -0.09% | 1.38x |
| 7 | PUMP/USD | 35.423 | 0.002565 | -0.04% | 2.97x |
| 8 | ONDO/USD | 34.348 | 0.28789 | -0.81% | 1.29x |
| 9 | TRUMP/USD | 31.544 | 0.759 | +0.00% | 1.00x |
| 10 | WIF/USD | 30.026 | 0.1357 | +0.52% | 1.16x |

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

- Persisted scans: 2247; predictions: 19753; observations: 1360844.
- Matured sampled outcomes across 1/6/24/48h: 49057; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46221722778 · **Generation:** 2247 · **Legacy run:** 46221722778
**Main quote time:** 2026-11-29T03:48:46.419888+00:00 · **Legacy report time:** 2026-11-29T03:49:31.035657+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05607 | 94.49 | +0.39% | 0.34x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 2 | ZEC/USD | 724.6 | 50.91 | -0.01% | 0.22x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | PUMP/USD | 0.002565 | 50.23 | -0.04% | 2.97x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 4 | LINK/USD ⭐ | 9.11108 | 49.48 | +0.12% | 1.34x | STRONG 70/100 | HIGH 55/100 | Watch |
| 5 | FUN/USD | 0.01047 | 47.92 | +0.38% | 0.47x | MODERATE 54/100 | VERY_HIGH 82/100 | Watch |
| 6 | ASTER/USD | 0.49567 | 40.78 | -0.09% | 1.38x | WEAK 40/100 | HIGH 66/100 | Watch |
| 7 | WIF/USD ⭐ | 0.1357 | 34.21 | +0.52% | 1.16x | MODERATE 62/100 | VERY_HIGH 74/100 | Watch |
| 8 | ONDO/USD | 0.28789 | 33.19 | -0.81% | 1.29x | WEAK 22/100 | VERY_HIGH 72/100 | Do nothing |
| 9 | TRUMP/USD | 0.759 | 31.52 | +0.00% | 1.00x | WEAK 26/100 | VERY_HIGH 74/100 | Do nothing |
| 10 | SYRUP/USD | 0.06726 | 30.38 | -0.40% | 0.36x | WEAK 10/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 9.12142 | 51.81 | +0.12% | 1.34x | 4216 | STRONG 71/100 | HIGH 55/100 | Watch |
| 2 | WIF/USD ⭐ | 0.1357 | 21.33 | +0.52% | 1.16x | 1721 | MODERATE 56/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** LINK/USD, WIF/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
