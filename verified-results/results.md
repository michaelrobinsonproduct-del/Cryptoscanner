# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T09:17:26.556100+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50605799063
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 35c729320c4e09314cdd01aa9d92ec6329e4a673 (atomic ledger/results publication)
**Ledger generation:** 4768 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.53 | 79.145 | 66.609 | +3.34% | -0.49% | 3.70x | 8.1 | 2026-12-20T09:17:21.790647+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 3.7381 | 58.906 | 45.518 | +3.97% | +1.00% | 1.84x | 32.7 | 2026-12-20T09:17:21.790647+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | RIVER/USD | 1.2987 | 57.150 | 68.874 | +8.44% | -1.39% | 0.52x | 17.7 | 2026-12-20T09:17:21.790647+00:00 | Not calibrated | WEAK 29/100 | EXTREME 91/100 | Do nothing | WATCH |
| 4 | ALGO/USD | 0.10884 | 56.358 | 65.478 | +4.17% | -0.46% | 0.32x | 10.1 | 2026-12-20T09:17:21.790647+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | MORPHO/USD | 1.77034 | 55.383 | 48.181 | +3.19% | +0.82% | 1.31x | 12.1 | 2026-12-20T09:17:21.790647+00:00 | Not calibrated | MODERATE 68/100 | HIGH 66/100 | Watch | WATCH |
| 6 | EIGEN/USD | 0.087 | 50.863 | 35.863 | +2.96% | +0.00% | 3.45x | 34.2 | 2026-12-20T09:17:21.790647+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | ARB/USD | 0.1127 | 44.170 | 41.294 | +2.18% | +0.18% | 1.20x | 17.8 | 2026-12-20T09:17:21.790647+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | PROS/USD | 0.6173 | 40.064 | 41.772 | +2.81% | -0.40% | 1.03x | 19.4 | 2026-12-20T09:17:21.790647+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 9 | PEARL/USD | 1.4825 | 39.955 | 41.414 | +1.37% | -0.62% | 1.17x | 8.8 | 2026-12-20T09:17:21.790647+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | PONS/USD | 0.1568 | 39.528 | 41.583 | +1.95% | -1.94% | 1.76x | 6.4 | 2026-12-20T09:17:21.790647+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 11 | FIGHT/USD | 0.03606 | 24.168 | 22.717 | +0.64% | +1.58% | 0.35x | 30.3 | 2026-12-20T09:17:21.790647+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | RIVER/USD | 68.874 | 1.2987 | -1.39% | 0.52x |
| 2 | VVV/USD | 66.609 | 29.53 | -0.49% | 3.70x |
| 3 | ALGO/USD | 65.478 | 0.10884 | -0.46% | 0.32x |
| 4 | MORPHO/USD | 48.181 | 1.77034 | +0.82% | 1.31x |
| 5 | PIEVERSE/USD | 45.518 | 3.7381 | +1.00% | 1.84x |
| 6 | PROS/USD | 41.772 | 0.6173 | -0.40% | 1.03x |
| 7 | PONS/USD | 41.583 | 0.1568 | -1.94% | 1.76x |
| 8 | PEARL/USD | 41.414 | 1.4825 | -0.62% | 1.17x |
| 9 | ARB/USD | 41.294 | 0.1127 | +0.18% | 1.20x |
| 10 | EIGEN/USD | 35.863 | 0.087 | +0.00% | 3.45x |
| 11 | FIGHT/USD | 22.717 | 0.03606 | +1.58% | 0.35x |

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

- Persisted scans: 4768; predictions: 46881; observations: 2881050.
- Matured sampled outcomes across 1/6/24/48h: 138485; gap abstentions: 45563. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50605799063 · **Generation:** 4768 · **Legacy run:** 50605799063
**Main quote time:** 2026-12-20T09:17:26.556100+00:00 · **Legacy report time:** 2026-12-20T09:18:06.581611+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 29.53 | 79.14 | -0.49% | 3.70x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 3.7381 | 58.91 | +1.00% | 1.84x | STRONG 74/100 | VERY_HIGH 72/100 | Watch |
| 3 | RIVER/USD | 1.2987 | 57.15 | -1.39% | 0.52x | WEAK 29/100 | EXTREME 91/100 | Do nothing |
| 4 | ALGO/USD | 0.10884 | 56.36 | -0.46% | 0.32x | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | MORPHO/USD ⭐ | 1.77034 | 55.38 | +0.82% | 1.31x | STRONG 78/100 | HIGH 66/100 | Watch |
| 6 | EIGEN/USD | 0.087 | 50.86 | +0.00% | 3.45x | MODERATE 60/100 | VERY_HIGH 72/100 | Watch |
| 7 | ARB/USD ⭐ | 0.1127 | 44.17 | +0.18% | 1.20x | MODERATE 52/100 | VERY_HIGH 73/100 | Watch |
| 8 | PROS/USD | 0.6173 | 40.06 | -0.40% | 1.03x | WEAK 25/100 | VERY_HIGH 79/100 | Do nothing |
| 9 | PEARL/USD | 1.4825 | 39.95 | -0.62% | 1.17x | WEAK 30/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | PONS/USD | 0.1568 | 39.53 | -1.94% | 1.76x | WEAK 40/100 | VERY_HIGH 77/100 | Do nothing |
| 11 | FIGHT/USD | 0.03606 | 24.17 | +1.58% | 0.35x | WEAK 32/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 3.7381 | 78.40 | +1.00% | 1.84x | 3289 | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 2 | MORPHO/USD ⭐ | 1.77034 | 61.71 | +0.82% | 1.31x | 2232 | STRONG 81/100 | HIGH 66/100 | Watch |
| 3 | ARB/USD ⭐ | 0.1127 | 48.39 | +0.18% | 1.20x | 2158 | MODERATE 54/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** PIEVERSE/USD, MORPHO/USD, ARB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
