# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T16:53:12.522369+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51113399724
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0f3cd1234ee98d19c8f3d0df6d1e67223266fc11 (atomic ledger/results publication)
**Ledger generation:** 5043 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 592; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10445 | 83.416 | 93.778 | +8.36% | -0.18% | 0.05x | 12.4 | 2026-12-22T16:53:03.325559+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | CC/USD | 0.08487 | 72.669 | 77.811 | +5.74% | +0.69% | 0.14x | 8.2 | 2026-12-22T16:53:03.325559+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ONDO/USD | 0.14845 | 66.718 | 54.604 | +0.52% | -0.58% | 3.14x | 8.1 | 2026-12-22T16:53:03.325559+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.4572 | 63.205 | 52.033 | +2.68% | -0.03% | 2.13x | 5.5 | 2026-12-22T16:53:03.325559+00:00 | Not calibrated | MODERATE 62/100 | HIGH 66/100 | Watch | WATCH |
| 5 | TRX/USD | 0.278357 | 62.712 | 48.372 | +0.33% | -0.05% | 2.46x | 0.0 | 2026-12-22T16:53:03.325559+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 6 | DCR/USD | 7.469 | 57.099 | 45.803 | +2.32% | +0.15% | 2.06x | 2.7 | 2026-12-22T16:53:03.325559+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.72991 | 56.907 | 55.626 | +3.61% | +0.35% | 0.95x | 26.1 | 2026-12-22T16:53:03.325559+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | XBT/USD | 45343.5 | 55.004 | 60.367 | +0.77% | -0.15% | 0.54x | 0.0 | 2026-12-22T16:53:03.325559+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | CAP/USD | 0.097558 | 39.170 | 45.175 | +2.15% | -0.94% | 0.87x | 6.1 | 2026-12-22T16:53:03.325559+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | ATOM/USD | 0.9089 | 26.387 | 31.535 | +1.02% | -0.13% | 0.55x | 14.3 | 2026-12-22T16:53:03.325559+00:00 | Not calibrated | WEAK 13/100 | EXTREME 94/100 | Do nothing | WATCH |
| 11 | STRK/USD | 0.04971 | 26.123 | 45.299 | +2.09% | -2.21% | 0.19x | 14.1 | 2026-12-22T16:53:03.325559+00:00 | Not calibrated | WEAK 13/100 | EXTREME 86/100 | Do nothing | WATCH |
| 12 | W/USD | 0.006217 | 21.595 | 32.227 | +1.55% | -1.65% | 0.76x | 19.4 | 2026-12-22T16:53:03.325559+00:00 | Not calibrated | WEAK 11/100 | EXTREME 90/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.778 | 0.10445 | -0.18% | 0.05x |
| 2 | CC/USD | 77.811 | 0.08487 | +0.69% | 0.14x |
| 3 | XBT/USD | 60.367 | 45343.5 | -0.15% | 0.54x |
| 4 | DGAI/USD | 55.626 | 0.72991 | +0.35% | 0.95x |
| 5 | ONDO/USD | 54.604 | 0.14845 | -0.58% | 3.14x |
| 6 | PEARL/USD | 52.033 | 1.4572 | -0.03% | 2.13x |
| 7 | TRX/USD | 48.372 | 0.278357 | -0.05% | 2.46x |
| 8 | DCR/USD | 45.803 | 7.469 | +0.15% | 2.06x |
| 9 | STRK/USD | 45.299 | 0.04971 | -2.21% | 0.19x |
| 10 | CAP/USD | 45.175 | 0.097558 | -0.94% | 0.87x |
| 11 | W/USD | 32.227 | 0.006217 | -1.65% | 0.76x |
| 12 | ATOM/USD | 31.535 | 0.9089 | -0.13% | 0.55x |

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

- Persisted scans: 5043; predictions: 49161; observations: 3046350.
- Matured sampled outcomes across 1/6/24/48h: 143704; gap abstentions: 49061. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1002 (sampled only; not a success-rate estimate).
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

**Writer:** 51113399724 · **Generation:** 5043 · **Legacy run:** 51113399724
**Main quote time:** 2026-12-22T16:53:12.522369+00:00 · **Legacy report time:** 2026-12-22T16:54:01.936726+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10445 | 83.42 | -0.18% | 0.05x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 2 | CC/USD | 0.08487 | 72.67 | +0.69% | 0.14x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 3 | ONDO/USD | 0.14845 | 66.72 | -0.58% | 3.14x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 4 | PEARL/USD | 1.4572 | 63.20 | -0.03% | 2.13x | MODERATE 62/100 | HIGH 66/100 | Watch |
| 5 | TRX/USD | 0.278357 | 62.71 | -0.05% | 2.46x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 6 | DCR/USD ⭐ | 7.469 | 57.10 | +0.15% | 2.06x | STRONG 84/100 | HIGH 67/100 | Watch |
| 7 | DGAI/USD | 0.72991 | 56.91 | +0.35% | 0.95x | MODERATE 48/100 | VERY_HIGH 74/100 | Watch |
| 8 | XBT/USD | 45343.5 | 55.00 | -0.15% | 0.54x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | CAP/USD | 0.097558 | 39.17 | -0.94% | 0.87x | WEAK 25/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | ATOM/USD | 0.9089 | 26.39 | -0.13% | 0.55x | WEAK 13/100 | EXTREME 94/100 | Do nothing |
| 11 | STRK/USD | 0.04971 | 26.12 | -2.21% | 0.19x | WEAK 13/100 | EXTREME 86/100 | Do nothing |
| 12 | W/USD | 0.006217 | 21.59 | -1.65% | 0.76x | WEAK 11/100 | EXTREME 90/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DCR/USD ⭐ | 7.48 | 56.82 | +0.15% | 2.06x | 2917 | STRONG 83/100 | HIGH 67/100 | Watch |

**Same-run overlap:** DCR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
