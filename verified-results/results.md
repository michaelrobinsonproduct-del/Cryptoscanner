# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T14:10:44.611519+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49814946189
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5fa096eed10c55a75d6d944cfc6cf04b69502343 (atomic ledger/results publication)
**Ledger generation:** 4389 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.8058 | 84.668 | 73.608 | +6.31% | -0.79% | 3.25x | 11.2 | 2026-12-16T14:10:37.785421+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | TAO/USD | 149.0414 | 83.927 | 72.391 | +3.21% | -0.24% | 2.27x | 10.1 | 2026-12-16T14:10:37.785421+00:00 | Not calibrated | MODERATE 67/100 | HIGH 67/100 | Watch | WATCH |
| 3 | VVV/USD | 23.74 | 76.553 | 70.505 | +3.14% | +0.33% | 1.44x | 7.2 | 2026-12-16T14:10:37.785421+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | AVAX/USD | 5.593 | 66.718 | 52.254 | +1.88% | -0.11% | 28.95x | 3.6 | 2026-12-16T14:10:37.785421+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 5 | BASED/USD | 0.05199 | 64.676 | 64.746 | +5.18% | +0.44% | 0.77x | 15.4 | 2026-12-16T14:10:37.785421+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.578e-06 | 61.333 | 66.771 | +3.50% | -0.61% | 0.76x | 2.8 | 2026-12-16T14:10:37.785421+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 7 | TRX/USD | 0.280936 | 60.103 | 45.065 | +0.79% | +0.01% | 2.84x | 0.7 | 2026-12-16T14:10:37.785421+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XMR/USD | 351.38 | 58.227 | 58.152 | +0.59% | +0.45% | 0.78x | 2.0 | 2026-12-16T14:10:37.785421+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 9 | LTC/USD | 41.09 | 56.208 | 60.840 | +1.18% | +0.29% | 0.39x | 4.9 | 2026-12-16T14:10:37.785421+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | CC/USD | 0.07454 | 53.581 | 52.804 | +2.28% | -0.52% | 1.34x | 4.0 | 2026-12-16T14:10:37.785421+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ENA/USD | 0.0999 | 52.858 | 59.622 | +3.63% | +0.00% | 0.32x | 20.1 | 2026-12-16T14:10:37.785421+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 12 | POL/USD | 0.05779 | 39.004 | 45.183 | +1.99% | +0.07% | 0.35x | 3.5 | 2026-12-16T14:10:37.785421+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 73.608 | 0.8058 | -0.79% | 3.25x |
| 2 | TAO/USD | 72.391 | 149.0414 | -0.24% | 2.27x |
| 3 | VVV/USD | 70.505 | 23.74 | +0.33% | 1.44x |
| 4 | PEPE/USD | 66.771 | 3.578e-06 | -0.61% | 0.76x |
| 5 | BASED/USD | 64.746 | 0.05199 | +0.44% | 0.77x |
| 6 | LTC/USD | 60.840 | 41.09 | +0.29% | 0.39x |
| 7 | ENA/USD | 59.622 | 0.0999 | +0.00% | 0.32x |
| 8 | XMR/USD | 58.152 | 351.38 | +0.45% | 0.78x |
| 9 | CC/USD | 52.804 | 0.07454 | -0.52% | 1.34x |
| 10 | AVAX/USD | 52.254 | 5.593 | -0.11% | 28.95x |
| 11 | POL/USD | 45.183 | 0.05779 | +0.07% | 0.35x |
| 12 | TRX/USD | 45.065 | 0.280936 | +0.01% | 2.84x |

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

- Persisted scans: 4389; predictions: 42562; observations: 2653442.
- Matured sampled outcomes across 1/6/24/48h: 125081; gap abstentions: 39896. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49814946189 · **Generation:** 4389 · **Legacy run:** 49814946189
**Main quote time:** 2026-12-16T14:10:44.611519+00:00 · **Legacy report time:** 2026-12-16T14:11:21.896064+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD | 0.8058 | 84.67 | -0.79% | 3.25x | MODERATE 67/100 | VERY_HIGH 72/100 | Watch |
| 2 | TAO/USD | 149.0414 | 83.93 | -0.24% | 2.27x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 3 | VVV/USD ⭐ | 23.74 | 76.55 | +0.33% | 1.44x | STRONG 93/100 | HIGH 55/100 | Watch |
| 4 | AVAX/USD | 5.593 | 66.72 | -0.11% | 28.95x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 5 | BASED/USD | 0.05199 | 64.68 | +0.44% | 0.77x | MODERATE 57/100 | VERY_HIGH 73/100 | Watch |
| 6 | PEPE/USD | 3.578e-06 | 61.33 | -0.61% | 0.76x | WEAK 36/100 | HIGH 68/100 | Watch |
| 7 | TRX/USD | 0.280936 | 60.10 | +0.01% | 2.84x | STRONG 75/100 | HIGH 55/100 | Watch |
| 8 | XMR/USD | 351.38 | 58.23 | +0.45% | 0.78x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 9 | LTC/USD | 41.09 | 56.21 | +0.29% | 0.39x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 10 | CC/USD | 0.07454 | 53.58 | -0.52% | 1.34x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 11 | ENA/USD | 0.0999 | 52.86 | +0.00% | 0.32x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 12 | POL/USD | 0.05779 | 39.00 | +0.07% | 0.35x | WEAK 40/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.74 | 76.35 | +0.33% | 1.44x | 11692 | STRONG 93/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
