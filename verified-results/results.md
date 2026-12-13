# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T11:11:34.398951+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49101698303
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8ee71ed138b8e0093148b3366b5d22a0f0f1ded1 (atomic ledger/results publication)
**Ledger generation:** 3998 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 3.9545 | 83.400 | 68.602 | +4.44% | -0.04% | 3.31x | 4.6 | 2026-12-13T11:11:25.897007+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 2 | HYPE/USD | 60.68 | 77.941 | 70.497 | +2.34% | +0.07% | 1.71x | 1.6 | 2026-12-13T11:11:25.897007+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 3 | LTC/USD | 40.44 | 62.012 | 64.306 | +1.51% | -0.02% | 0.78x | 2.5 | 2026-12-13T11:11:25.897007+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 4 | VVV/USD | 23.267 | 60.204 | 65.292 | +4.49% | -0.42% | 0.70x | 7.7 | 2026-12-13T11:11:25.897007+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | BNB/USD | 451.51 | 59.566 | 43.367 | +0.39% | +0.24% | 3.06x | 6.0 | 2026-12-13T11:11:25.897007+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.5041 | 59.455 | 60.550 | +1.25% | -0.11% | 0.94x | 6.4 | 2026-12-13T11:11:25.897007+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 7 | LINK/USD | 7.24742 | 59.354 | 54.695 | +1.69% | +0.18% | 1.38x | 2.7 | 2026-12-13T11:11:25.897007+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ETH/USD | 1472.74 | 57.703 | 62.281 | +1.04% | +0.09% | 0.50x | 0.1 | 2026-12-13T11:11:25.897007+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ZEC/USD | 721.05 | 56.803 | 60.603 | +0.99% | +0.21% | 0.52x | 2.6 | 2026-12-13T11:11:25.897007+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0483074 | 54.783 | 51.011 | +1.57% | +0.13% | 1.31x | 1.6 | 2026-12-13T11:11:25.897007+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 11 | HBAR/USD | 0.04749 | 54.392 | 41.356 | +1.34% | -0.04% | 2.32x | 2.1 | 2026-12-13T11:11:25.897007+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 12 | XLM/USD | 0.125021 | 53.120 | 53.713 | +1.72% | +0.11% | 0.88x | 1.8 | 2026-12-13T11:11:25.897007+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 70.497 | 60.68 | +0.07% | 1.71x |
| 2 | UNI/USD | 68.602 | 3.9545 | -0.04% | 3.31x |
| 3 | VVV/USD | 65.292 | 23.267 | -0.42% | 0.70x |
| 4 | LTC/USD | 64.306 | 40.44 | -0.02% | 0.78x |
| 5 | ETH/USD | 62.281 | 1472.74 | +0.09% | 0.50x |
| 6 | ZEC/USD | 60.603 | 721.05 | +0.21% | 0.52x |
| 7 | NEAR/USD | 60.550 | 2.5041 | -0.11% | 0.94x |
| 8 | LINK/USD | 54.695 | 7.24742 | +0.18% | 1.38x |
| 9 | XLM/USD | 53.713 | 0.125021 | +0.11% | 0.88x |
| 10 | XDG/USD | 51.011 | 0.0483074 | +0.13% | 1.31x |
| 11 | BNB/USD | 43.367 | 451.51 | +0.24% | 3.06x |
| 12 | HBAR/USD | 41.356 | 0.04749 | -0.04% | 2.32x |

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

- Persisted scans: 3998; predictions: 38204; observations: 2419152.
- Matured sampled outcomes across 1/6/24/48h: 111967; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 938 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49101698303 · **Generation:** 3998 · **Legacy run:** 49101698303
**Main quote time:** 2026-12-13T11:11:34.398951+00:00 · **Legacy report time:** 2026-12-13T11:12:25.830924+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 3.9545 | 83.40 | -0.04% | 3.31x | STRONG 72/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD ⭐ | 60.68 | 77.94 | +0.07% | 1.71x | STRONG 84/100 | HIGH 55/100 | Watch |
| 3 | LTC/USD | 40.44 | 62.01 | -0.02% | 0.78x | WEAK 36/100 | HIGH 68/100 | Watch |
| 4 | VVV/USD | 23.267 | 60.20 | -0.42% | 0.70x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 5 | BNB/USD | 451.51 | 59.57 | +0.24% | 3.06x | STRONG 85/100 | HIGH 55/100 | Watch |
| 6 | NEAR/USD | 2.5041 | 59.45 | -0.11% | 0.94x | WEAK 35/100 | HIGH 68/100 | Watch |
| 7 | LINK/USD | 7.24742 | 59.35 | +0.18% | 1.38x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 8 | ETH/USD | 1472.74 | 57.70 | +0.09% | 0.50x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 9 | ZEC/USD | 721.05 | 56.80 | +0.21% | 0.52x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 10 | XDG/USD | 0.0483074 | 54.78 | +0.13% | 1.31x | MODERATE 62/100 | HIGH 55/100 | Watch |
| 11 | HBAR/USD | 0.04749 | 54.39 | -0.04% | 2.32x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 12 | XLM/USD | 0.125021 | 53.12 | +0.11% | 0.88x | MODERATE 47/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 60.68 | 79.83 | +0.07% | 1.71x | 7407 | STRONG 85/100 | HIGH 55/100 | Watch |
| 2 | AVAX/USD | 5.842 | 71.41 | +0.19% | 4.45x | 2637 | STRONG 81/100 | HIGH 60/100 | Watch |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
