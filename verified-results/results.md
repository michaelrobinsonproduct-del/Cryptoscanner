# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T02:58:25.619032+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49450663781
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 925adbf61abb41ab7e60113d33e2963e1089aafc (atomic ledger/results publication)
**Ledger generation:** 4195 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00772 | 88.069 | 78.918 | +6.19% | +1.18% | 1.32x | 13.0 | 2026-12-15T02:58:17.826203+00:00 | Not calibrated | STRONG 84/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TRX/USD | 0.279368 | 57.179 | 41.926 | +0.41% | +0.05% | 5.30x | 0.0 | 2026-12-15T02:58:17.826203+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XRP/USD | 0.7481 | 52.606 | 57.488 | +0.36% | +0.06% | 0.48x | 0.1 | 2026-12-15T02:58:17.826203+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | QNT/USD | 113.72 | 48.354 | 55.214 | +2.28% | +0.55% | 0.04x | 7.0 | 2026-12-15T02:58:17.826203+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.09128 | 34.569 | 41.782 | +0.31% | -0.23% | 0.39x | 11.0 | 2026-12-15T02:58:17.826203+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | XAUT/USD | 3671 | 33.435 | 37.455 | +0.66% | +0.06% | 0.57x | 0.3 | 2026-12-15T02:58:17.826203+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | EUL/USD | 0.722 | 33.281 | 34.176 | +2.04% | +0.40% | 0.71x | 22.1 | 2026-12-15T02:58:17.826203+00:00 | Not calibrated | WEAK 37/100 | EXTREME 94/100 | Do nothing | WATCH |
| 8 | CAP/USD | 0.129041 | 31.994 | 38.843 | +0.47% | -0.29% | 0.46x | 4.5 | 2026-12-15T02:58:17.826203+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PEARL/USD | 1.4629 | 30.989 | 33.350 | +0.59% | -0.63% | 1.08x | 11.6 | 2026-12-15T02:58:17.826203+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 10 | FIGHT/USD | 0.04161 | 15.586 | 33.909 | +1.14% | -3.25% | 0.79x | 16.9 | 2026-12-15T02:58:17.826203+00:00 | Not calibrated | WEAK 8/100 | VERY_HIGH 83/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 78.918 | 0.00772 | +1.18% | 1.32x |
| 2 | XRP/USD | 57.488 | 0.7481 | +0.06% | 0.48x |
| 3 | QNT/USD | 55.214 | 113.72 | +0.55% | 0.04x |
| 4 | TRX/USD | 41.926 | 0.279368 | +0.05% | 5.30x |
| 5 | ALGO/USD | 41.782 | 0.09128 | -0.23% | 0.39x |
| 6 | CAP/USD | 38.843 | 0.129041 | -0.29% | 0.46x |
| 7 | XAUT/USD | 37.455 | 3671 | +0.06% | 0.57x |
| 8 | EUL/USD | 34.176 | 0.722 | +0.40% | 0.71x |
| 9 | FIGHT/USD | 33.909 | 0.04161 | -3.25% | 0.79x |
| 10 | PEARL/USD | 33.350 | 1.4629 | -0.63% | 1.08x |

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

- Persisted scans: 4195; predictions: 40294; observations: 2537736.
- Matured sampled outcomes across 1/6/24/48h: 120275; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 977 (sampled only; not a success-rate estimate).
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

**Writer:** 49450663781 · **Generation:** 4195 · **Legacy run:** 49450663781
**Main quote time:** 2026-12-15T02:58:25.619032+00:00 · **Legacy report time:** 2026-12-15T02:58:56.580152+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00772 | 88.07 | +1.18% | 1.32x | STRONG 94/100 | HIGH 61/100 | Watch |
| 2 | TRX/USD ⭐ | 0.279368 | 57.18 | +0.05% | 5.30x | STRONG 84/100 | HIGH 55/100 | Watch |
| 3 | XRP/USD | 0.7481 | 52.61 | +0.06% | 0.48x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 4 | QNT/USD | 113.72 | 48.35 | +0.55% | 0.04x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 5 | ALGO/USD | 0.09128 | 34.57 | -0.23% | 0.39x | WEAK 17/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | XAUT/USD | 3671 | 33.43 | +0.06% | 0.57x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |
| 7 | EUL/USD | 0.722 | 33.28 | +0.40% | 0.71x | WEAK 37/100 | EXTREME 94/100 | Do nothing |
| 8 | CAP/USD | 0.129041 | 31.99 | -0.29% | 0.46x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PEARL/USD | 1.4629 | 30.99 | -0.63% | 1.08x | WEAK 20/100 | VERY_HIGH 79/100 | Do nothing |
| 10 | FIGHT/USD | 0.04161 | 15.59 | -3.25% | 0.79x | WEAK 8/100 | VERY_HIGH 83/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00775 | 82.13 | +1.18% | 1.32x | 7126 | STRONG 86/100 | HIGH 67/100 | Watch |
| 2 | MANTRA/USD | 0.001676 | 72.72 | +7.84% | 1.24x | 1805 | MODERATE 66/100 | EXTREME 90/100 | Do nothing |
| 3 | TRX/USD ⭐ | 0.279368 | 55.41 | +0.05% | 5.30x | 4399 | STRONG 83/100 | HIGH 55/100 | Watch |

**Same-run overlap:** MON/USD, TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
