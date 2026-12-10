# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T16:59:45.884448+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48598618174
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ea5b7669577654bd1bd93277c3ecb95feca7852e (atomic ledger/results publication)
**Ledger generation:** 3698 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 588; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.10089 | 77.563 | 85.697 | +8.33% | -0.54% | 0.46x | 9.2 | 2026-12-10T16:59:39.278753+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | VVV/USD | 25.09 | 69.456 | 58.879 | +0.95% | -0.58% | 2.35x | 4.0 | 2026-12-10T16:59:39.278753+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | JTO/USD | 0.1694 | 63.263 | 60.769 | +10.29% | +1.77% | 0.37x | 30.1 | 2026-12-10T16:59:39.278753+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 94/100 | Do nothing | WATCH |
| 4 | GRASS/USD | 0.297 | 59.097 | 61.219 | +4.87% | +0.66% | 0.46x | 13.6 | 2026-12-10T16:59:39.278753+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | MORPHO/USD | 1.29872 | 54.864 | 37.359 | +1.25% | +0.50% | 6.76x | 6.0 | 2026-12-10T16:59:39.278753+00:00 | Not calibrated | STRONG 82/100 | HIGH 67/100 | Watch | WATCH |
| 6 | FET/USD | 0.0892 | 50.654 | 50.511 | +2.65% | +0.67% | 0.68x | 22.5 | 2026-12-10T16:59:39.278753+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | XDC/USD | 0.02432 | 49.343 | 32.073 | +1.63% | +0.45% | 2.91x | 24.7 | 2026-12-10T16:59:39.278753+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | APE/USD | 0.05391 | 49.057 | 55.647 | +10.83% | +0.35% | 0.16x | 44.6 | 2026-12-10T16:59:39.278753+00:00 | Not calibrated | WEAK 40/100 | EXTREME 97/100 | Do nothing | WATCH |
| 9 | PEARL/USD | 1.4619 | 42.451 | 31.318 | +1.62% | +0.37% | 1.93x | 25.4 | 2026-12-10T16:59:39.278753+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 10 | AAVE/USD | 93.14 | 41.941 | 47.094 | +0.52% | -0.13% | 0.55x | 6.5 | 2026-12-10T16:59:39.278753+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | TRUST/USD | 0.07782 | 41.174 | 36.886 | +1.20% | +0.61% | 1.13x | 15.4 | 2026-12-10T16:59:39.278753+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | AZTEC/USD | 0.008971 | 38.023 | 43.248 | +2.83% | +0.40% | 0.28x | 14.5 | 2026-12-10T16:59:39.278753+00:00 | Not calibrated | WEAK 44/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 85.697 | 0.10089 | -0.54% | 0.46x |
| 2 | GRASS/USD | 61.219 | 0.297 | +0.66% | 0.46x |
| 3 | JTO/USD | 60.769 | 0.1694 | +1.77% | 0.37x |
| 4 | VVV/USD | 58.879 | 25.09 | -0.58% | 2.35x |
| 5 | APE/USD | 55.647 | 0.05391 | +0.35% | 0.16x |
| 6 | FET/USD | 50.511 | 0.0892 | +0.67% | 0.68x |
| 7 | AAVE/USD | 47.094 | 93.14 | -0.13% | 0.55x |
| 8 | AZTEC/USD | 43.248 | 0.008971 | +0.40% | 0.28x |
| 9 | MORPHO/USD | 37.359 | 1.29872 | +0.50% | 6.76x |
| 10 | TRUST/USD | 36.886 | 0.07782 | +0.61% | 1.13x |
| 11 | XDC/USD | 32.073 | 0.02432 | +0.45% | 2.91x |
| 12 | PEARL/USD | 31.318 | 1.4619 | +0.37% | 1.93x |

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

- Persisted scans: 3698; predictions: 34761; observations: 2239514.
- Matured sampled outcomes across 1/6/24/48h: 98084; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48598618174 · **Generation:** 3698 · **Legacy run:** 48598618174
**Main quote time:** 2026-12-10T16:59:45.884448+00:00 · **Legacy report time:** 2026-12-10T17:00:34.427960+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD | 0.10089 | 77.56 | -0.54% | 0.46x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 2 | VVV/USD | 25.09 | 69.46 | -0.58% | 2.35x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | JTO/USD | 0.1694 | 63.26 | +1.77% | 0.37x | MODERATE 52/100 | EXTREME 94/100 | Do nothing |
| 4 | GRASS/USD ⭐ | 0.297 | 59.10 | +0.66% | 0.46x | MODERATE 65/100 | VERY_HIGH 81/100 | Watch |
| 5 | MORPHO/USD | 1.29872 | 54.86 | +0.50% | 6.76x | STRONG 82/100 | HIGH 67/100 | Watch |
| 6 | FET/USD | 0.0892 | 50.65 | +0.67% | 0.68x | MODERATE 45/100 | VERY_HIGH 82/100 | Watch |
| 7 | XDC/USD ⭐ | 0.02432 | 49.34 | +0.45% | 2.91x | STRONG 80/100 | VERY_HIGH 72/100 | Watch |
| 8 | APE/USD | 0.05391 | 49.06 | +0.35% | 0.16x | WEAK 40/100 | EXTREME 97/100 | Do nothing |
| 9 | PEARL/USD | 1.4619 | 42.45 | +0.37% | 1.93x | MODERATE 56/100 | VERY_HIGH 72/100 | Watch |
| 10 | AAVE/USD | 93.14 | 41.94 | -0.13% | 0.55x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | TRUST/USD ⭐ | 0.07782 | 41.17 | +0.61% | 1.13x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |
| 12 | AZTEC/USD | 0.008971 | 38.02 | +0.40% | 0.28x | WEAK 44/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.2954 | 71.22 | +3.02% | 1.07x | 1512 | STRONG 71/100 | EXTREME 89/100 | Do nothing |
| 2 | XDC/USD ⭐ | 0.02432 | 52.24 | +0.29% | 3.09x | 4052 | STRONG 86/100 | HIGH 66/100 | Consider small entry |
| 3 | ALGO/USD | 0.09444 | 47.35 | +0.72% | 11.22x | 8658 | STRONG 74/100 | HIGH 61/100 | Watch |
| 4 | TRUST/USD ⭐ | 0.07784 | 42.88 | +0.59% | 1.18x | 4849 | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** GRASS/USD, XDC/USD, TRUST/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
