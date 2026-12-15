# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T09:53:41.450766+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49511811404
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 06ad5c9b23b8b946aa870a1d1eba60a3dd814012 (atomic ledger/results publication)
**Ledger generation:** 4229 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00793 | 83.030 | 79.366 | +9.08% | +0.76% | 0.98x | 12.6 | 2026-12-15T09:53:34.682013+00:00 | Not calibrated | MODERATE 67/100 | HIGH 68/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03569 | 78.471 | 75.403 | +3.72% | -0.22% | 1.42x | 2.8 | 2026-12-15T09:53:34.682013+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 3 | INJ/USD | 4.84 | 75.171 | 74.012 | +4.69% | +0.04% | 1.10x | 2.1 | 2026-12-15T09:53:34.682013+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XMR/USD | 357.12 | 68.981 | 59.078 | +1.10% | -0.14% | 2.06x | 7.3 | 2026-12-15T09:53:34.682013+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.0935 | 65.334 | 62.969 | +2.75% | -0.61% | 1.54x | 8.6 | 2026-12-15T09:53:34.682013+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TAO/USD | 147.2975 | 63.016 | 67.552 | +2.05% | +0.59% | 0.25x | 3.6 | 2026-12-15T09:53:34.682013+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | CC/USD | 0.07247 | 60.860 | 61.601 | +3.60% | +0.66% | 0.59x | 2.8 | 2026-12-15T09:53:34.682013+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SAPIEN/USD | 0.0415 | 59.680 | 71.936 | +8.02% | -2.38% | 0.96x | 9.6 | 2026-12-15T09:53:34.682013+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 9 | XAUT/USD | 3689.8 | 58.641 | 42.962 | +1.17% | +0.14% | 2.55x | 0.3 | 2026-12-15T09:53:34.682013+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 10 | ADA/USD | 0.119526 | 55.973 | 51.969 | +1.55% | +0.02% | 1.39x | 9.1 | 2026-12-15T09:53:34.682013+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ACT/USD | 0.007806 | 49.281 | 62.027 | +7.49% | -0.80% | 0.13x | 28.5 | 2026-12-15T09:53:34.682013+00:00 | Not calibrated | WEAK 20/100 | EXTREME 100/100 | Do nothing | WATCH |
| 12 | QNT/USD | 113.16 | 48.550 | 53.618 | +1.77% | +0.47% | 0.26x | 6.2 | 2026-12-15T09:53:34.682013+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 79.366 | 0.00793 | +0.76% | 0.98x |
| 2 | NIGHT/USD | 75.403 | 0.03569 | -0.22% | 1.42x |
| 3 | INJ/USD | 74.012 | 4.84 | +0.04% | 1.10x |
| 4 | SAPIEN/USD | 71.936 | 0.0415 | -2.38% | 0.96x |
| 5 | TAO/USD | 67.552 | 147.2975 | +0.59% | 0.25x |
| 6 | ALGO/USD | 62.969 | 0.0935 | -0.61% | 1.54x |
| 7 | ACT/USD | 62.027 | 0.007806 | -0.80% | 0.13x |
| 8 | CC/USD | 61.601 | 0.07247 | +0.66% | 0.59x |
| 9 | XMR/USD | 59.078 | 357.12 | -0.14% | 2.06x |
| 10 | QNT/USD | 53.618 | 113.16 | +0.47% | 0.26x |
| 11 | ADA/USD | 51.969 | 0.119526 | +0.02% | 1.39x |
| 12 | XAUT/USD | 42.962 | 3689.8 | +0.14% | 2.55x |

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

- Persisted scans: 4229; predictions: 40660; observations: 2558203.
- Matured sampled outcomes across 1/6/24/48h: 121541; gap abstentions: 36726. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49511811404 · **Generation:** 4229 · **Legacy run:** 49511811404
**Main quote time:** 2026-12-15T09:53:41.450766+00:00 · **Legacy report time:** 2026-12-15T09:54:08.805913+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00793 | 83.03 | +0.76% | 0.98x | MODERATE 67/100 | HIGH 68/100 | Watch |
| 2 | NIGHT/USD | 0.03569 | 78.47 | -0.22% | 1.42x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 3 | INJ/USD | 4.84 | 75.17 | +0.04% | 1.10x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 4 | XMR/USD | 357.12 | 68.98 | -0.14% | 2.06x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | ALGO/USD | 0.0935 | 65.33 | -0.61% | 1.54x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 6 | TAO/USD | 147.2975 | 63.02 | +0.59% | 0.25x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 7 | CC/USD | 0.07247 | 60.86 | +0.66% | 0.59x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 8 | SAPIEN/USD | 0.0415 | 59.68 | -2.38% | 0.96x | WEAK 35/100 | VERY_HIGH 77/100 | Do nothing |
| 9 | XAUT/USD | 3689.8 | 58.64 | +0.14% | 2.55x | STRONG 74/100 | HIGH 60/100 | Watch |
| 10 | ADA/USD | 0.119526 | 55.97 | +0.02% | 1.39x | MODERATE 63/100 | HIGH 55/100 | Watch |
| 11 | ACT/USD | 0.007806 | 49.28 | -0.80% | 0.13x | WEAK 20/100 | EXTREME 100/100 | Do nothing |
| 12 | QNT/USD | 113.16 | 48.55 | +0.47% | 0.26x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |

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
