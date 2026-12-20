# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T16:52:01.271921+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50652124291
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2dd86df1af7956c055e2f8a2f3fa3d9e2e97ab75 (atomic ledger/results publication)
**Ledger generation:** 4799 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04102 | 74.593 | 72.520 | +5.15% | -0.29% | 1.35x | 12.2 | 2026-12-20T16:51:54.911526+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 3.8532 | 71.721 | 70.862 | +7.17% | +0.09% | 1.04x | 15.6 | 2026-12-20T16:51:54.911526+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10932 | 68.925 | 67.764 | +4.63% | -0.14% | 1.18x | 14.6 | 2026-12-20T16:51:54.911526+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | PROS/USD | 0.6631 | 65.273 | 68.374 | +10.44% | -0.72% | 1.05x | 18.1 | 2026-12-20T16:51:54.911526+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | LTC/USD | 44.08 | 53.531 | 56.884 | +0.59% | +0.27% | 0.53x | 4.5 | 2026-12-20T16:51:54.911526+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PONS/USD | 0.1616 | 51.404 | 58.375 | +5.07% | -0.86% | 0.73x | 18.6 | 2026-12-20T16:51:54.911526+00:00 | Not calibrated | WEAK 26/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | PEARL/USD | 1.5012 | 50.711 | 49.083 | +2.65% | -0.06% | 1.19x | 8.7 | 2026-12-20T16:51:54.911526+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | LUNA/USD | 3.867e-05 | 39.517 | 39.945 | +2.76% | +1.13% | 0.39x | 20.7 | 2026-12-20T16:51:54.911526+00:00 | Not calibrated | WEAK 40/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | VET/USD | 0.00468 | 29.136 | 40.787 | +2.59% | -0.91% | 0.29x | 19.3 | 2026-12-20T16:51:54.911526+00:00 | Not calibrated | WEAK 15/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | GEN/USD | 0.02454 | 19.182 | 30.822 | +2.46% | -1.52% | 0.60x | 36.7 | 2026-12-20T16:51:54.911526+00:00 | Not calibrated | WEAK 0/100 | EXTREME 97/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 72.520 | 0.04102 | -0.29% | 1.35x |
| 2 | PIEVERSE/USD | 70.862 | 3.8532 | +0.09% | 1.04x |
| 3 | PROS/USD | 68.374 | 0.6631 | -0.72% | 1.05x |
| 4 | ALGO/USD | 67.764 | 0.10932 | -0.14% | 1.18x |
| 5 | PONS/USD | 58.375 | 0.1616 | -0.86% | 0.73x |
| 6 | LTC/USD | 56.884 | 44.08 | +0.27% | 0.53x |
| 7 | PEARL/USD | 49.083 | 1.5012 | -0.06% | 1.19x |
| 8 | VET/USD | 40.787 | 0.00468 | -0.91% | 0.29x |
| 9 | LUNA/USD | 39.945 | 3.867e-05 | +1.13% | 0.39x |
| 10 | GEN/USD | 30.822 | 0.02454 | -1.52% | 0.60x |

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

- Persisted scans: 4799; predictions: 47200; observations: 2899743.
- Matured sampled outcomes across 1/6/24/48h: 139415; gap abstentions: 45882. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50652124291 · **Generation:** 4799 · **Legacy run:** 50652124291
**Main quote time:** 2026-12-20T16:52:01.271921+00:00 · **Legacy report time:** 2026-12-20T16:52:36.660983+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.04102 | 74.59 | -0.29% | 1.35x | MODERATE 52/100 | HIGH 67/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 3.8532 | 71.72 | +0.09% | 1.04x | MODERATE 66/100 | VERY_HIGH 73/100 | Watch |
| 3 | ALGO/USD | 0.10932 | 68.93 | -0.14% | 1.18x | WEAK 39/100 | VERY_HIGH 74/100 | Watch |
| 4 | PROS/USD | 0.6631 | 65.27 | -0.72% | 1.05x | WEAK 38/100 | VERY_HIGH 79/100 | Watch |
| 5 | LTC/USD | 44.08 | 53.53 | +0.27% | 0.53x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 6 | PONS/USD | 0.1616 | 51.40 | -0.86% | 0.73x | WEAK 26/100 | EXTREME 87/100 | Do nothing |
| 7 | PEARL/USD | 1.5012 | 50.71 | -0.06% | 1.19x | WEAK 35/100 | VERY_HIGH 73/100 | Watch |
| 8 | LUNA/USD | 3.867e-05 | 39.52 | +1.13% | 0.39x | WEAK 40/100 | EXTREME 94/100 | Do nothing |
| 9 | VET/USD | 0.00468 | 29.14 | -0.91% | 0.29x | WEAK 15/100 | EXTREME 87/100 | Do nothing |
| 10 | GEN/USD | 0.02454 | 19.18 | -1.52% | 0.60x | WEAK 0/100 | EXTREME 97/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 3.8532 | 72.63 | +0.09% | 1.04x | 3186 | STRONG 71/100 | HIGH 67/100 | Watch |

**Same-run overlap:** PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
