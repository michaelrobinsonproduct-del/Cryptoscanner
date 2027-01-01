# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T08:45:54.861674+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53114336349
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c8d3d5abcb292f587fd28149220cb00dc4d585c7 (atomic ledger/results publication)
**Ledger generation:** 6134 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DRIFT/USD | 0.006678 | 78.753 | 75.567 | +11.65% | -0.24% | 1.44x | 1.5 | 2027-01-01T08:45:48.230348+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.5888 | 77.669 | 78.910 | +3.66% | +0.45% | 0.65x | 3.5 | 2027-01-01T08:45:48.230348+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.04283 | 76.732 | 80.573 | +5.57% | +0.05% | 0.59x | 14.0 | 2027-01-01T08:45:48.230348+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | FARTCOIN/USD | 0.06292 | 71.277 | 73.085 | +5.50% | -0.66% | 1.15x | 11.1 | 2027-01-01T08:45:48.230348+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | TAO/USD | 153.7884 | 70.889 | 59.392 | +0.84% | -0.22% | 2.26x | 3.0 | 2027-01-01T08:45:48.230348+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 6 | STRK/USD | 0.07884 | 69.664 | 62.176 | +2.20% | +0.00% | 1.75x | 16.5 | 2027-01-01T08:45:48.230348+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ZEC/USD | 1021.42 | 69.093 | 60.809 | +1.02% | -0.07% | 1.86x | 2.6 | 2027-01-01T08:45:48.230348+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SOL/USD | 60.2 | 68.557 | 59.677 | +0.79% | +0.22% | 1.78x | 1.7 | 2027-01-01T08:45:48.230348+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 9 | MON/USD | 0.00908 | 65.244 | 66.917 | +4.85% | +0.00% | 0.83x | 11.0 | 2027-01-01T08:45:48.230348+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5304 | 62.823 | 48.952 | +1.71% | -0.23% | 6.97x | 1.9 | 2027-01-01T08:45:48.230348+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XDG/USD | 0.046379 | 60.328 | 51.414 | +0.68% | +0.05% | 1.87x | 0.3 | 2027-01-01T08:45:48.230348+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04325 | 57.725 | 42.725 | +0.49% | +0.00% | 3.57x | 2.3 | 2027-01-01T08:45:48.230348+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 80.573 | 0.04283 | +0.05% | 0.59x |
| 2 | NEAR/USD | 78.910 | 2.5888 | +0.45% | 0.65x |
| 3 | DRIFT/USD | 75.567 | 0.006678 | -0.24% | 1.44x |
| 4 | FARTCOIN/USD | 73.085 | 0.06292 | -0.66% | 1.15x |
| 5 | MON/USD | 66.917 | 0.00908 | +0.00% | 0.83x |
| 6 | STRK/USD | 62.176 | 0.07884 | +0.00% | 1.75x |
| 7 | ZEC/USD | 60.809 | 1021.42 | -0.07% | 1.86x |
| 8 | SOL/USD | 59.677 | 60.2 | +0.22% | 1.78x |
| 9 | TAO/USD | 59.392 | 153.7884 | -0.22% | 2.26x |
| 10 | XDG/USD | 51.414 | 0.046379 | +0.05% | 1.87x |
| 11 | DOT/USD | 48.952 | 0.5304 | -0.23% | 6.97x |
| 12 | HBAR/USD | 42.725 | 0.04325 | +0.00% | 3.57x |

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

- Persisted scans: 6134; predictions: 59499; observations: 3704646.
- Matured sampled outcomes across 1/6/24/48h: 184577; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1395 (sampled only; not a success-rate estimate).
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

**Writer:** 53114336349 · **Generation:** 6134 · **Legacy run:** 53114336349
**Main quote time:** 2027-01-01T08:45:54.861674+00:00 · **Legacy report time:** 2027-01-01T08:46:26.048004+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DRIFT/USD | 0.006678 | 78.75 | -0.24% | 1.44x | MODERATE 59/100 | VERY_HIGH 73/100 | Watch |
| 2 | NEAR/USD | 2.5888 | 77.67 | +0.45% | 0.65x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 3 | NIGHT/USD | 0.04283 | 76.73 | +0.05% | 0.59x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 4 | FARTCOIN/USD | 0.06292 | 71.28 | -0.66% | 1.15x | WEAK 41/100 | VERY_HIGH 74/100 | Watch |
| 5 | TAO/USD | 153.7884 | 70.89 | -0.22% | 2.26x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 6 | STRK/USD | 0.07884 | 69.66 | +0.00% | 1.75x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 7 | ZEC/USD | 1021.42 | 69.09 | -0.07% | 1.86x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 8 | SOL/USD ⭐ | 60.2 | 68.56 | +0.22% | 1.78x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 9 | MON/USD | 0.00908 | 65.24 | +0.00% | 0.83x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 10 | DOT/USD | 0.5304 | 62.82 | -0.23% | 6.97x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 11 | XDG/USD | 0.046379 | 60.33 | +0.05% | 1.87x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 12 | HBAR/USD | 0.04325 | 57.73 | +0.00% | 3.57x | STRONG 74/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 60.21 | 62.09 | +0.22% | 1.78x | 33675 | STRONG 86/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
