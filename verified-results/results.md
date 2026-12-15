# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T06:17:56.033478+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49477576786
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6a781b4e29661c45c8b1e1f3c6e1a2b54317247b (atomic ledger/results publication)
**Ledger generation:** 4215 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09347 | 77.452 | 59.446 | +2.71% | +0.60% | 3.22x | 6.4 | 2026-12-15T06:17:52.421817+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.00768 | 75.988 | 74.562 | +5.64% | -0.13% | 1.21x | 13.0 | 2026-12-15T06:17:52.421817+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | INJ/USD | 4.761 | 65.398 | 57.619 | +2.99% | -0.10% | 1.83x | 8.4 | 2026-12-15T06:17:52.421817+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 4 | FHE/USD | 0.02014 | 59.997 | 61.456 | +10.84% | -0.94% | 1.33x | 29.9 | 2026-12-15T06:17:52.421817+00:00 | Not calibrated | WEAK 40/100 | EXTREME 85/100 | Do nothing | WATCH |
| 5 | SAPIEN/USD | 0.04047 | 58.278 | 53.458 | +5.34% | +1.14% | 0.91x | 32.2 | 2026-12-15T06:17:52.421817+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | QNT/USD | 114.66 | 54.542 | 61.425 | +3.12% | -0.49% | 0.55x | 9.6 | 2026-12-15T06:17:52.421817+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | DOT/USD | 0.5428 | 51.385 | 34.538 | +0.30% | +0.37% | 11.20x | 3.7 | 2026-12-15T06:17:52.421817+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 8 | XAUT/USD | 3676.1 | 38.441 | 38.480 | +0.80% | -0.10% | 1.05x | 0.3 | 2026-12-15T06:17:52.421817+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 9 | ENA/USD | 0.1004 | 35.660 | 44.807 | +0.90% | -0.10% | 0.14x | 10.0 | 2026-12-15T06:17:52.421817+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TRUST/USD | 0.08313 | 29.721 | 37.293 | +2.23% | -1.12% | 0.80x | 21.7 | 2026-12-15T06:17:52.421817+00:00 | Not calibrated | WEAK 10/100 | EXTREME 89/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 74.562 | 0.00768 | -0.13% | 1.21x |
| 2 | FHE/USD | 61.456 | 0.02014 | -0.94% | 1.33x |
| 3 | QNT/USD | 61.425 | 114.66 | -0.49% | 0.55x |
| 4 | ALGO/USD | 59.446 | 0.09347 | +0.60% | 3.22x |
| 5 | INJ/USD | 57.619 | 4.761 | -0.10% | 1.83x |
| 6 | SAPIEN/USD | 53.458 | 0.04047 | +1.14% | 0.91x |
| 7 | ENA/USD | 44.807 | 0.1004 | -0.10% | 0.14x |
| 8 | XAUT/USD | 38.480 | 3676.1 | -0.10% | 1.05x |
| 9 | TRUST/USD | 37.293 | 0.08313 | -1.12% | 0.80x |
| 10 | DOT/USD | 34.538 | 0.5428 | +0.37% | 11.20x |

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

- Persisted scans: 4215; predictions: 40511; observations: 2549776.
- Matured sampled outcomes across 1/6/24/48h: 120941; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 979 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49477576786 · **Generation:** 4215 · **Legacy run:** 49477576786
**Main quote time:** 2026-12-15T06:17:56.033478+00:00 · **Legacy report time:** 2026-12-15T06:18:18.372881+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09347 | 77.45 | +0.60% | 3.22x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | MON/USD | 0.00768 | 75.99 | -0.13% | 1.21x | WEAK 43/100 | VERY_HIGH 74/100 | Watch |
| 3 | INJ/USD | 4.761 | 65.40 | -0.10% | 1.83x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 4 | FHE/USD | 0.02014 | 60.00 | -0.94% | 1.33x | WEAK 40/100 | EXTREME 85/100 | Do nothing |
| 5 | SAPIEN/USD | 0.04047 | 58.28 | +1.14% | 0.91x | MODERATE 49/100 | VERY_HIGH 79/100 | Watch |
| 6 | QNT/USD | 114.66 | 54.54 | -0.49% | 0.55x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | DOT/USD ⭐ | 0.5428 | 51.38 | +0.37% | 11.20x | STRONG 91/100 | HIGH 60/100 | Consider small entry |
| 8 | XAUT/USD | 3676.1 | 38.44 | -0.10% | 1.05x | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing |
| 9 | ENA/USD | 0.1004 | 35.66 | -0.10% | 0.14x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TRUST/USD | 0.08313 | 29.72 | -1.12% | 0.80x | WEAK 10/100 | EXTREME 89/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09339 | 71.51 | +0.60% | 3.22x | 6749 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DOT/USD ⭐ | 0.5428 | 48.56 | +0.37% | 11.20x | 10097 | STRONG 89/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
