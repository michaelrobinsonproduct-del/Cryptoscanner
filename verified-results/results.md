# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T14:12:51.093102+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51078220804
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 85c349683d42e16ed9912f19931a7c87e1ca9436 (atomic ledger/results publication)
**Ledger generation:** 5027 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 588; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10281 | 96.764 | 96.110 | +6.66% | +0.72% | 0.70x | 7.8 | 2026-12-22T14:12:44.688345+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15341 | 82.464 | 78.569 | +3.88% | +1.51% | 0.64x | 7.2 | 2026-12-22T14:12:44.688345+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | GEN/USD | 0.03176 | 75.762 | 49.585 | +3.86% | +5.24% | 1.12x | 28.4 | 2026-12-22T14:12:44.688345+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 84/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.73353 | 65.363 | 61.022 | +4.12% | +0.48% | 1.20x | 22.5 | 2026-12-22T14:12:44.688345+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | LTC/USD | 42.27 | 64.630 | 57.286 | +1.46% | +0.72% | 1.38x | 4.7 | 2026-12-22T14:12:44.688345+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 6 | TRX/USD | 0.278393 | 64.012 | 48.631 | +0.34% | +0.08% | 4.90x | 1.7 | 2026-12-22T14:12:44.688345+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XBT/USD | 45287.1 | 60.190 | 59.489 | +0.64% | +0.41% | 0.86x | 0.0 | 2026-12-22T14:12:44.688345+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 8 | ZEC/USD | 612.39 | 57.923 | 56.169 | +0.52% | +1.37% | 0.49x | 4.9 | 2026-12-22T14:12:44.688345+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | HYPE/USD | 65.51 | 54.736 | 57.889 | +0.52% | +0.41% | 0.48x | 1.5 | 2026-12-22T14:12:44.688345+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | WLD/USD | 0.2452 | 52.314 | 51.288 | +2.55% | +0.61% | 0.80x | 12.3 | 2026-12-22T14:12:44.688345+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 11 | DCR/USD | 7.431 | 51.706 | 37.445 | +1.79% | -0.15% | 3.68x | 12.1 | 2026-12-22T14:12:44.688345+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 12 | CC/USD | 0.08143 | 45.867 | 45.685 | +1.46% | -0.09% | 1.06x | 6.1 | 2026-12-22T14:12:44.688345+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 96.110 | 0.10281 | +0.72% | 0.70x |
| 2 | ONDO/USD | 78.569 | 0.15341 | +1.51% | 0.64x |
| 3 | DGAI/USD | 61.022 | 0.73353 | +0.48% | 1.20x |
| 4 | XBT/USD | 59.489 | 45287.1 | +0.41% | 0.86x |
| 5 | HYPE/USD | 57.889 | 65.51 | +0.41% | 0.48x |
| 6 | LTC/USD | 57.286 | 42.27 | +0.72% | 1.38x |
| 7 | ZEC/USD | 56.169 | 612.39 | +1.37% | 0.49x |
| 8 | WLD/USD | 51.288 | 0.2452 | +0.61% | 0.80x |
| 9 | GEN/USD | 49.585 | 0.03176 | +5.24% | 1.12x |
| 10 | TRX/USD | 48.631 | 0.278393 | +0.08% | 4.90x |
| 11 | CC/USD | 45.685 | 0.08143 | -0.09% | 1.06x |
| 12 | DCR/USD | 37.445 | 7.431 | -0.15% | 3.68x |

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

- Persisted scans: 5027; predictions: 48969; observations: 3036906.
- Matured sampled outcomes across 1/6/24/48h: 143299; gap abstentions: 48962. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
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

**Writer:** 51078220804 · **Generation:** 5027 · **Legacy run:** 51078220804
**Main quote time:** 2026-12-22T14:12:51.093102+00:00 · **Legacy report time:** 2026-12-22T14:13:23.670477+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10281 | 96.76 | +0.72% | 0.70x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 2 | ONDO/USD | 0.15341 | 82.46 | +1.51% | 0.64x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 3 | GEN/USD | 0.03176 | 75.76 | +5.24% | 1.12x | MODERATE 63/100 | VERY_HIGH 84/100 | Watch |
| 4 | DGAI/USD ⭐ | 0.73353 | 65.36 | +0.48% | 1.20x | MODERATE 68/100 | VERY_HIGH 74/100 | Watch |
| 5 | LTC/USD ⭐ | 42.27 | 64.63 | +0.72% | 1.38x | STRONG 87/100 | HIGH 55/100 | Watch |
| 6 | TRX/USD | 0.278393 | 64.01 | +0.08% | 4.90x | STRONG 77/100 | HIGH 55/100 | Watch |
| 7 | XBT/USD | 45287.1 | 60.19 | +0.41% | 0.86x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 8 | ZEC/USD | 612.39 | 57.92 | +1.37% | 0.49x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 9 | HYPE/USD | 65.51 | 54.74 | +0.41% | 0.48x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 10 | WLD/USD | 0.2452 | 52.31 | +0.61% | 0.80x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 11 | DCR/USD | 7.431 | 51.71 | -0.15% | 3.68x | MODERATE 51/100 | VERY_HIGH 79/100 | Watch |
| 12 | CC/USD | 0.08143 | 45.87 | -0.09% | 1.06x | WEAK 33/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.73263 | 80.20 | +0.48% | 1.20x | 41883 | STRONG 85/100 | HIGH 62/100 | Watch |
| 2 | LTC/USD ⭐ | 42.3 | 61.31 | +0.72% | 1.38x | 12094 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** DGAI/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
