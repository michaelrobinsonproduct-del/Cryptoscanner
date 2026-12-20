# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T09:47:27.833683+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50608714768
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c6dad15bf0f7b966979382ff75acea340945af02 (atomic ledger/results publication)
**Ledger generation:** 4770 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.509 | 81.126 | 68.186 | +3.27% | -0.41% | 16.47x | 10.2 | 2026-12-20T09:47:21.893923+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10951 | 79.087 | 69.428 | +4.81% | +0.66% | 1.63x | 11.9 | 2026-12-20T09:47:21.893923+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | MORPHO/USD | 1.79673 | 74.233 | 60.396 | +4.73% | +1.00% | 1.88x | 9.5 | 2026-12-20T09:47:21.893923+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Consider small entry | WATCH |
| 4 | EIGEN/USD | 0.0891 | 64.132 | 64.860 | +5.44% | +0.45% | 0.70x | 11.2 | 2026-12-20T09:47:21.893923+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | PROS/USD | 0.6241 | 55.168 | 49.829 | +3.95% | +0.87% | 1.10x | 19.3 | 2026-12-20T09:47:21.893923+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | RIVER/USD | 1.2856 | 45.939 | 56.536 | +7.35% | -1.14% | 0.51x | 42.3 | 2026-12-20T09:47:21.893923+00:00 | Not calibrated | WEAK 13/100 | EXTREME 100/100 | Do nothing | WATCH |
| 7 | NIGHT/USD | 0.03937 | 41.936 | 44.314 | +0.92% | +0.31% | 0.61x | 2.5 | 2026-12-20T09:47:21.893923+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PIEVERSE/USD | 3.6079 | 35.819 | 28.517 | +0.34% | -1.54% | 3.69x | 15.8 | 2026-12-20T09:47:21.893923+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PEARL/USD | 1.4742 | 34.571 | 33.971 | +0.80% | +0.04% | 1.04x | 15.6 | 2026-12-20T09:47:21.893923+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | PONS/USD | 0.1558 | 30.658 | 36.985 | +1.30% | -0.76% | 0.75x | 6.4 | 2026-12-20T09:47:21.893923+00:00 | Not calibrated | WEAK 20/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 69.428 | 0.10951 | +0.66% | 1.63x |
| 2 | VVV/USD | 68.186 | 29.509 | -0.41% | 16.47x |
| 3 | EIGEN/USD | 64.860 | 0.0891 | +0.45% | 0.70x |
| 4 | MORPHO/USD | 60.396 | 1.79673 | +1.00% | 1.88x |
| 5 | RIVER/USD | 56.536 | 1.2856 | -1.14% | 0.51x |
| 6 | PROS/USD | 49.829 | 0.6241 | +0.87% | 1.10x |
| 7 | NIGHT/USD | 44.314 | 0.03937 | +0.31% | 0.61x |
| 8 | PONS/USD | 36.985 | 0.1558 | -0.76% | 0.75x |
| 9 | PEARL/USD | 33.971 | 1.4742 | +0.04% | 1.04x |
| 10 | PIEVERSE/USD | 28.517 | 3.6079 | -1.54% | 3.69x |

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

- Persisted scans: 4770; predictions: 46902; observations: 2882256.
- Matured sampled outcomes across 1/6/24/48h: 138537; gap abstentions: 45587. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50608714768 · **Generation:** 4770 · **Legacy run:** 50608714768
**Main quote time:** 2026-12-20T09:47:27.833683+00:00 · **Legacy report time:** 2026-12-20T09:48:09.581215+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 29.509 | 81.13 | -0.41% | 16.47x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.10951 | 79.09 | +0.66% | 1.63x | STRONG 90/100 | HIGH 61/100 | Consider small entry |
| 3 | MORPHO/USD ⭐ | 1.79673 | 74.23 | +1.00% | 1.88x | STRONG 92/100 | HIGH 60/100 | Consider small entry |
| 4 | EIGEN/USD | 0.0891 | 64.13 | +0.45% | 0.70x | MODERATE 57/100 | VERY_HIGH 81/100 | Watch |
| 5 | PROS/USD ⭐ | 0.6241 | 55.17 | +0.87% | 1.10x | MODERATE 68/100 | VERY_HIGH 73/100 | Watch |
| 6 | RIVER/USD | 1.2856 | 45.94 | -1.14% | 0.51x | WEAK 13/100 | EXTREME 100/100 | Do nothing |
| 7 | NIGHT/USD | 0.03937 | 41.94 | +0.31% | 0.61x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 8 | PIEVERSE/USD | 3.6079 | 35.82 | -1.54% | 3.69x | WEAK 43/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PEARL/USD | 1.4742 | 34.57 | +0.04% | 1.04x | WEAK 37/100 | VERY_HIGH 73/100 | Watch |
| 10 | PONS/USD | 0.1558 | 30.66 | -0.76% | 0.75x | WEAK 20/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10972 | 81.54 | +0.66% | 1.63x | 6361 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD | 0.05089 | 79.42 | +0.41% | 1.14x | 5609 | STRONG 70/100 | HIGH 68/100 | Watch |
| 3 | PROS/USD ⭐ | 0.6241 | 75.64 | +0.87% | 1.10x | 4217 | STRONG 83/100 | HIGH 67/100 | Watch |
| 4 | MORPHO/USD ⭐ | 1.79673 | 75.02 | +1.00% | 1.88x | 2312 | STRONG 88/100 | HIGH 66/100 | Consider small entry |
| 5 | DOT/USD | 0.5957 | 42.60 | +0.27% | 2.29x | 8422 | STRONG 76/100 | HIGH 60/100 | Watch |

**Same-run overlap:** ALGO/USD, MORPHO/USD, PROS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
