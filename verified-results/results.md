# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T11:58:24.226719+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49534036602
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 43bd83fe6a9aa9c1a11c9e65b6d5b4e6b86e4bb6 (atomic ledger/results publication)
**Ledger generation:** 4240 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 585; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09683 | 88.045 | 89.476 | +6.41% | +0.05% | 0.83x | 9.3 | 2026-12-15T11:58:17.850517+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.0363 | 79.037 | 80.268 | +5.49% | -0.93% | 1.34x | 16.5 | 2026-12-15T11:58:17.850517+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |
| 3 | SAPIEN/USD | 0.04163 | 77.341 | 70.708 | +8.36% | +2.35% | 0.49x | 12.0 | 2026-12-15T11:58:17.850517+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1037 | 72.476 | 68.548 | +4.22% | +0.00% | 1.39x | 9.7 | 2026-12-15T11:58:17.850517+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 5 | MON/USD | 0.00763 | 65.572 | 62.471 | +4.95% | +0.00% | 1.31x | 26.1 | 2026-12-15T11:58:17.850517+00:00 | Not calibrated | MODERATE 58/100 | HIGH 67/100 | Watch | WATCH |
| 6 | XRP/USD | 0.74863 | 63.357 | 57.985 | +0.44% | -0.15% | 1.61x | 0.1 | 2026-12-15T11:58:17.850517+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 7 | UNI/USD | 3.8224 | 61.019 | 46.959 | +0.78% | -0.19% | 2.86x | 3.1 | 2026-12-15T11:58:17.850517+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 8 | TAO/USD | 145.4536 | 59.444 | 58.528 | +0.78% | -0.20% | 1.19x | 3.8 | 2026-12-15T11:58:17.850517+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XAUT/USD | 3684.5 | 58.076 | 42.994 | +1.03% | +0.02% | 139.46x | 0.3 | 2026-12-15T11:58:17.850517+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 10 | CC/USD | 0.07264 | 57.155 | 62.345 | +3.85% | -0.63% | 0.80x | 4.1 | 2026-12-15T11:58:17.850517+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | PONS/USD | 0.1365 | 51.633 | 39.535 | +1.79% | -0.58% | 2.65x | 7.3 | 2026-12-15T11:58:17.850517+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | PENGU/USD | 0.00302 | 51.546 | 38.361 | +1.24% | -0.36% | 6.09x | 6.6 | 2026-12-15T11:58:17.850517+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 89.476 | 0.09683 | +0.05% | 0.83x |
| 2 | NIGHT/USD | 80.268 | 0.0363 | -0.93% | 1.34x |
| 3 | SAPIEN/USD | 70.708 | 0.04163 | +2.35% | 0.49x |
| 4 | ENA/USD | 68.548 | 0.1037 | +0.00% | 1.39x |
| 5 | MON/USD | 62.471 | 0.00763 | +0.00% | 1.31x |
| 6 | CC/USD | 62.345 | 0.07264 | -0.63% | 0.80x |
| 7 | TAO/USD | 58.528 | 145.4536 | -0.20% | 1.19x |
| 8 | XRP/USD | 57.985 | 0.74863 | -0.15% | 1.61x |
| 9 | UNI/USD | 46.959 | 3.8224 | -0.19% | 2.86x |
| 10 | XAUT/USD | 42.994 | 3684.5 | +0.02% | 139.46x |
| 11 | PONS/USD | 39.535 | 0.1365 | -0.58% | 2.65x |
| 12 | PENGU/USD | 38.361 | 0.00302 | -0.36% | 6.09x |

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

- Persisted scans: 4240; predictions: 40792; observations: 2564672.
- Matured sampled outcomes across 1/6/24/48h: 121577; gap abstentions: 37111. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49534036602 · **Generation:** 4240 · **Legacy run:** 49534036602
**Main quote time:** 2026-12-15T11:58:24.226719+00:00 · **Legacy report time:** 2026-12-15T11:58:55.428566+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09683 | 88.04 | +0.05% | 0.83x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 2 | NIGHT/USD | 0.0363 | 79.04 | -0.93% | 1.34x | MODERATE 55/100 | HIGH 67/100 | Watch |
| 3 | SAPIEN/USD | 0.04163 | 77.34 | +2.35% | 0.49x | MODERATE 64/100 | VERY_HIGH 81/100 | Watch |
| 4 | ENA/USD | 0.1037 | 72.48 | +0.00% | 1.39x | STRONG 71/100 | HIGH 55/100 | Watch |
| 5 | MON/USD | 0.00763 | 65.57 | +0.00% | 1.31x | MODERATE 58/100 | HIGH 67/100 | Watch |
| 6 | XRP/USD | 0.74863 | 63.36 | -0.15% | 1.61x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 7 | UNI/USD | 3.8224 | 61.02 | -0.19% | 2.86x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 8 | TAO/USD | 145.4536 | 59.44 | -0.20% | 1.19x | WEAK 40/100 | HIGH 68/100 | Watch |
| 9 | XAUT/USD | 3684.5 | 58.08 | +0.02% | 139.46x | STRONG 74/100 | HIGH 60/100 | Watch |
| 10 | CC/USD | 0.07264 | 57.16 | -0.63% | 0.80x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 11 | PONS/USD | 0.1365 | 51.63 | -0.58% | 2.65x | MODERATE 56/100 | VERY_HIGH 73/100 | Watch |
| 12 | PENGU/USD | 0.00302 | 51.55 | -0.36% | 6.09x | MODERATE 56/100 | HIGH 66/100 | Watch |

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
