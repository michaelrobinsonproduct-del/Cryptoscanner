# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T16:48:43.152632+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52339848065
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0ce436b1b5f9f64cf9939a3f0f4cdbf27701f9b0 (atomic ledger/results publication)
**Ledger generation:** 5690 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 34.089 | 89.928 | 91.670 | +5.91% | +0.84% | 0.41x | 7.3 | 2026-12-28T16:48:39.654559+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | MON/USD | 0.00923 | 80.604 | 60.705 | +5.13% | +1.22% | 2.38x | 21.7 | 2026-12-28T16:48:39.654559+00:00 | Not calibrated | STRONG 85/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | RIVER/USD | 1.4325 | 79.818 | 72.070 | +7.63% | +1.67% | 0.94x | 11.2 | 2026-12-28T16:48:39.654559+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | AKE/USD | 0.00037021 | 55.494 | 47.599 | +4.70% | +1.62% | 0.98x | 33.3 | 2026-12-28T16:48:39.654559+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 86/100 | Do nothing | WATCH |
| 5 | ALGO/USD | 0.10324 | 51.821 | 46.392 | +1.01% | +0.63% | 1.23x | 4.8 | 2026-12-28T16:48:39.654559+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 6 | JTO/USD | 0.16526 | 39.265 | 39.319 | +2.17% | +0.41% | 0.79x | 13.3 | 2026-12-28T16:48:39.654559+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | SKY/USD | 0.04424 | 26.416 | 32.752 | +0.43% | -0.09% | 0.41x | 6.8 | 2026-12-28T16:48:39.654559+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 91.670 | 34.089 | +0.84% | 0.41x |
| 2 | RIVER/USD | 72.070 | 1.4325 | +1.67% | 0.94x |
| 3 | MON/USD | 60.705 | 0.00923 | +1.22% | 2.38x |
| 4 | AKE/USD | 47.599 | 0.00037021 | +1.62% | 0.98x |
| 5 | ALGO/USD | 46.392 | 0.10324 | +0.63% | 1.23x |
| 6 | JTO/USD | 39.319 | 0.16526 | +0.41% | 0.79x |
| 7 | SKY/USD | 32.752 | 0.04424 | -0.09% | 0.41x |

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

- Persisted scans: 5690; predictions: 54588; observations: 3436085.
- Matured sampled outcomes across 1/6/24/48h: 166581; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52339848065 · **Generation:** 5690 · **Legacy run:** 52339848065
**Main quote time:** 2026-12-28T16:48:43.152632+00:00 · **Legacy report time:** 2026-12-28T16:49:18.752026+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 34.089 | 89.93 | +0.84% | 0.41x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 2 | MON/USD ⭐ | 0.00923 | 80.60 | +1.22% | 2.38x | STRONG 95/100 | VERY_HIGH 72/100 | Watch |
| 3 | RIVER/USD | 1.4325 | 79.82 | +1.67% | 0.94x | MODERATE 65/100 | VERY_HIGH 73/100 | Watch |
| 4 | AKE/USD | 0.00037021 | 55.49 | +1.62% | 0.98x | MODERATE 48/100 | EXTREME 86/100 | Do nothing |
| 5 | ALGO/USD ⭐ | 0.10324 | 51.82 | +0.63% | 1.23x | STRONG 71/100 | HIGH 62/100 | Watch |
| 6 | JTO/USD | 0.16526 | 39.26 | +0.41% | 0.79x | MODERATE 45/100 | VERY_HIGH 80/100 | Watch |
| 7 | SKY/USD | 0.04424 | 26.42 | -0.09% | 0.41x | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00924 | 82.59 | +1.22% | 2.38x | 3989 | STRONG 96/100 | VERY_HIGH 72/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.10324 | 43.95 | +0.63% | 1.23x | 5430 | MODERATE 62/100 | HIGH 68/100 | Watch |

**Same-run overlap:** MON/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
