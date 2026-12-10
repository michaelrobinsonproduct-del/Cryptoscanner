# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T11:39:36.716894+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48536768664
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c123cc64a384478aec5a5eb3365e9037e44b2319 (atomic ledger/results publication)
**Ledger generation:** 3671 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 578; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.694 | 91.402 | 74.710 | +3.38% | +0.34% | 5.72x | 6.6 | 2026-12-10T11:39:30.778515+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | FET/USD | 0.0899 | 69.861 | 56.810 | +3.45% | +1.36% | 1.63x | 22.2 | 2026-12-10T11:39:30.778515+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 3 | DOT/USD | 0.5431 | 69.291 | 53.462 | +0.85% | +0.17% | 3.89x | 1.8 | 2026-12-10T11:39:30.778515+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | CAP/USD | 0.094598 | 58.758 | 32.212 | +1.57% | +2.46% | 2.42x | 41.6 | 2026-12-10T11:39:30.778515+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 5 | TAO/USD | 150.8234 | 57.192 | 54.950 | +0.47% | +0.06% | 1.19x | 6.6 | 2026-12-10T11:39:30.778515+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XDC/USD | 0.02439 | 49.670 | 36.302 | +1.92% | -0.33% | 4.37x | 20.5 | 2026-12-10T11:39:30.778515+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.478 | 47.694 | 47.857 | +2.74% | +0.55% | 0.71x | 8.1 | 2026-12-10T11:39:30.778515+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | AAVE/USD | 93.07 | 40.020 | 51.682 | +0.44% | -0.47% | 0.07x | 6.4 | 2026-12-10T11:39:30.778515+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 74.710 | 25.694 | +0.34% | 5.72x |
| 2 | FET/USD | 56.810 | 0.0899 | +1.36% | 1.63x |
| 3 | TAO/USD | 54.950 | 150.8234 | +0.06% | 1.19x |
| 4 | DOT/USD | 53.462 | 0.5431 | +0.17% | 3.89x |
| 5 | AAVE/USD | 51.682 | 93.07 | -0.47% | 0.07x |
| 6 | PEARL/USD | 47.857 | 1.478 | +0.55% | 0.71x |
| 7 | XDC/USD | 36.302 | 0.02439 | -0.33% | 4.37x |
| 8 | CAP/USD | 32.212 | 0.094598 | +2.46% | 2.42x |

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

- Persisted scans: 3671; predictions: 34465; observations: 2223760.
- Matured sampled outcomes across 1/6/24/48h: 97224; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48536768664 · **Generation:** 3671 · **Legacy run:** 48536768664
**Main quote time:** 2026-12-10T11:39:36.716894+00:00 · **Legacy report time:** 2026-12-10T11:40:20.419195+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 25.694 | 91.40 | +0.34% | 5.72x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | FET/USD ⭐ | 0.0899 | 69.86 | +1.36% | 1.63x | STRONG 80/100 | HIGH 67/100 | Consider small entry |
| 3 | DOT/USD ⭐ | 0.5431 | 69.29 | +0.17% | 3.89x | STRONG 90/100 | HIGH 55/100 | Watch |
| 4 | CAP/USD ⭐ | 0.094598 | 58.76 | +2.46% | 2.42x | STRONG 79/100 | VERY_HIGH 77/100 | Watch |
| 5 | TAO/USD | 150.8234 | 57.19 | +0.06% | 1.19x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 6 | XDC/USD | 0.02439 | 49.67 | -0.33% | 4.37x | MODERATE 45/100 | VERY_HIGH 78/100 | Watch |
| 7 | PEARL/USD | 1.478 | 47.69 | +0.55% | 0.71x | MODERATE 54/100 | VERY_HIGH 75/100 | Watch |
| 8 | AAVE/USD | 93.07 | 40.02 | -0.47% | 0.07x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRN/USD | 0.122675 | 87.82 | +0.74% | 1.33x | 29720 | STRONG 79/100 | HIGH 67/100 | Watch |
| 2 | VVV/USD ⭐ | 25.698 | 79.23 | +0.21% | 1.32x | 11566 | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | FET/USD ⭐ | 0.0899 | 75.99 | +0.56% | 1.66x | 6624 | STRONG 83/100 | HIGH 67/100 | Consider small entry |
| 4 | CAP/USD ⭐ | 0.094798 | 60.09 | +0.97% | 2.63x | 16978 | STRONG 85/100 | HIGH 67/100 | Consider small entry |
| 5 | DOT/USD ⭐ | 0.5431 | 59.37 | +0.15% | 3.27x | 10291 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, FET/USD, DOT/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
