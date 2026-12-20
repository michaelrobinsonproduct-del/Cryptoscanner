# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T22:38:30.793548+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50688745546
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0257e807c669e8d47c8d5c89d001491afaba1410 (atomic ledger/results publication)
**Ledger generation:** 4824 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.165 | 91.728 | 95.027 | +9.06% | -0.50% | 0.92x | 9.9 | 2026-12-20T22:38:26.356587+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 3.823 | 67.298 | 72.552 | +6.33% | -0.43% | 0.69x | 11.8 | 2026-12-20T22:38:26.356587+00:00 | Not calibrated | WEAK 34/100 | EXTREME 87/100 | Do nothing | WATCH |
| 3 | PROS/USD | 0.659 | 65.969 | 71.766 | +9.76% | -0.72% | 0.78x | 12.1 | 2026-12-20T22:38:26.356587+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 4 | APR/USD | 0.02265 | 63.425 | 69.623 | +7.19% | -1.22% | 0.99x | 13.3 | 2026-12-20T22:38:26.356587+00:00 | Not calibrated | WEAK 32/100 | EXTREME 90/100 | Do nothing | WATCH |
| 5 | NIGHT/USD | 0.04048 | 61.389 | 67.974 | +3.77% | -0.73% | 0.71x | 2.5 | 2026-12-20T22:38:26.356587+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.10523 | 36.477 | 56.704 | +0.72% | -2.63% | 0.29x | 6.6 | 2026-12-20T22:38:26.356587+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.027 | 31.165 | -0.50% | 0.92x |
| 2 | PIEVERSE/USD | 72.552 | 3.823 | -0.43% | 0.69x |
| 3 | PROS/USD | 71.766 | 0.659 | -0.72% | 0.78x |
| 4 | APR/USD | 69.623 | 0.02265 | -1.22% | 0.99x |
| 5 | NIGHT/USD | 67.974 | 0.04048 | -0.73% | 0.71x |
| 6 | ALGO/USD | 56.704 | 0.10523 | -2.63% | 0.29x |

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

- Persisted scans: 4824; predictions: 47467; observations: 2914819.
- Matured sampled outcomes across 1/6/24/48h: 140292; gap abstentions: 46062. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50688745546 · **Generation:** 4824 · **Legacy run:** 50688745546
**Main quote time:** 2026-12-20T22:38:30.793548+00:00 · **Legacy report time:** 2026-12-20T22:39:14.512311+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 31.165 | 91.73 | -0.50% | 0.92x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 2 | PIEVERSE/USD | 3.823 | 67.30 | -0.43% | 0.69x | WEAK 34/100 | EXTREME 87/100 | Do nothing |
| 3 | PROS/USD | 0.659 | 65.97 | -0.72% | 0.78x | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing |
| 4 | APR/USD | 0.02265 | 63.43 | -1.22% | 0.99x | WEAK 32/100 | EXTREME 90/100 | Do nothing |
| 5 | NIGHT/USD | 0.04048 | 61.39 | -0.73% | 0.71x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 6 | ALGO/USD | 0.10523 | 36.48 | -2.63% | 0.29x | WEAK 23/100 | VERY_HIGH 80/100 | Do nothing |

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
