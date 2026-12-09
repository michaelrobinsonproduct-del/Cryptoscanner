# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T17:39:44.738274+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48363305677
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 24f065453fbf3720fed0f65867003c0ae8527649 (atomic ledger/results publication)
**Ledger generation:** 3571 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 63.3 | 108.702 | 98.420 | +6.71% | -0.30% | 2.18x | 3.2 | 2026-12-09T17:39:38.329611+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 50627.8 | 99.576 | 99.872 | +7.05% | -0.84% | 1.39x | 0.3 | 2026-12-09T17:39:38.329611+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1498.99 | 95.126 | 89.570 | +4.94% | -0.81% | 1.96x | 0.1 | 2026-12-09T17:39:38.329611+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 61.76 | 90.764 | 78.587 | +3.49% | -0.56% | 5.84x | 1.6 | 2026-12-09T17:39:38.329611+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LTC/USD | 35.8 | 80.924 | 70.350 | +2.46% | -0.89% | 3.15x | 2.8 | 2026-12-09T17:39:38.329611+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.80413 | 78.822 | 68.805 | +1.98% | -1.00% | 2.54x | 0.1 | 2026-12-09T17:39:38.329611+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 7 | TRUST/USD | 0.07532 | 76.979 | 76.160 | +7.06% | +0.50% | 0.83x | 30.5 | 2026-12-09T17:39:38.329611+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.77106 | 69.445 | 70.449 | +4.53% | -0.26% | 1.03x | 12.8 | 2026-12-09T17:39:38.329611+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | AAVE/USD | 91.17 | 63.766 | 68.581 | +3.01% | -0.35% | 0.69x | 1.1 | 2026-12-09T17:39:38.329611+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | VVV/USD | 24.085 | 62.965 | 74.526 | +4.73% | -1.52% | 0.60x | 7.5 | 2026-12-09T17:39:38.329611+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | AUD/USD | 0.65978 | 60.375 | 45.428 | +0.37% | -0.01% | 2.95x | 0.9 | 2026-12-09T17:39:38.329611+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 12 | AERO/USD | 0.3341 | 58.012 | 69.689 | +7.12% | -0.69% | 0.17x | 18.0 | 2026-12-09T17:39:38.329611+00:00 | Not calibrated | WEAK 29/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.872 | 50627.8 | -0.84% | 1.39x |
| 2 | HYPE/USD | 98.420 | 63.3 | -0.30% | 2.18x |
| 3 | ETH/USD | 89.570 | 1498.99 | -0.81% | 1.96x |
| 4 | SOL/USD | 78.587 | 61.76 | -0.56% | 5.84x |
| 5 | TRUST/USD | 76.160 | 0.07532 | +0.50% | 0.83x |
| 6 | VVV/USD | 74.526 | 24.085 | -1.52% | 0.60x |
| 7 | DGAI/USD | 70.449 | 0.77106 | -0.26% | 1.03x |
| 8 | LTC/USD | 70.350 | 35.8 | -0.89% | 3.15x |
| 9 | AERO/USD | 69.689 | 0.3341 | -0.69% | 0.17x |
| 10 | XRP/USD | 68.805 | 0.80413 | -1.00% | 2.54x |
| 11 | AAVE/USD | 68.581 | 91.17 | -0.35% | 0.69x |
| 12 | AUD/USD | 45.428 | 0.65978 | -0.01% | 2.95x |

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

- Persisted scans: 3571; predictions: 33580; observations: 2164024.
- Matured sampled outcomes across 1/6/24/48h: 94183; gap abstentions: 36373. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48363305677 · **Generation:** 3571 · **Legacy run:** 48363305677
**Main quote time:** 2026-12-09T17:39:44.738274+00:00 · **Legacy report time:** 2026-12-09T17:40:20.988412+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 63.3 | 108.70 | -0.30% | 2.18x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD | 50627.8 | 99.58 | -0.84% | 1.39x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1498.99 | 95.13 | -0.81% | 1.96x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD | 61.76 | 90.76 | -0.56% | 5.84x | STRONG 75/100 | HIGH 61/100 | Watch |
| 5 | LTC/USD | 35.8 | 80.92 | -0.89% | 3.15x | STRONG 70/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.80413 | 78.82 | -1.00% | 2.54x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 7 | TRUST/USD ⭐ | 0.07532 | 76.98 | +0.50% | 0.83x | MODERATE 68/100 | VERY_HIGH 74/100 | Watch |
| 8 | DGAI/USD | 0.77106 | 69.44 | -0.26% | 1.03x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 9 | AAVE/USD | 91.17 | 63.77 | -0.35% | 0.69x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 10 | VVV/USD | 24.085 | 62.96 | -1.52% | 0.60x | WEAK 36/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | AUD/USD | 0.65978 | 60.38 | -0.01% | 2.95x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 12 | AERO/USD | 0.3341 | 58.01 | -0.69% | 0.17x | WEAK 29/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.07532 | 81.61 | +0.57% | 1.01x | 17431 | STRONG 76/100 | VERY_HIGH 74/100 | Watch |
| 2 | CC/USD | 0.07078 | 74.67 | +0.44% | 1.07x | 4296 | STRONG 72/100 | HIGH 67/100 | Watch |

**Same-run overlap:** TRUST/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
