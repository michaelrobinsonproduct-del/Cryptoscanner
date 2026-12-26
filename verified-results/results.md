# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T02:16:43.262008+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51881975960
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8fe55974852e08b72bb2c8bdb7323ee70c0e16dc (atomic ledger/results publication)
**Ledger generation:** 5431 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 414.86 | 63.188 | 59.128 | +1.04% | +0.04% | 1.39x | 6.3 | 2026-12-26T02:16:36.607596+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 2 | VVV/USD | 32.814 | 59.850 | 44.224 | +1.14% | +0.13% | 5.06x | 4.0 | 2026-12-26T02:16:36.607596+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 3 | TAO/USD | 175.7068 | 52.207 | 53.705 | +1.14% | -0.53% | 1.11x | 5.8 | 2026-12-26T02:16:36.607596+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1308 | 49.616 | 37.660 | +0.69% | -0.61% | 3.90x | 15.3 | 2026-12-26T02:16:36.607596+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 5 | ZEC/USD | 816.23 | 48.925 | 57.781 | +0.66% | -0.38% | 0.31x | 3.7 | 2026-12-26T02:16:36.607596+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | CC/USD | 0.09 | 43.242 | 49.865 | +1.45% | -0.09% | 0.38x | 2.2 | 2026-12-26T02:16:36.607596+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | CAP/USD | 0.106268 | 41.881 | 45.152 | +1.42% | -0.34% | 0.84x | 6.1 | 2026-12-26T02:16:36.607596+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | BAT/USD | 0.07099 | 40.006 | 24.850 | +0.58% | +0.74% | 2.15x | 24.0 | 2026-12-26T02:16:36.607596+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | UNI/USD | 4.4869 | 38.711 | 38.368 | +0.36% | -0.22% | 1.14x | 5.1 | 2026-12-26T02:16:36.607596+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | NEAR/USD | 2.2654 | 36.635 | 45.742 | +0.38% | -0.41% | 0.29x | 4.4 | 2026-12-26T02:16:36.607596+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | WLD/USD | 0.2633 | 34.567 | 37.038 | +1.04% | -0.19% | 0.85x | 7.6 | 2026-12-26T02:16:36.607596+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | STRK/USD | 0.06278 | 30.692 | 39.731 | +0.45% | -0.73% | 0.46x | 11.2 | 2026-12-26T02:16:36.607596+00:00 | Not calibrated | WEAK 15/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 59.128 | 414.86 | +0.04% | 1.39x |
| 2 | ZEC/USD | 57.781 | 816.23 | -0.38% | 0.31x |
| 3 | TAO/USD | 53.705 | 175.7068 | -0.53% | 1.11x |
| 4 | CC/USD | 49.865 | 0.09 | -0.09% | 0.38x |
| 5 | NEAR/USD | 45.742 | 2.2654 | -0.41% | 0.29x |
| 6 | CAP/USD | 45.152 | 0.106268 | -0.34% | 0.84x |
| 7 | VVV/USD | 44.224 | 32.814 | +0.13% | 5.06x |
| 8 | STRK/USD | 39.731 | 0.06278 | -0.73% | 0.46x |
| 9 | UNI/USD | 38.368 | 4.4869 | -0.22% | 1.14x |
| 10 | ENA/USD | 37.660 | 0.1308 | -0.61% | 3.90x |
| 11 | WLD/USD | 37.038 | 0.2633 | -0.19% | 0.85x |
| 12 | BAT/USD | 24.850 | 0.07099 | +0.74% | 2.15x |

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

- Persisted scans: 5431; predictions: 52822; observations: 3279703.
- Matured sampled outcomes across 1/6/24/48h: 157940; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51881975960 · **Generation:** 5431 · **Legacy run:** 51881975960
**Main quote time:** 2026-12-26T02:16:43.262008+00:00 · **Legacy report time:** 2026-12-26T02:17:11.265035+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 414.86 | 63.19 | +0.04% | 1.39x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 2 | VVV/USD ⭐ | 32.814 | 59.85 | +0.13% | 5.06x | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | TAO/USD | 175.7068 | 52.21 | -0.53% | 1.11x | WEAK 36/100 | HIGH 68/100 | Watch |
| 4 | ENA/USD | 0.1308 | 49.62 | -0.61% | 3.90x | MODERATE 50/100 | HIGH 67/100 | Watch |
| 5 | ZEC/USD | 816.23 | 48.92 | -0.38% | 0.31x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | CC/USD | 0.09 | 43.24 | -0.09% | 0.38x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | CAP/USD | 0.106268 | 41.88 | -0.34% | 0.84x | WEAK 26/100 | HIGH 68/100 | Do nothing |
| 8 | BAT/USD | 0.07099 | 40.01 | +0.74% | 2.15x | MODERATE 65/100 | VERY_HIGH 72/100 | Watch |
| 9 | UNI/USD | 4.4869 | 38.71 | -0.22% | 1.14x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 10 | NEAR/USD | 2.2654 | 36.63 | -0.41% | 0.29x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | WLD/USD | 0.2633 | 34.57 | -0.19% | 0.85x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | STRK/USD | 0.06278 | 30.69 | -0.73% | 0.46x | WEAK 15/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 32.809 | 48.81 | +0.13% | 5.06x | 4086 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
