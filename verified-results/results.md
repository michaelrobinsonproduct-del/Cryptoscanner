# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T21:47:12.276468+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53203658431
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c059bfc8ae30c7830e030b8a95b8d20b3bc5b8cb (atomic ledger/results publication)
**Ledger generation:** 6188 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 36.965 | 106.400 | 95.950 | +6.41% | -0.91% | 2.81x | 7.9 | 2027-01-01T21:47:03.857747+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | QNT/USD | 125.15 | 94.740 | 93.821 | +9.52% | -1.75% | 1.97x | 7.2 | 2027-01-01T21:47:03.857747+00:00 | Not calibrated | MODERATE 67/100 | HIGH 65/100 | Do nothing | WATCH |
| 3 | HYPE/USD | 71.09 | 75.890 | 63.994 | +1.59% | -0.59% | 2.48x | 4.2 | 2027-01-01T21:47:03.857747+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | DRIFT/USD | 0.006319 | 70.991 | 65.012 | +5.65% | -0.88% | 2.04x | 11.1 | 2027-01-01T21:47:03.857747+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.5868 | 69.421 | 77.382 | +3.58% | -0.20% | 0.31x | 5.4 | 2027-01-01T21:47:03.857747+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.75597 | 64.448 | 63.084 | +3.64% | +0.06% | 1.11x | 14.0 | 2027-01-01T21:47:03.857747+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 7 | USELESS/USD | 0.0981 | 54.822 | 41.591 | +1.02% | -0.35% | 3.02x | 11.2 | 2027-01-01T21:47:03.857747+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |
| 8 | MON/USD | 0.00877 | 53.778 | 38.207 | +1.27% | +0.11% | 4.51x | 11.4 | 2027-01-01T21:47:03.857747+00:00 | Not calibrated | MODERATE 67/100 | HIGH 66/100 | Watch | WATCH |
| 9 | TIA/USD | 0.2452 | 52.008 | 36.191 | +1.11% | +0.16% | 8.53x | 8.2 | 2027-01-01T21:47:03.857747+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.04164 | 50.352 | 53.125 | +2.64% | +0.02% | 0.71x | 2.4 | 2027-01-01T21:47:03.857747+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | ENA/USD | 0.1251 | 48.990 | 57.984 | +2.37% | -0.48% | 0.34x | 8.0 | 2027-01-01T21:47:03.857747+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | PEARL/USD | 1.4341 | 47.132 | 51.658 | +2.44% | +0.51% | 0.29x | 0.7 | 2027-01-01T21:47:03.857747+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.950 | 36.965 | -0.91% | 2.81x |
| 2 | QNT/USD | 93.821 | 125.15 | -1.75% | 1.97x |
| 3 | NEAR/USD | 77.382 | 2.5868 | -0.20% | 0.31x |
| 4 | DRIFT/USD | 65.012 | 0.006319 | -0.88% | 2.04x |
| 5 | HYPE/USD | 63.994 | 71.09 | -0.59% | 2.48x |
| 6 | DGAI/USD | 63.084 | 0.75597 | +0.06% | 1.11x |
| 7 | ENA/USD | 57.984 | 0.1251 | -0.48% | 0.34x |
| 8 | NIGHT/USD | 53.125 | 0.04164 | +0.02% | 0.71x |
| 9 | PEARL/USD | 51.658 | 1.4341 | +0.51% | 0.29x |
| 10 | USELESS/USD | 41.591 | 0.0981 | -0.35% | 3.02x |
| 11 | MON/USD | 38.207 | 0.00877 | +0.11% | 4.51x |
| 12 | TIA/USD | 36.191 | 0.2452 | +0.16% | 8.53x |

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

- Persisted scans: 6188; predictions: 60147; observations: 3737367.
- Matured sampled outcomes across 1/6/24/48h: 187280; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1408 (sampled only; not a success-rate estimate).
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

**Writer:** 53203658431 · **Generation:** 6188 · **Legacy run:** 53203658431
**Main quote time:** 2027-01-01T21:47:12.276468+00:00 · **Legacy report time:** 2027-01-01T21:47:55.474345+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 36.965 | 106.40 | -0.91% | 2.81x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | QNT/USD | 125.15 | 94.74 | -1.75% | 1.97x | MODERATE 67/100 | HIGH 65/100 | Do nothing |
| 3 | HYPE/USD | 71.09 | 75.89 | -0.59% | 2.48x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | DRIFT/USD | 0.006319 | 70.99 | -0.88% | 2.04x | MODERATE 60/100 | VERY_HIGH 79/100 | Watch |
| 5 | NEAR/USD | 2.5868 | 69.42 | -0.20% | 0.31x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 6 | DGAI/USD ⭐ | 0.75597 | 64.45 | +0.06% | 1.11x | MODERATE 62/100 | HIGH 68/100 | Watch |
| 7 | USELESS/USD | 0.0981 | 54.82 | -0.35% | 3.02x | MODERATE 52/100 | HIGH 67/100 | Watch |
| 8 | MON/USD | 0.00877 | 53.78 | +0.11% | 4.51x | MODERATE 67/100 | HIGH 66/100 | Watch |
| 9 | TIA/USD | 0.2452 | 52.01 | +0.16% | 8.53x | STRONG 71/100 | HIGH 60/100 | Watch |
| 10 | NIGHT/USD | 0.04164 | 50.35 | +0.02% | 0.71x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |
| 11 | ENA/USD | 0.1251 | 48.99 | -0.48% | 0.34x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | PEARL/USD | 1.4341 | 47.13 | +0.51% | 0.29x | MODERATE 54/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.75595 | 75.04 | +0.06% | 1.11x | 37185 | MODERATE 63/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
