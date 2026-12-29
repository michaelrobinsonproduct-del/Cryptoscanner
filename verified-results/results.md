# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T18:35:41.793400+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52586103271
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 91b498b59cf27c9fcb0ac12da1d7015f3a314070 (atomic ledger/results publication)
**Ledger generation:** 5837 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06089 | 91.782 | 82.400 | +11.72% | +0.07% | 1.91x | 16.4 | 2026-12-29T18:35:33.205094+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 842.14 | 87.532 | 74.790 | +3.07% | -0.45% | 2.58x | 3.4 | 2026-12-29T18:35:33.205094+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.11294 | 78.837 | 90.805 | +5.94% | -0.51% | 0.06x | 11.5 | 2026-12-29T18:35:33.205094+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | RIVER/USD | 1.5752 | 71.724 | 68.029 | +11.85% | +1.13% | 0.80x | 20.3 | 2026-12-29T18:35:33.205094+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.2558 | 70.059 | 67.630 | +2.25% | -0.32% | 1.40x | 6.2 | 2026-12-29T18:35:33.205094+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 6 | GENIUS/USD | 0.2091 | 65.782 | 66.283 | +10.46% | +0.10% | 0.90x | 19.2 | 2026-12-29T18:35:33.205094+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | ZRX/USD | 0.06524 | 61.666 | 67.661 | +7.57% | -0.12% | 0.46x | 19.9 | 2026-12-29T18:35:33.205094+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.09075 | 57.487 | 62.892 | +2.54% | -0.01% | 0.47x | 1.1 | 2026-12-29T18:35:33.205094+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.285886 | 55.439 | 41.050 | +0.56% | -0.12% | 3.21x | 0.4 | 2026-12-29T18:35:33.205094+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 10 | PENGU/USD | 0.00323 | 53.461 | 51.191 | +1.86% | -0.68% | 1.57x | 3.1 | 2026-12-29T18:35:33.205094+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 11 | PEARL/USD | 1.3931 | 46.420 | 54.432 | +2.58% | -0.16% | 0.28x | 0.7 | 2026-12-29T18:35:33.205094+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | POPCAT/USD | 0.02265 | 27.262 | 25.240 | +1.07% | +0.00% | 1.20x | 26.5 | 2026-12-29T18:35:33.205094+00:00 | Not calibrated | WEAK 29/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 90.805 | 0.11294 | -0.51% | 0.06x |
| 2 | STRK/USD | 82.400 | 0.06089 | +0.07% | 1.91x |
| 3 | ZEC/USD | 74.790 | 842.14 | -0.45% | 2.58x |
| 4 | RIVER/USD | 68.029 | 1.5752 | +1.13% | 0.80x |
| 5 | ZRX/USD | 67.661 | 0.06524 | -0.12% | 0.46x |
| 6 | NEAR/USD | 67.630 | 2.2558 | -0.32% | 1.40x |
| 7 | GENIUS/USD | 66.283 | 0.2091 | +0.10% | 0.90x |
| 8 | CC/USD | 62.892 | 0.09075 | -0.01% | 0.47x |
| 9 | PEARL/USD | 54.432 | 1.3931 | -0.16% | 0.28x |
| 10 | PENGU/USD | 51.191 | 0.00323 | -0.68% | 1.57x |
| 11 | TRX/USD | 41.050 | 0.285886 | -0.12% | 3.21x |
| 12 | POPCAT/USD | 25.240 | 0.02265 | +0.00% | 1.20x |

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

- Persisted scans: 5837; predictions: 56115; observations: 3524995.
- Matured sampled outcomes across 1/6/24/48h: 170845; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52586103271 · **Generation:** 5837 · **Legacy run:** 52586103271
**Main quote time:** 2026-12-29T18:35:41.793400+00:00 · **Legacy report time:** 2026-12-29T18:36:14.330410+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06089 | 91.78 | +0.07% | 1.91x | STRONG 86/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 842.14 | 87.53 | -0.45% | 2.58x | STRONG 74/100 | HIGH 61/100 | Watch |
| 3 | ALGO/USD | 0.11294 | 78.84 | -0.51% | 0.06x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |
| 4 | RIVER/USD | 1.5752 | 71.72 | +1.13% | 0.80x | MODERATE 56/100 | VERY_HIGH 79/100 | Watch |
| 5 | NEAR/USD | 2.2558 | 70.06 | -0.32% | 1.40x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 6 | GENIUS/USD | 0.2091 | 65.78 | +0.10% | 0.90x | MODERATE 48/100 | VERY_HIGH 80/100 | Watch |
| 7 | ZRX/USD | 0.06524 | 61.67 | -0.12% | 0.46x | WEAK 31/100 | EXTREME 87/100 | Do nothing |
| 8 | CC/USD | 0.09075 | 57.49 | -0.01% | 0.47x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | TRX/USD | 0.285886 | 55.44 | -0.12% | 3.21x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 10 | PENGU/USD | 0.00323 | 53.46 | -0.68% | 1.57x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 11 | PEARL/USD | 1.3931 | 46.42 | -0.16% | 0.28x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | POPCAT/USD | 0.02265 | 27.26 | +0.00% | 1.20x | WEAK 29/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06102 | 83.20 | +0.07% | 1.91x | 9344 | STRONG 82/100 | HIGH 61/100 | Watch |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
