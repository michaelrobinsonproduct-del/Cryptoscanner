# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T22:02:15.923047+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53205408933
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d2ec3b8bf9e503ffeb0e5dc4ed6fd1758b7f66ea (atomic ledger/results publication)
**Ledger generation:** 6189 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | QNT/USD | 123.11 | 97.861 | 86.575 | +7.74% | -0.74% | 2.72x | 22.0 | 2027-01-01T22:02:08.913281+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | VVV/USD | 37.314 | 94.745 | 95.440 | +7.42% | +0.71% | 0.58x | 9.1 | 2027-01-01T22:02:08.913281+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | DRIFT/USD | 0.00635 | 81.471 | 64.652 | +6.17% | +0.36% | 7.61x | 18.9 | 2027-01-01T22:02:08.913281+00:00 | Not calibrated | STRONG 91/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.5972 | 74.027 | 79.730 | +4.00% | +0.63% | 0.11x | 6.5 | 2027-01-01T22:02:08.913281+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | HYPE/USD | 71.39 | 64.968 | 67.703 | +2.01% | +0.20% | 0.63x | 2.8 | 2027-01-01T22:02:08.913281+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.76073 | 62.797 | 63.322 | +4.30% | +0.15% | 0.87x | 22.9 | 2027-01-01T22:02:08.913281+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1259 | 58.846 | 62.706 | +3.03% | +0.56% | 0.33x | 7.9 | 2027-01-01T22:02:08.913281+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SKY/USD | 0.04315 | 49.048 | 44.472 | +2.13% | +0.07% | 1.42x | 4.6 | 2027-01-01T22:02:08.913281+00:00 | Not calibrated | MODERATE 60/100 | HIGH 60/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.04175 | 48.302 | 55.015 | +2.91% | +0.24% | 0.21x | 2.4 | 2027-01-01T22:02:08.913281+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | PONS/USD | 0.1129 | 43.817 | 37.046 | +1.53% | +0.09% | 1.63x | 8.9 | 2027-01-01T22:02:08.913281+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 11 | FET/USD | 0.0712 | 43.707 | 27.294 | +0.28% | +0.28% | 3.95x | 14.1 | 2027-01-01T22:02:08.913281+00:00 | Not calibrated | STRONG 72/100 | HIGH 66/100 | Watch | WATCH |
| 12 | DRV/USD | 0.32864 | 34.814 | 24.573 | +0.37% | +0.17% | 1.94x | 20.1 | 2027-01-01T22:02:08.913281+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 72/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.440 | 37.314 | +0.71% | 0.58x |
| 2 | QNT/USD | 86.575 | 123.11 | -0.74% | 2.72x |
| 3 | NEAR/USD | 79.730 | 2.5972 | +0.63% | 0.11x |
| 4 | HYPE/USD | 67.703 | 71.39 | +0.20% | 0.63x |
| 5 | DRIFT/USD | 64.652 | 0.00635 | +0.36% | 7.61x |
| 6 | DGAI/USD | 63.322 | 0.76073 | +0.15% | 0.87x |
| 7 | ENA/USD | 62.706 | 0.1259 | +0.56% | 0.33x |
| 8 | NIGHT/USD | 55.015 | 0.04175 | +0.24% | 0.21x |
| 9 | SKY/USD | 44.472 | 0.04315 | +0.07% | 1.42x |
| 10 | PONS/USD | 37.046 | 0.1129 | +0.09% | 1.63x |
| 11 | FET/USD | 27.294 | 0.0712 | +0.28% | 3.95x |
| 12 | DRV/USD | 24.573 | 0.32864 | +0.17% | 1.94x |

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

- Persisted scans: 6189; predictions: 60159; observations: 3737973.
- Matured sampled outcomes across 1/6/24/48h: 187325; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1408 (sampled only; not a success-rate estimate).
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

**Writer:** 53205408933 · **Generation:** 6189 · **Legacy run:** 53205408933
**Main quote time:** 2027-01-01T22:02:15.923047+00:00 · **Legacy report time:** 2027-01-01T22:02:57.008261+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD | 123.11 | 97.86 | -0.74% | 2.72x | MODERATE 69/100 | VERY_HIGH 73/100 | Watch |
| 2 | VVV/USD | 37.314 | 94.74 | +0.71% | 0.58x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 3 | DRIFT/USD ⭐ | 0.00635 | 81.47 | +0.36% | 7.61x | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 4 | NEAR/USD | 2.5972 | 74.03 | +0.63% | 0.11x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 5 | HYPE/USD | 71.39 | 64.97 | +0.20% | 0.63x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 6 | DGAI/USD | 0.76073 | 62.80 | +0.15% | 0.87x | WEAK 41/100 | VERY_HIGH 74/100 | Watch |
| 7 | ENA/USD | 0.1259 | 58.85 | +0.56% | 0.33x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 8 | SKY/USD ⭐ | 0.04315 | 49.05 | +0.07% | 1.42x | STRONG 70/100 | HIGH 60/100 | Watch |
| 9 | NIGHT/USD | 0.04175 | 48.30 | +0.24% | 0.21x | MODERATE 54/100 | VERY_HIGH 75/100 | Watch |
| 10 | PONS/USD | 0.1129 | 43.82 | +0.09% | 1.63x | MODERATE 57/100 | HIGH 67/100 | Watch |
| 11 | FET/USD | 0.0712 | 43.71 | +0.28% | 3.95x | STRONG 72/100 | HIGH 66/100 | Watch |
| 12 | DRV/USD | 0.32864 | 34.81 | +0.17% | 1.94x | WEAK 42/100 | VERY_HIGH 72/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DRIFT/USD ⭐ | 0.00635 | 82.04 | +0.36% | 7.61x | 5472 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | SKY/USD ⭐ | 0.04315 | 52.92 | +0.07% | 1.42x | 2233 | STRONG 71/100 | HIGH 60/100 | Watch |

**Same-run overlap:** DRIFT/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
