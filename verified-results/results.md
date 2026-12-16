# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T13:15:15.248177+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49804229206
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 70c954fc6288ffa09a720e584eaee6eac6c91735 (atomic ledger/results publication)
**Ledger generation:** 4384 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GEN/USD | 0.032 | 103.175 | 74.661 | +5.75% | +5.89% | 1.35x | 15.6 | 2026-12-16T13:15:06.900582+00:00 | Not calibrated | STRONG 90/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1004 | 84.091 | 68.592 | +4.15% | +0.10% | 2.69x | 10.0 | 2026-12-16T13:15:06.900582+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.8133 | 79.441 | 76.161 | +7.30% | -0.23% | 1.44x | 7.4 | 2026-12-16T13:15:06.900582+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 4 | TAO/USD | 150 | 79.218 | 82.092 | +3.87% | -0.44% | 0.93x | 0.0 | 2026-12-16T13:15:06.900582+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 5 | HYPE/USD | 62.74 | 71.524 | 61.417 | +1.14% | -0.98% | 3.75x | 3.2 | 2026-12-16T13:15:06.900582+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.602e-06 | 68.304 | 71.569 | +4.19% | -0.61% | 0.98x | 2.8 | 2026-12-16T13:15:06.900582+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 7 | VVV/USD | 23.857 | 65.616 | 73.877 | +3.65% | -0.51% | 0.43x | 6.3 | 2026-12-16T13:15:06.900582+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | CC/USD | 0.07605 | 65.094 | 69.081 | +4.35% | -1.17% | 1.19x | 1.3 | 2026-12-16T13:15:06.900582+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | POL/USD | 0.05767 | 59.876 | 44.616 | +1.78% | +0.05% | 6.32x | 1.7 | 2026-12-16T13:15:06.900582+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.6292 | 53.836 | 45.376 | +1.53% | -0.02% | 1.86x | 6.1 | 2026-12-16T13:15:06.900582+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SOL/USD | 55.05 | 51.339 | 57.029 | +0.42% | -0.22% | 0.54x | 1.8 | 2026-12-16T13:15:06.900582+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | UNI/USD | 3.8046 | 49.821 | 35.373 | +0.25% | -0.11% | 7.60x | 6.6 | 2026-12-16T13:15:06.900582+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 82.092 | 150 | -0.44% | 0.93x |
| 2 | TRUMP/USD | 76.161 | 0.8133 | -0.23% | 1.44x |
| 3 | GEN/USD | 74.661 | 0.032 | +5.89% | 1.35x |
| 4 | VVV/USD | 73.877 | 23.857 | -0.51% | 0.43x |
| 5 | PEPE/USD | 71.569 | 3.602e-06 | -0.61% | 0.98x |
| 6 | CC/USD | 69.081 | 0.07605 | -1.17% | 1.19x |
| 7 | ENA/USD | 68.592 | 0.1004 | +0.10% | 2.69x |
| 8 | HYPE/USD | 61.417 | 62.74 | -0.98% | 3.75x |
| 9 | SOL/USD | 57.029 | 55.05 | -0.22% | 0.54x |
| 10 | PEARL/USD | 45.376 | 1.6292 | -0.02% | 1.86x |
| 11 | POL/USD | 44.616 | 0.05767 | +0.05% | 6.32x |
| 12 | UNI/USD | 35.373 | 3.8046 | -0.11% | 7.60x |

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

- Persisted scans: 4384; predictions: 42502; observations: 2650437.
- Matured sampled outcomes across 1/6/24/48h: 124913; gap abstentions: 39824. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49804229206 · **Generation:** 4384 · **Legacy run:** 49804229206
**Main quote time:** 2026-12-16T13:15:15.248177+00:00 · **Legacy report time:** 2026-12-16T13:15:50.580919+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD | 0.032 | 103.17 | +5.89% | 1.35x | STRONG 90/100 | VERY_HIGH 71/100 | Watch |
| 2 | ENA/USD ⭐ | 0.1004 | 84.09 | +0.10% | 2.69x | STRONG 97/100 | HIGH 55/100 | Watch |
| 3 | TRUMP/USD | 0.8133 | 79.44 | -0.23% | 1.44x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 4 | TAO/USD | 150 | 79.22 | -0.44% | 0.93x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 5 | HYPE/USD | 62.74 | 71.52 | -0.98% | 3.75x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 6 | PEPE/USD | 3.602e-06 | 68.30 | -0.61% | 0.98x | WEAK 39/100 | HIGH 68/100 | Watch |
| 7 | VVV/USD | 23.857 | 65.62 | -0.51% | 0.43x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 8 | CC/USD | 0.07605 | 65.09 | -1.17% | 1.19x | WEAK 43/100 | VERY_HIGH 72/100 | Watch |
| 9 | POL/USD | 0.05767 | 59.88 | +0.05% | 6.32x | STRONG 75/100 | HIGH 60/100 | Watch |
| 10 | PEARL/USD | 1.6292 | 53.84 | -0.02% | 1.86x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 11 | SOL/USD | 55.05 | 51.34 | -0.22% | 0.54x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | UNI/USD | 3.8046 | 49.82 | -0.11% | 7.60x | MODERATE 55/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1004 | 85.76 | +0.10% | 2.69x | 4739 | STRONG 98/100 | HIGH 55/100 | Watch |
| 2 | BASED/USD | 0.05165 | 75.78 | +0.08% | 1.47x | 4962 | MODERATE 68/100 | HIGH 66/100 | Watch |

**Same-run overlap:** ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
