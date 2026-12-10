# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T17:34:20.554666+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48604796284
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 206f634bd367e3e73a6dece29318014546d5f542 (atomic ledger/results publication)
**Ledger generation:** 3701 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 588; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.04545 | 88.553 | 67.922 | +5.50% | +4.07% | 1.03x | 26.4 | 2026-12-10T17:34:12.025449+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 84/100 | Watch | WATCH |
| 2 | CAP/USD | 0.099482 | 83.442 | 87.085 | +6.81% | -0.30% | 0.79x | 5.1 | 2026-12-10T17:34:12.025449+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 3 | GRASS/USD | 0.2963 | 63.678 | 56.483 | +4.63% | +1.00% | 1.22x | 20.3 | 2026-12-10T17:34:12.025449+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | APE/USD | 0.0523 | 62.264 | 69.245 | +7.52% | -0.11% | 0.36x | 17.2 | 2026-12-10T17:34:12.025449+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | AAVE/USD | 92.95 | 57.761 | 43.692 | +0.31% | +0.53% | 2.14x | 5.4 | 2026-12-10T17:34:12.025449+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.09607 | 56.409 | 59.057 | +2.13% | +0.42% | 0.52x | 7.3 | 2026-12-10T17:34:12.025449+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | FET/USD | 0.0892 | 53.139 | 50.527 | +2.65% | +0.00% | 1.26x | 22.4 | 2026-12-10T17:34:12.025449+00:00 | Not calibrated | WEAK 42/100 | HIGH 67/100 | Watch | WATCH |
| 8 | JTO/USD | 0.15965 | 52.572 | 47.150 | +3.94% | -0.86% | 1.97x | 22.6 | 2026-12-10T17:34:12.025449+00:00 | Not calibrated | WEAK 36/100 | EXTREME 85/100 | Do nothing | WATCH |
| 9 | XDC/USD | 0.02424 | 48.804 | 33.794 | +1.30% | +0.12% | 2.44x | 16.5 | 2026-12-10T17:34:12.025449+00:00 | Not calibrated | MODERATE 64/100 | HIGH 66/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.4615 | 41.851 | 38.719 | +1.59% | +0.03% | 1.30x | 10.3 | 2026-12-10T17:34:12.025449+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 11 | DGAI/USD | 0.7718 | 37.209 | 38.138 | +0.95% | -0.02% | 0.92x | 25.4 | 2026-12-10T17:34:12.025449+00:00 | Not calibrated | WEAK 14/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 12 | PIEVERSE/USD | 4.365 | 26.815 | 32.142 | +0.73% | +0.20% | 0.37x | 11.0 | 2026-12-10T17:34:12.025449+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 87.085 | 0.099482 | -0.30% | 0.79x |
| 2 | APE/USD | 69.245 | 0.0523 | -0.11% | 0.36x |
| 3 | STRK/USD | 67.922 | 0.04545 | +4.07% | 1.03x |
| 4 | ALGO/USD | 59.057 | 0.09607 | +0.42% | 0.52x |
| 5 | GRASS/USD | 56.483 | 0.2963 | +1.00% | 1.22x |
| 6 | FET/USD | 50.527 | 0.0892 | +0.00% | 1.26x |
| 7 | JTO/USD | 47.150 | 0.15965 | -0.86% | 1.97x |
| 8 | AAVE/USD | 43.692 | 92.95 | +0.53% | 2.14x |
| 9 | PEARL/USD | 38.719 | 1.4615 | +0.03% | 1.30x |
| 10 | DGAI/USD | 38.138 | 0.7718 | -0.02% | 0.92x |
| 11 | XDC/USD | 33.794 | 0.02424 | +0.12% | 2.44x |
| 12 | PIEVERSE/USD | 32.142 | 4.365 | +0.20% | 0.37x |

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

- Persisted scans: 3701; predictions: 34797; observations: 2241278.
- Matured sampled outcomes across 1/6/24/48h: 98165; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48604796284 · **Generation:** 3701 · **Legacy run:** 48604796284
**Main quote time:** 2026-12-10T17:34:20.554666+00:00 · **Legacy report time:** 2026-12-10T17:34:58.621551+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04545 | 88.55 | +4.07% | 1.03x | STRONG 79/100 | VERY_HIGH 84/100 | Watch |
| 2 | CAP/USD | 0.099482 | 83.44 | -0.30% | 0.79x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 3 | GRASS/USD ⭐ | 0.2963 | 63.68 | +1.00% | 1.22x | MODERATE 67/100 | VERY_HIGH 79/100 | Watch |
| 4 | APE/USD | 0.0523 | 62.26 | -0.11% | 0.36x | WEAK 31/100 | EXTREME 87/100 | Do nothing |
| 5 | AAVE/USD ⭐ | 92.95 | 57.76 | +0.53% | 2.14x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 6 | ALGO/USD | 0.09607 | 56.41 | +0.42% | 0.52x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 7 | FET/USD | 0.0892 | 53.14 | +0.00% | 1.26x | WEAK 42/100 | HIGH 67/100 | Watch |
| 8 | JTO/USD | 0.15965 | 52.57 | -0.86% | 1.97x | WEAK 36/100 | EXTREME 85/100 | Do nothing |
| 9 | XDC/USD ⭐ | 0.02424 | 48.80 | +0.12% | 2.44x | STRONG 74/100 | HIGH 66/100 | Watch |
| 10 | PEARL/USD | 1.4615 | 41.85 | +0.03% | 1.30x | WEAK 41/100 | HIGH 66/100 | Watch |
| 11 | DGAI/USD | 0.7718 | 37.21 | -0.02% | 0.92x | WEAK 14/100 | VERY_HIGH 80/100 | Do nothing |
| 12 | PIEVERSE/USD | 4.365 | 26.82 | +0.20% | 0.37x | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04545 | 85.67 | +4.07% | 1.03x | 6747 | STRONG 78/100 | VERY_HIGH 84/100 | Watch |
| 2 | FIGHT/USD | 0.03149 | 77.22 | +1.09% | 1.45x | 2919 | STRONG 74/100 | VERY_HIGH 72/100 | Watch |
| 3 | GRASS/USD ⭐ | 0.2963 | 67.86 | +1.00% | 1.22x | 1612 | MODERATE 69/100 | VERY_HIGH 79/100 | Watch |
| 4 | XDC/USD ⭐ | 0.02424 | 45.46 | +0.12% | 2.44x | 3901 | STRONG 73/100 | HIGH 66/100 | Watch |
| 5 | AAVE/USD ⭐ | 92.95 | 42.51 | +0.53% | 2.14x | 5252 | STRONG 86/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** STRK/USD, GRASS/USD, AAVE/USD, XDC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
