# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T12:00:32.318080+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47516854931
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** b4a0ca333151977d4c3ed65b12d34ede095039af (atomic ledger/results publication)
**Ledger generation:** 3122 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 23.156 | 106.118 | 93.508 | +7.11% | -0.48% | 2.97x | 13.0 | 2026-12-05T12:00:25.212622+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | TON/USD | 0.725 | 85.058 | 71.437 | +5.53% | -0.28% | 3.16x | 13.8 | 2026-12-05T12:00:25.212622+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |
| 3 | CT/USD | 0.1332 | 82.249 | 65.365 | +7.33% | +0.38% | 4.65x | 22.4 | 2026-12-05T12:00:25.212622+00:00 | Not calibrated | STRONG 86/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | SKY/USD | 0.04256 | 81.455 | 74.138 | +6.40% | -1.05% | 2.26x | 11.7 | 2026-12-05T12:00:25.212622+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ASTER/USD | 0.36956 | 75.543 | 78.899 | +8.55% | -0.42% | 0.88x | 12.2 | 2026-12-05T12:00:25.212622+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | UNI/USD | 3.7667 | 73.781 | 61.380 | +1.29% | -0.52% | 3.09x | 5.3 | 2026-12-05T12:00:25.212622+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 7 | BILL/USD | 0.003472 | 71.849 | 69.081 | +9.18% | +1.28% | 0.63x | 17.3 | 2026-12-05T12:00:25.212622+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | XLM/USD | 0.106206 | 66.611 | 69.647 | +2.38% | -0.47% | 0.93x | 4.0 | 2026-12-05T12:00:25.212622+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 9 | PEPE/USD | 2.79e-06 | 65.635 | 53.681 | +0.32% | +0.29% | 2.05x | 7.2 | 2026-12-05T12:00:25.212622+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 10 | TAO/USD | 144.0081 | 56.755 | 53.386 | +0.51% | -0.71% | 1.69x | 10.3 | 2026-12-05T12:00:25.212622+00:00 | Not calibrated | WEAK 43/100 | HIGH 67/100 | Watch | WATCH |
| 11 | BNB/USD | 431.45 | 54.489 | 55.979 | +0.40% | -0.45% | 1.07x | 3.7 | 2026-12-05T12:00:25.212622+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 12 | MON/USD | 0.00774 | 53.499 | 41.070 | +1.18% | -0.51% | 3.18x | 12.9 | 2026-12-05T12:00:25.212622+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 93.508 | 23.156 | -0.48% | 2.97x |
| 2 | ASTER/USD | 78.899 | 0.36956 | -0.42% | 0.88x |
| 3 | SKY/USD | 74.138 | 0.04256 | -1.05% | 2.26x |
| 4 | TON/USD | 71.437 | 0.725 | -0.28% | 3.16x |
| 5 | XLM/USD | 69.647 | 0.106206 | -0.47% | 0.93x |
| 6 | BILL/USD | 69.081 | 0.003472 | +1.28% | 0.63x |
| 7 | CT/USD | 65.365 | 0.1332 | +0.38% | 4.65x |
| 8 | UNI/USD | 61.380 | 3.7667 | -0.52% | 3.09x |
| 9 | BNB/USD | 55.979 | 431.45 | -0.45% | 1.07x |
| 10 | PEPE/USD | 53.681 | 2.79e-06 | +0.29% | 2.05x |
| 11 | TAO/USD | 53.386 | 144.0081 | -0.71% | 1.69x |
| 12 | MON/USD | 41.070 | 0.00774 | -0.51% | 3.18x |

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

- Persisted scans: 3122; predictions: 28463; observations: 1893400.
- Matured sampled outcomes across 1/6/24/48h: 78619; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 418 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47516854931 · **Generation:** 3122 · **Legacy run:** 47516854931
**Main quote time:** 2026-12-05T12:00:32.318080+00:00 · **Legacy report time:** 2026-12-05T12:01:06.892000+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 23.156 | 106.12 | -0.48% | 2.97x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | TON/USD | 0.725 | 85.06 | -0.28% | 3.16x | MODERATE 68/100 | HIGH 67/100 | Watch |
| 3 | CT/USD ⭐ | 0.1332 | 82.25 | +0.38% | 4.65x | STRONG 96/100 | VERY_HIGH 79/100 | Watch |
| 4 | SKY/USD | 0.04256 | 81.46 | -1.05% | 2.26x | MODERATE 66/100 | VERY_HIGH 76/100 | Watch |
| 5 | ASTER/USD | 0.36956 | 75.54 | -0.42% | 0.88x | WEAK 38/100 | VERY_HIGH 74/100 | Watch |
| 6 | UNI/USD | 3.7667 | 73.78 | -0.52% | 3.09x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 7 | BILL/USD | 0.003472 | 71.85 | +1.28% | 0.63x | MODERATE 61/100 | VERY_HIGH 81/100 | Watch |
| 8 | XLM/USD | 0.106206 | 66.61 | -0.47% | 0.93x | WEAK 38/100 | HIGH 68/100 | Watch |
| 9 | PEPE/USD | 2.79e-06 | 65.63 | +0.29% | 2.05x | STRONG 88/100 | HIGH 55/100 | Watch |
| 10 | TAO/USD | 144.0081 | 56.76 | -0.71% | 1.69x | WEAK 43/100 | HIGH 67/100 | Watch |
| 11 | BNB/USD | 431.45 | 54.49 | -0.45% | 1.07x | WEAK 37/100 | HIGH 68/100 | Watch |
| 12 | MON/USD | 0.00774 | 53.50 | -0.51% | 3.18x | MODERATE 52/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CT/USD ⭐ | 0.1332 | 74.79 | +0.38% | 4.65x | 2006 | STRONG 92/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** CT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
