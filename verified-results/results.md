# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T22:47:21.317002+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53210721542
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1e7aff65d7cd15aa64a288477d9b36679d6005e2 (atomic ledger/results publication)
**Ledger generation:** 6192 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | QNT/USD | 120.28 | 93.065 | 86.409 | +5.26% | -1.20% | 2.27x | 10.8 | 2027-01-01T22:47:14.185729+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | VVV/USD | 36.78 | 80.584 | 90.436 | +5.88% | -1.07% | 0.55x | 11.4 | 2027-01-01T22:47:14.185729+00:00 | Not calibrated | WEAK 40/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | NEAR/USD | 2.573 | 78.832 | 72.912 | +3.03% | -0.60% | 1.89x | 6.6 | 2027-01-01T22:47:14.185729+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1242 | 61.383 | 53.543 | +1.64% | -1.43% | 3.20x | 8.1 | 2027-01-01T22:47:14.185729+00:00 | Not calibrated | MODERATE 61/100 | HIGH 65/100 | Do nothing | WATCH |
| 5 | DGAI/USD | 0.75304 | 58.852 | 61.151 | +3.24% | -0.66% | 1.10x | 12.4 | 2027-01-01T22:47:14.185729+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | HYPE/USD | 71.01 | 58.488 | 64.598 | +1.47% | -0.48% | 0.63x | 1.4 | 2027-01-01T22:47:14.185729+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | DRIFT/USD | 0.006289 | 52.639 | 57.390 | +5.15% | -0.71% | 0.88x | 19.1 | 2027-01-01T22:47:14.185729+00:00 | Not calibrated | WEAK 26/100 | EXTREME 86/100 | Do nothing | WATCH |
| 8 | NIGHT/USD | 0.04111 | 50.090 | 42.727 | +1.33% | -0.84% | 2.16x | 4.9 | 2027-01-01T22:47:14.185729+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 9 | ONDO/USD | 0.13525 | 42.523 | 33.306 | +0.68% | -0.92% | 2.38x | 11.1 | 2027-01-01T22:47:14.185729+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 10 | MON/USD | 0.00874 | 39.255 | 29.930 | +0.92% | -1.14% | 29.58x | 22.9 | 2027-01-01T22:47:14.185729+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | USELESS/USD | 0.09757 | 29.362 | 34.876 | +0.47% | -1.12% | 1.01x | 17.4 | 2027-01-01T22:47:14.185729+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 12 | TIA/USD | 0.2433 | 23.006 | 32.628 | +0.33% | -1.70% | 0.89x | 4.1 | 2027-01-01T22:47:14.185729+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 77/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 90.436 | 36.78 | -1.07% | 0.55x |
| 2 | QNT/USD | 86.409 | 120.28 | -1.20% | 2.27x |
| 3 | NEAR/USD | 72.912 | 2.573 | -0.60% | 1.89x |
| 4 | HYPE/USD | 64.598 | 71.01 | -0.48% | 0.63x |
| 5 | DGAI/USD | 61.151 | 0.75304 | -0.66% | 1.10x |
| 6 | DRIFT/USD | 57.390 | 0.006289 | -0.71% | 0.88x |
| 7 | ENA/USD | 53.543 | 0.1242 | -1.43% | 3.20x |
| 8 | NIGHT/USD | 42.727 | 0.04111 | -0.84% | 2.16x |
| 9 | USELESS/USD | 34.876 | 0.09757 | -1.12% | 1.01x |
| 10 | ONDO/USD | 33.306 | 0.13525 | -0.92% | 2.38x |
| 11 | TIA/USD | 32.628 | 0.2433 | -1.70% | 0.89x |
| 12 | MON/USD | 29.930 | 0.00874 | -1.14% | 29.58x |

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

- Persisted scans: 6192; predictions: 60195; observations: 3739791.
- Matured sampled outcomes across 1/6/24/48h: 187454; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 53210721542 · **Generation:** 6192 · **Legacy run:** 53210721542
**Main quote time:** 2027-01-01T22:47:21.317002+00:00 · **Legacy report time:** 2027-01-01T22:48:04.605512+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD | 120.28 | 93.06 | -1.20% | 2.27x | STRONG 72/100 | VERY_HIGH 71/100 | Watch |
| 2 | VVV/USD | 36.78 | 80.58 | -1.07% | 0.55x | WEAK 40/100 | EXTREME 86/100 | Do nothing |
| 3 | NEAR/USD | 2.573 | 78.83 | -0.60% | 1.89x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 4 | ENA/USD | 0.1242 | 61.38 | -1.43% | 3.20x | MODERATE 61/100 | HIGH 65/100 | Do nothing |
| 5 | DGAI/USD | 0.75304 | 58.85 | -0.66% | 1.10x | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | HYPE/USD | 71.01 | 58.49 | -0.48% | 0.63x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | DRIFT/USD | 0.006289 | 52.64 | -0.71% | 0.88x | WEAK 26/100 | EXTREME 86/100 | Do nothing |
| 8 | NIGHT/USD | 0.04111 | 50.09 | -0.84% | 2.16x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 9 | ONDO/USD | 0.13525 | 42.52 | -0.92% | 2.38x | MODERATE 46/100 | VERY_HIGH 72/100 | Watch |
| 10 | MON/USD | 0.00874 | 39.26 | -1.14% | 29.58x | WEAK 40/100 | VERY_HIGH 82/100 | Watch |
| 11 | USELESS/USD | 0.09757 | 29.36 | -1.12% | 1.01x | WEAK 20/100 | VERY_HIGH 78/100 | Do nothing |
| 12 | TIA/USD | 0.2433 | 23.01 | -1.70% | 0.89x | WEAK 17/100 | VERY_HIGH 77/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
