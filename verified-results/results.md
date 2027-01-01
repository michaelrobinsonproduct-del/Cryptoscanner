# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T16:46:56.649741+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53167356551
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7e14112aca45c0f69acb6195d36c77e9d7f2029d (atomic ledger/results publication)
**Ledger generation:** 6167 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.6679 | 96.740 | 96.814 | +6.83% | -0.92% | 1.45x | 6.4 | 2027-01-01T16:46:47.944716+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | HYPE/USD | 72.39 | 92.795 | 77.725 | +3.44% | +0.01% | 2.85x | 2.8 | 2027-01-01T16:46:47.944716+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.0039 | 90.685 | 83.543 | +6.21% | -0.33% | 1.88x | 10.3 | 2027-01-01T16:46:47.944716+00:00 | Not calibrated | MODERATE 60/100 | HIGH 67/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.78306 | 85.477 | 80.780 | +7.36% | +0.89% | 1.02x | 18.9 | 2027-01-01T16:46:47.944716+00:00 | Not calibrated | STRONG 73/100 | HIGH 68/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1182 | 83.073 | 71.017 | +6.29% | -0.59% | 15.00x | 8.5 | 2027-01-01T16:46:47.944716+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1292 | 81.268 | 72.403 | +5.73% | -1.23% | 3.99x | 15.5 | 2027-01-01T16:46:47.944716+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 7 | ZEC/USD | 1034.19 | 78.276 | 69.135 | +2.28% | -0.36% | 2.10x | 3.7 | 2027-01-01T16:46:47.944716+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 8 | TIA/USD | 0.2575 | 77.497 | 71.868 | +6.19% | -0.74% | 1.93x | 7.8 | 2027-01-01T16:46:47.944716+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 9 | SOL/USD | 60.59 | 76.216 | 64.254 | +1.44% | -0.61% | 2.60x | 1.7 | 2027-01-01T16:46:47.944716+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 10 | STRK/USD | 0.07988 | 65.609 | 73.858 | +3.55% | -1.53% | 0.94x | 11.3 | 2027-01-01T16:46:47.944716+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 11 | ADA/USD | 0.128873 | 64.249 | 75.641 | +3.43% | -0.58% | 0.15x | 6.8 | 2027-01-01T16:46:47.944716+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.04297 | 63.392 | 72.997 | +5.92% | -0.81% | 0.44x | 9.3 | 2027-01-01T16:46:47.944716+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 96.814 | 2.6679 | -0.92% | 1.45x |
| 2 | PUMP/USD | 83.543 | 0.0039 | -0.33% | 1.88x |
| 3 | DGAI/USD | 80.780 | 0.78306 | +0.89% | 1.02x |
| 4 | HYPE/USD | 77.725 | 72.39 | +0.01% | 2.85x |
| 5 | ADA/USD | 75.641 | 0.128873 | -0.58% | 0.15x |
| 6 | STRK/USD | 73.858 | 0.07988 | -1.53% | 0.94x |
| 7 | NIGHT/USD | 72.997 | 0.04297 | -0.81% | 0.44x |
| 8 | ENA/USD | 72.403 | 0.1292 | -1.23% | 3.99x |
| 9 | TIA/USD | 71.868 | 0.2575 | -0.74% | 1.93x |
| 10 | PONS/USD | 71.017 | 0.1182 | -0.59% | 15.00x |
| 11 | ZEC/USD | 69.135 | 1034.19 | -0.36% | 2.10x |
| 12 | SOL/USD | 64.254 | 60.59 | -0.61% | 2.60x |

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

- Persisted scans: 6167; predictions: 59895; observations: 3724642.
- Matured sampled outcomes across 1/6/24/48h: 186298; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1402 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53167356551 · **Generation:** 6167 · **Legacy run:** 53167356551
**Main quote time:** 2027-01-01T16:46:56.649741+00:00 · **Legacy report time:** 2027-01-01T16:47:30.022945+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.6679 | 96.74 | -0.92% | 1.45x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD | 72.39 | 92.79 | +0.01% | 2.85x | STRONG 91/100 | HIGH 55/100 | Watch |
| 3 | PUMP/USD | 0.0039 | 90.68 | -0.33% | 1.88x | MODERATE 60/100 | HIGH 67/100 | Watch |
| 4 | DGAI/USD ⭐ | 0.78306 | 85.48 | +0.89% | 1.02x | STRONG 83/100 | HIGH 68/100 | Watch |
| 5 | PONS/USD | 0.1182 | 83.07 | -0.59% | 15.00x | STRONG 72/100 | VERY_HIGH 73/100 | Watch |
| 6 | ENA/USD | 0.1292 | 81.27 | -1.23% | 3.99x | MODERATE 66/100 | VERY_HIGH 71/100 | Do nothing |
| 7 | ZEC/USD | 1034.19 | 78.28 | -0.36% | 2.10x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 8 | TIA/USD | 0.2575 | 77.50 | -0.74% | 1.93x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 9 | SOL/USD | 60.59 | 76.22 | -0.61% | 2.60x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 10 | STRK/USD | 0.07988 | 65.61 | -1.53% | 0.94x | WEAK 33/100 | VERY_HIGH 78/100 | Do nothing |
| 11 | ADA/USD | 0.128873 | 64.25 | -0.58% | 0.15x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 12 | NIGHT/USD | 0.04297 | 63.39 | -0.81% | 0.44x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.11105 | 85.91 | +0.68% | 4.32x | 4102 | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 2 | DGAI/USD ⭐ | 0.78025 | 81.88 | +0.89% | 1.02x | 37349 | STRONG 76/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
