# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T23:32:09.617828+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53215910568
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2377b51b4fc9829b715e306324cd1d352e41a856 (atomic ledger/results publication)
**Ledger generation:** 6195 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 36.375 | 81.883 | 82.347 | +4.71% | -0.61% | 1.26x | 11.3 | 2027-01-01T23:32:05.036980+00:00 | Not calibrated | MODERATE 46/100 | HIGH 67/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.5798 | 75.734 | 76.187 | +3.30% | -0.01% | 0.96x | 3.9 | 2027-01-01T23:32:05.036980+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 3 | QNT/USD | 119.44 | 72.581 | 81.642 | +4.52% | -0.34% | 0.26x | 10.1 | 2027-01-01T23:32:05.036980+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | HYPE/USD | 70.37 | 60.196 | 57.481 | +0.56% | -0.38% | 1.46x | 2.8 | 2027-01-01T23:32:05.036980+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.75428 | 60.003 | 57.973 | +3.41% | -0.03% | 1.22x | 21.3 | 2027-01-01T23:32:05.036980+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 6 | NIGHT/USD | 0.04086 | 51.203 | 39.858 | +0.71% | -0.73% | 3.19x | 2.4 | 2027-01-01T23:32:05.036980+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 7 | MON/USD | 0.00872 | 36.166 | 34.067 | +0.69% | +0.11% | 1.15x | 11.5 | 2027-01-01T23:32:05.036980+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | ENA/USD | 0.123 | 32.619 | 42.435 | +0.65% | -0.16% | 0.10x | 16.3 | 2027-01-01T23:32:05.036980+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | SKY/USD | 0.04261 | 23.943 | 36.718 | +0.85% | -0.77% | 0.11x | 2.3 | 2027-01-01T23:32:05.036980+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 82.347 | 36.375 | -0.61% | 1.26x |
| 2 | QNT/USD | 81.642 | 119.44 | -0.34% | 0.26x |
| 3 | NEAR/USD | 76.187 | 2.5798 | -0.01% | 0.96x |
| 4 | DGAI/USD | 57.973 | 0.75428 | -0.03% | 1.22x |
| 5 | HYPE/USD | 57.481 | 70.37 | -0.38% | 1.46x |
| 6 | ENA/USD | 42.435 | 0.123 | -0.16% | 0.10x |
| 7 | NIGHT/USD | 39.858 | 0.04086 | -0.73% | 3.19x |
| 8 | SKY/USD | 36.718 | 0.04261 | -0.77% | 0.11x |
| 9 | MON/USD | 34.067 | 0.00872 | +0.11% | 1.15x |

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

- Persisted scans: 6195; predictions: 60223; observations: 3741609.
- Matured sampled outcomes across 1/6/24/48h: 187619; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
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

**Writer:** 53215910568 · **Generation:** 6195 · **Legacy run:** 53215910568
**Main quote time:** 2027-01-01T23:32:09.617828+00:00 · **Legacy report time:** 2027-01-01T23:33:00.018825+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 36.375 | 81.88 | -0.61% | 1.26x | MODERATE 46/100 | HIGH 67/100 | Watch |
| 2 | NEAR/USD | 2.5798 | 75.73 | -0.01% | 0.96x | WEAK 43/100 | HIGH 68/100 | Watch |
| 3 | QNT/USD | 119.44 | 72.58 | -0.34% | 0.26x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 4 | HYPE/USD | 70.37 | 60.20 | -0.38% | 1.46x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 5 | DGAI/USD | 0.75428 | 60.00 | -0.03% | 1.22x | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing |
| 6 | NIGHT/USD | 0.04086 | 51.20 | -0.73% | 3.19x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 7 | MON/USD ⭐ | 0.00872 | 36.17 | +0.11% | 1.15x | MODERATE 48/100 | VERY_HIGH 73/100 | Watch |
| 8 | ENA/USD | 0.123 | 32.62 | -0.16% | 0.10x | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | SKY/USD | 0.04261 | 23.94 | -0.77% | 0.11x | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FARTCOIN/USD | 0.06734 | 89.63 | +1.21% | 1.25x | 7493 | STRONG 75/100 | HIGH 61/100 | Watch |
| 2 | PEARL/USD | 1.4357 | 68.63 | +1.62% | 3.72x | 6640 | STRONG 79/100 | VERY_HIGH 72/100 | Watch |
| 3 | MON/USD ⭐ | 0.00872 | 34.23 | +0.11% | 1.15x | 3521 | MODERATE 47/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
