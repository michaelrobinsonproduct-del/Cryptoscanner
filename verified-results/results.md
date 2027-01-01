# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T18:03:06.208515+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53176474389
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fcd938fc65ef706800cb5c5fd842046fca937daf (atomic ledger/results publication)
**Ledger generation:** 6172 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 38.758 | 98.455 | 93.619 | +11.57% | +0.67% | 1.15x | 10.3 | 2027-01-01T18:02:57.844821+00:00 | Not calibrated | STRONG 79/100 | HIGH 68/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.7046 | 91.432 | 97.226 | +8.30% | -0.58% | 0.71x | 5.5 | 2027-01-01T18:02:57.844821+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | HYPE/USD | 73.25 | 82.972 | 87.027 | +4.67% | -0.11% | 0.65x | 1.4 | 2027-01-01T18:02:57.844821+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.77833 | 76.616 | 79.881 | +6.71% | -0.56% | 0.95x | 20.3 | 2027-01-01T18:02:57.844821+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | DRIFT/USD | 0.006554 | 76.222 | 75.532 | +9.58% | +0.17% | 0.98x | 1.5 | 2027-01-01T18:02:57.844821+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | ADA/USD | 0.128451 | 71.043 | 74.621 | +3.09% | -0.58% | 0.93x | 4.0 | 2027-01-01T18:02:57.844821+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1311 | 70.960 | 77.637 | +7.28% | +0.15% | 0.26x | 15.3 | 2027-01-01T18:02:57.844821+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ZEC/USD | 1049.42 | 70.416 | 79.077 | +3.79% | -0.29% | 0.28x | 4.9 | 2027-01-01T18:02:57.844821+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | LIGHTER/USD | 2.573 | 69.812 | 74.390 | +6.37% | +0.35% | 0.37x | 11.7 | 2027-01-01T18:02:57.844821+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | TIA/USD | 0.2574 | 66.856 | 73.525 | +6.14% | -0.54% | 0.60x | 3.9 | 2027-01-01T18:02:57.844821+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | QNT/USD | 120.62 | 65.822 | 73.621 | +5.56% | -0.64% | 0.54x | 6.6 | 2027-01-01T18:02:57.844821+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | SOL/USD | 60.89 | 63.316 | 67.773 | +1.94% | -0.23% | 0.67x | 1.6 | 2027-01-01T18:02:57.844821+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.226 | 2.7046 | -0.58% | 0.71x |
| 2 | VVV/USD | 93.619 | 38.758 | +0.67% | 1.15x |
| 3 | HYPE/USD | 87.027 | 73.25 | -0.11% | 0.65x |
| 4 | DGAI/USD | 79.881 | 0.77833 | -0.56% | 0.95x |
| 5 | ZEC/USD | 79.077 | 1049.42 | -0.29% | 0.28x |
| 6 | ENA/USD | 77.637 | 0.1311 | +0.15% | 0.26x |
| 7 | DRIFT/USD | 75.532 | 0.006554 | +0.17% | 0.98x |
| 8 | ADA/USD | 74.621 | 0.128451 | -0.58% | 0.93x |
| 9 | LIGHTER/USD | 74.390 | 2.573 | +0.35% | 0.37x |
| 10 | QNT/USD | 73.621 | 120.62 | -0.64% | 0.54x |
| 11 | TIA/USD | 73.525 | 0.2574 | -0.54% | 0.60x |
| 12 | SOL/USD | 67.773 | 60.89 | -0.23% | 0.67x |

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

- Persisted scans: 6172; predictions: 59955; observations: 3727672.
- Matured sampled outcomes across 1/6/24/48h: 186585; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1404 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53176474389 · **Generation:** 6172 · **Legacy run:** 53176474389
**Main quote time:** 2027-01-01T18:03:06.208515+00:00 · **Legacy report time:** 2027-01-01T18:03:43.545984+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 38.758 | 98.45 | +0.67% | 1.15x | STRONG 89/100 | HIGH 68/100 | Watch |
| 2 | NEAR/USD | 2.7046 | 91.43 | -0.58% | 0.71x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 3 | HYPE/USD | 73.25 | 82.97 | -0.11% | 0.65x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 4 | DGAI/USD | 0.77833 | 76.62 | -0.56% | 0.95x | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | DRIFT/USD | 0.006554 | 76.22 | +0.17% | 0.98x | MODERATE 58/100 | VERY_HIGH 74/100 | Watch |
| 6 | ADA/USD | 0.128451 | 71.04 | -0.58% | 0.93x | WEAK 41/100 | HIGH 68/100 | Watch |
| 7 | ENA/USD | 0.1311 | 70.96 | +0.15% | 0.26x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 8 | ZEC/USD | 1049.42 | 70.42 | -0.29% | 0.28x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 9 | LIGHTER/USD | 2.573 | 69.81 | +0.35% | 0.37x | MODERATE 60/100 | VERY_HIGH 81/100 | Watch |
| 10 | TIA/USD | 0.2574 | 66.86 | -0.54% | 0.60x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |
| 11 | QNT/USD | 120.62 | 65.82 | -0.64% | 0.54x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 12 | SOL/USD | 60.89 | 63.32 | -0.23% | 0.67x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 38.73 | 90.02 | +0.67% | 1.15x | 10211 | STRONG 90/100 | HIGH 62/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
