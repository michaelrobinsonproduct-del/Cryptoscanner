# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T08:46:55.088337+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50602995451
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3558abbaef9f40c6cff12e055f23eeaba7aa9119 (atomic ledger/results publication)
**Ledger generation:** 4766 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 1.307 | 74.629 | 58.594 | +9.13% | +0.21% | 2.80x | 38.3 | 2026-12-20T08:46:49.304130+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | VVV/USD | 29.546 | 62.767 | 67.052 | +3.40% | +0.07% | 0.54x | 8.5 | 2026-12-20T08:46:49.304130+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | PROS/USD | 0.6203 | 53.414 | 48.562 | +3.31% | +1.42% | 0.78x | 12.9 | 2026-12-20T08:46:49.304130+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.4963 | 50.454 | 45.103 | +2.31% | +1.07% | 1.00x | 14.7 | 2026-12-20T08:46:49.304130+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.10741 | 49.781 | 54.229 | +2.80% | -0.48% | 0.80x | 13.0 | 2026-12-20T08:46:49.304130+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | ARB/USD | 0.1124 | 46.646 | 43.795 | +1.90% | -0.80% | 1.68x | 8.9 | 2026-12-20T08:46:49.304130+00:00 | Not calibrated | WEAK 43/100 | HIGH 66/100 | Watch | WATCH |
| 7 | PONS/USD | 0.1585 | 40.997 | 46.199 | +3.06% | -0.25% | 0.61x | 12.7 | 2026-12-20T08:46:49.304130+00:00 | Not calibrated | WEAK 20/100 | EXTREME 94/100 | Do nothing | WATCH |
| 8 | PIEVERSE/USD | 3.6577 | 40.807 | 38.991 | +1.73% | +1.34% | 0.51x | 14.2 | 2026-12-20T08:46:49.304130+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.03937 | 38.459 | 44.508 | +0.92% | -0.08% | 0.43x | 2.5 | 2026-12-20T08:46:49.304130+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | EIGEN/USD | 0.0864 | 22.149 | 36.359 | +2.25% | -2.04% | 0.60x | 23.1 | 2026-12-20T08:46:49.304130+00:00 | Not calibrated | WEAK 6/100 | EXTREME 97/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 67.052 | 29.546 | +0.07% | 0.54x |
| 2 | RIVER/USD | 58.594 | 1.307 | +0.21% | 2.80x |
| 3 | ALGO/USD | 54.229 | 0.10741 | -0.48% | 0.80x |
| 4 | PROS/USD | 48.562 | 0.6203 | +1.42% | 0.78x |
| 5 | PONS/USD | 46.199 | 0.1585 | -0.25% | 0.61x |
| 6 | PEARL/USD | 45.103 | 1.4963 | +1.07% | 1.00x |
| 7 | NIGHT/USD | 44.508 | 0.03937 | -0.08% | 0.43x |
| 8 | ARB/USD | 43.795 | 0.1124 | -0.80% | 1.68x |
| 9 | PIEVERSE/USD | 38.991 | 3.6577 | +1.34% | 0.51x |
| 10 | EIGEN/USD | 36.359 | 0.0864 | -2.04% | 0.60x |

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

- Persisted scans: 4766; predictions: 46860; observations: 2879844.
- Matured sampled outcomes across 1/6/24/48h: 138429; gap abstentions: 45539. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50602995451 · **Generation:** 4766 · **Legacy run:** 50602995451
**Main quote time:** 2026-12-20T08:46:55.088337+00:00 · **Legacy report time:** 2026-12-20T08:47:29.568880+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.307 | 74.63 | +0.21% | 2.80x | STRONG 87/100 | VERY_HIGH 72/100 | Watch |
| 2 | VVV/USD | 29.546 | 62.77 | +0.07% | 0.54x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 3 | PROS/USD | 0.6203 | 53.41 | +1.42% | 0.78x | MODERATE 52/100 | VERY_HIGH 73/100 | Watch |
| 4 | PEARL/USD | 1.4963 | 50.45 | +1.07% | 1.00x | MODERATE 50/100 | VERY_HIGH 73/100 | Watch |
| 5 | ALGO/USD | 0.10741 | 49.78 | -0.48% | 0.80x | WEAK 25/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | ARB/USD | 0.1124 | 46.65 | -0.80% | 1.68x | WEAK 43/100 | HIGH 66/100 | Watch |
| 7 | PONS/USD | 0.1585 | 41.00 | -0.25% | 0.61x | WEAK 20/100 | EXTREME 94/100 | Do nothing |
| 8 | PIEVERSE/USD | 3.6577 | 40.81 | +1.34% | 0.51x | MODERATE 45/100 | VERY_HIGH 81/100 | Watch |
| 9 | NIGHT/USD | 0.03937 | 38.46 | -0.08% | 0.43x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | EIGEN/USD | 0.0864 | 22.15 | -2.04% | 0.60x | WEAK 6/100 | EXTREME 97/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.3077 | 79.47 | +0.21% | 2.80x | 3083 | STRONG 95/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** RIVER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
