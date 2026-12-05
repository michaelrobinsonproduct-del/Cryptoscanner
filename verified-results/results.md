# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T15:35:36.674268+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47536493939
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 6899c2854a8f1eb246e00de6463df99f013fb3bb (atomic ledger/results publication)
**Ledger generation:** 3139 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ASTER/USD | 0.36991 | 94.673 | 79.524 | +8.65% | +0.03% | 4.30x | 12.1 | 2026-12-05T15:35:29.189834+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 22.84 | 94.372 | 91.257 | +5.65% | -0.78% | 1.70x | 6.6 | 2026-12-05T15:35:29.189834+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.11609 | 92.649 | 94.412 | +10.28% | +0.37% | 0.64x | 11.2 | 2026-12-05T15:35:29.189834+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | HBAR/USD | 0.04483 | 81.207 | 65.650 | +1.84% | +0.11% | 2.77x | 4.5 | 2026-12-05T15:35:29.189834+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XLM/USD | 0.105958 | 80.919 | 67.118 | +2.14% | -0.24% | 3.48x | 5.7 | 2026-12-05T15:35:29.189834+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 6 | CT/USD | 0.134 | 67.894 | 61.787 | +7.98% | -1.03% | 2.13x | 29.9 | 2026-12-05T15:35:29.189834+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | TON/USD | 0.723 | 62.827 | 63.634 | +5.24% | +0.00% | 0.92x | 27.8 | 2026-12-05T15:35:29.189834+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | PEPE/USD | 2.79e-06 | 48.461 | 51.889 | +0.32% | -0.78% | 1.05x | 10.8 | 2026-12-05T15:35:29.189834+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 9 | SKY/USD | 0.04104 | 43.368 | 46.532 | +2.60% | +0.15% | 0.61x | 14.7 | 2026-12-05T15:35:29.189834+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | MEGA/USD | 0.03537 | 43.166 | 44.870 | +3.15% | +0.25% | 0.70x | 17.0 | 2026-12-05T15:35:29.189834+00:00 | Not calibrated | MODERATE 47/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | DGAI/USD | 0.81558 | 40.448 | 41.297 | +1.51% | +0.14% | 0.85x | 26.1 | 2026-12-05T15:35:29.189834+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 12 | USELESS/USD | 0.07177 | 38.221 | 52.459 | +4.87% | -0.95% | 0.05x | 43.3 | 2026-12-05T15:35:29.189834+00:00 | Not calibrated | WEAK 9/100 | EXTREME 98/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.412 | 0.11609 | +0.37% | 0.64x |
| 2 | VVV/USD | 91.257 | 22.84 | -0.78% | 1.70x |
| 3 | ASTER/USD | 79.524 | 0.36991 | +0.03% | 4.30x |
| 4 | XLM/USD | 67.118 | 0.105958 | -0.24% | 3.48x |
| 5 | HBAR/USD | 65.650 | 0.04483 | +0.11% | 2.77x |
| 6 | TON/USD | 63.634 | 0.723 | +0.00% | 0.92x |
| 7 | CT/USD | 61.787 | 0.134 | -1.03% | 2.13x |
| 8 | USELESS/USD | 52.459 | 0.07177 | -0.95% | 0.05x |
| 9 | PEPE/USD | 51.889 | 2.79e-06 | -0.78% | 1.05x |
| 10 | SKY/USD | 46.532 | 0.04104 | +0.15% | 0.61x |
| 11 | MEGA/USD | 44.870 | 0.03537 | +0.25% | 0.70x |
| 12 | DGAI/USD | 41.297 | 0.81558 | +0.14% | 0.85x |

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

- Persisted scans: 3139; predictions: 28639; observations: 1903719.
- Matured sampled outcomes across 1/6/24/48h: 79354; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 419 (sampled only; not a success-rate estimate).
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

**Writer:** 47536493939 · **Generation:** 3139 · **Legacy run:** 47536493939
**Main quote time:** 2026-12-05T15:35:36.674268+00:00 · **Legacy report time:** 2026-12-05T15:36:12.701777+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ASTER/USD | 0.36991 | 94.67 | +0.03% | 4.30x | STRONG 87/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 22.84 | 94.37 | -0.78% | 1.70x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | ALGO/USD | 0.11609 | 92.65 | +0.37% | 0.64x | STRONG 71/100 | VERY_HIGH 76/100 | Watch |
| 4 | HBAR/USD ⭐ | 0.04483 | 81.21 | +0.11% | 2.77x | STRONG 96/100 | HIGH 55/100 | Watch |
| 5 | XLM/USD | 0.105958 | 80.92 | -0.24% | 3.48x | STRONG 70/100 | HIGH 61/100 | Watch |
| 6 | CT/USD | 0.134 | 67.89 | -1.03% | 2.13x | MODERATE 54/100 | VERY_HIGH 82/100 | Watch |
| 7 | TON/USD | 0.723 | 62.83 | +0.00% | 0.92x | WEAK 41/100 | VERY_HIGH 74/100 | Watch |
| 8 | PEPE/USD | 2.79e-06 | 48.46 | -0.78% | 1.05x | WEAK 29/100 | VERY_HIGH 74/100 | Do nothing |
| 9 | SKY/USD | 0.04104 | 43.37 | +0.15% | 0.61x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |
| 10 | MEGA/USD | 0.03537 | 43.17 | +0.25% | 0.70x | MODERATE 47/100 | EXTREME 88/100 | Do nothing |
| 11 | DGAI/USD | 0.81558 | 40.45 | +0.14% | 0.85x | WEAK 30/100 | VERY_HIGH 74/100 | Do nothing |
| 12 | USELESS/USD | 0.07177 | 38.22 | -0.95% | 0.05x | WEAK 9/100 | EXTREME 98/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HBAR/USD ⭐ | 0.04481 | 72.03 | +0.11% | 2.77x | 34449 | STRONG 91/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HBAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
