# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T17:08:46.397630+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46287538331
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 2463cdf1d7d512b6428033931749d7eb2c8b072c (atomic ledger/results publication)
**Ledger generation:** 2329 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.0551 | 98.282 | 81.080 | +4.63% | +0.88% | 2.28x | 12.7 | 2026-11-29T17:08:39.993110+00:00 | Not calibrated | STRONG 99/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 746.39 | 79.823 | 78.753 | +3.78% | +1.34% | 0.44x | 5.4 | 2026-11-29T17:08:39.993110+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | HYPE/USD | 65.52 | 79.610 | 85.487 | +4.46% | +0.24% | 0.29x | 1.5 | 2026-11-29T17:08:39.993110+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XRP/USD | 0.9475 | 75.927 | 60.357 | +0.88% | +0.11% | 3.30x | 1.6 | 2026-11-29T17:08:39.993110+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 5 | LINK/USD | 9.22107 | 72.452 | 58.425 | +2.00% | -0.19% | 2.54x | 1.3 | 2026-11-29T17:08:39.993110+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0581223 | 72.244 | 64.559 | +2.50% | +0.01% | 1.76x | 3.3 | 2026-11-29T17:08:39.993110+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 7 | OP/USD | 0.0717 | 69.869 | 63.600 | +5.13% | +0.70% | 1.28x | 14.0 | 2026-11-29T17:08:39.993110+00:00 | Not calibrated | MODERATE 65/100 | HIGH 66/100 | Watch | WATCH |
| 8 | TAO/USD | 186.283 | 67.963 | 66.513 | +2.46% | +0.68% | 0.80x | 6.3 | 2026-11-29T17:08:39.993110+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 9 | SOL/USD | 72.05 | 65.637 | 69.899 | +2.23% | +0.03% | 0.56x | 1.4 | 2026-11-29T17:08:39.993110+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | PUMP/USD | 0.002663 | 64.098 | 64.929 | +4.88% | +0.83% | 0.50x | 7.5 | 2026-11-29T17:08:39.993110+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.5e-06 | 59.705 | 68.922 | +3.67% | -0.60% | 0.38x | 5.7 | 2026-11-29T17:08:39.993110+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XBT/USD | 60000 | 59.314 | 62.978 | +1.14% | +0.10% | 0.59x | 0.0 | 2026-11-29T17:08:39.993110+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 85.487 | 65.52 | +0.24% | 0.29x |
| 2 | NIGHT/USD | 81.080 | 0.0551 | +0.88% | 2.28x |
| 3 | ZEC/USD | 78.753 | 746.39 | +1.34% | 0.44x |
| 4 | SOL/USD | 69.899 | 72.05 | +0.03% | 0.56x |
| 5 | PEPE/USD | 68.922 | 3.5e-06 | -0.60% | 0.38x |
| 6 | TAO/USD | 66.513 | 186.283 | +0.68% | 0.80x |
| 7 | PUMP/USD | 64.929 | 0.002663 | +0.83% | 0.50x |
| 8 | XDG/USD | 64.559 | 0.0581223 | +0.01% | 1.76x |
| 9 | OP/USD | 63.600 | 0.0717 | +0.70% | 1.28x |
| 10 | XBT/USD | 62.978 | 60000 | +0.10% | 0.59x |
| 11 | XRP/USD | 60.357 | 0.9475 | +0.11% | 3.30x |
| 12 | LINK/USD | 58.425 | 9.22107 | -0.19% | 2.54x |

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

- Persisted scans: 2329; predictions: 20361; observations: 1410775.
- Matured sampled outcomes across 1/6/24/48h: 51635; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 160 (sampled only; not a success-rate estimate).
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

**Writer:** 46287538331 · **Generation:** 2329 · **Legacy run:** 46287538331
**Main quote time:** 2026-11-29T17:08:46.397630+00:00 · **Legacy report time:** 2026-11-29T17:09:35.773201+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.0551 | 98.28 | +0.88% | 2.28x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ZEC/USD | 746.39 | 79.82 | +1.34% | 0.44x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 3 | HYPE/USD | 65.52 | 79.61 | +0.24% | 0.29x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 4 | XRP/USD | 0.9475 | 75.93 | +0.11% | 3.30x | STRONG 83/100 | HIGH 55/100 | Watch |
| 5 | LINK/USD | 9.22107 | 72.45 | -0.19% | 2.54x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 6 | XDG/USD | 0.0581223 | 72.24 | +0.01% | 1.76x | STRONG 71/100 | HIGH 55/100 | Watch |
| 7 | OP/USD ⭐ | 0.0717 | 69.87 | +0.70% | 1.28x | STRONG 75/100 | HIGH 66/100 | Watch |
| 8 | TAO/USD | 186.283 | 67.96 | +0.68% | 0.80x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 9 | SOL/USD | 72.05 | 65.64 | +0.03% | 0.56x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 10 | PUMP/USD | 0.002663 | 64.10 | +0.83% | 0.50x | MODERATE 62/100 | VERY_HIGH 75/100 | Watch |
| 11 | PEPE/USD | 3.5e-06 | 59.71 | -0.60% | 0.38x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 12 | XBT/USD | 60000 | 59.31 | +0.10% | 0.59x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05503 | 92.76 | +0.88% | 2.28x | 21367 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | OP/USD ⭐ | 0.0717 | 76.00 | +0.70% | 1.28x | 3195 | STRONG 78/100 | HIGH 66/100 | Watch |

**Same-run overlap:** NIGHT/USD, OP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
