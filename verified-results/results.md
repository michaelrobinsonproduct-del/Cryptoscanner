# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T14:37:41.487016+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50637619109
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d4f63fba9bc4588e4e5aeea6be9db2f0c5b85f88 (atomic ledger/results publication)
**Ledger generation:** 4790 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.539 | 100.845 | 94.304 | +10.37% | -0.79% | 2.05x | 11.4 | 2026-12-20T14:37:34.083006+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | PONS/USD | 0.1659 | 82.426 | 71.027 | +7.87% | -0.72% | 11.21x | 12.1 | 2026-12-20T14:37:34.083006+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | PIEVERSE/USD | 3.8662 | 73.727 | 70.111 | +7.53% | -0.57% | 1.65x | 17.6 | 2026-12-20T14:37:34.083006+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.0412 | 61.781 | 69.130 | +5.61% | -0.41% | 0.47x | 21.9 | 2026-12-20T14:37:34.083006+00:00 | Not calibrated | WEAK 26/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | ARB/USD | 0.1148 | 60.632 | 58.061 | +4.08% | -0.17% | 1.34x | 17.4 | 2026-12-20T14:37:34.083006+00:00 | Not calibrated | MODERATE 45/100 | HIGH 67/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.4769 | 47.088 | 32.493 | +0.98% | -0.08% | 2.99x | 21.0 | 2026-12-20T14:37:34.083006+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.10716 | 44.122 | 54.654 | +2.57% | -0.71% | 0.30x | 13.1 | 2026-12-20T14:37:34.083006+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | EIGEN/USD | 0.0864 | 32.121 | 37.231 | +2.25% | +0.12% | 0.43x | 23.2 | 2026-12-20T14:37:34.083006+00:00 | Not calibrated | WEAK 26/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | BCH/USD | 185 | 23.303 | 34.499 | +0.71% | -0.49% | 0.13x | 8.7 | 2026-12-20T14:37:34.083006+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.304 | 31.539 | -0.79% | 2.05x |
| 2 | PONS/USD | 71.027 | 0.1659 | -0.72% | 11.21x |
| 3 | PIEVERSE/USD | 70.111 | 3.8662 | -0.57% | 1.65x |
| 4 | NIGHT/USD | 69.130 | 0.0412 | -0.41% | 0.47x |
| 5 | ARB/USD | 58.061 | 0.1148 | -0.17% | 1.34x |
| 6 | ALGO/USD | 54.654 | 0.10716 | -0.71% | 0.30x |
| 7 | EIGEN/USD | 37.231 | 0.0864 | +0.12% | 0.43x |
| 8 | BCH/USD | 34.499 | 185 | -0.49% | 0.13x |
| 9 | PEARL/USD | 32.493 | 1.4769 | -0.08% | 2.99x |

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

- Persisted scans: 4790; predictions: 47118; observations: 2894316.
- Matured sampled outcomes across 1/6/24/48h: 139119; gap abstentions: 45777. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50637619109 · **Generation:** 4790 · **Legacy run:** 50637619109
**Main quote time:** 2026-12-20T14:37:41.487016+00:00 · **Legacy report time:** 2026-12-20T14:38:22.292207+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 31.539 | 100.84 | -0.79% | 2.05x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | PONS/USD | 0.1659 | 82.43 | -0.72% | 11.21x | MODERATE 66/100 | VERY_HIGH 72/100 | Watch |
| 3 | PIEVERSE/USD | 3.8662 | 73.73 | -0.57% | 1.65x | MODERATE 52/100 | VERY_HIGH 72/100 | Watch |
| 4 | NIGHT/USD | 0.0412 | 61.78 | -0.41% | 0.47x | WEAK 26/100 | EXTREME 88/100 | Do nothing |
| 5 | ARB/USD | 0.1148 | 60.63 | -0.17% | 1.34x | MODERATE 45/100 | HIGH 67/100 | Watch |
| 6 | PEARL/USD | 1.4769 | 47.09 | -0.08% | 2.99x | WEAK 44/100 | VERY_HIGH 78/100 | Watch |
| 7 | ALGO/USD | 0.10716 | 44.12 | -0.71% | 0.30x | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | EIGEN/USD | 0.0864 | 32.12 | +0.12% | 0.43x | WEAK 26/100 | EXTREME 87/100 | Do nothing |
| 9 | BCH/USD | 185 | 23.30 | -0.49% | 0.13x | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing |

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
