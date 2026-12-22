# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T21:34:08.346787+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51174703918
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 944f3a97a8f2a645d2d01c7ff53883600ba827c1 (atomic ledger/results publication)
**Ledger generation:** 5070 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10533 | 108.591 | 95.248 | +9.27% | -0.33% | 2.64x | 9.5 | 2026-12-22T21:33:59.940094+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 47752.1 | 102.790 | 97.376 | +6.12% | +0.70% | 1.19x | 0.9 | 2026-12-22T21:33:59.940094+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 3 | LTC/USD | 43.35 | 98.477 | 80.821 | +4.06% | +0.53% | 5.40x | 4.6 | 2026-12-22T21:33:59.940094+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XDG/USD | 0.0509374 | 96.583 | 99.990 | +6.80% | +0.66% | 0.33x | 0.0 | 2026-12-22T21:33:59.940094+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SOL/USD | 60.47 | 94.304 | 84.361 | +4.31% | +0.60% | 1.70x | 1.7 | 2026-12-22T21:33:59.940094+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XRP/USD | 0.77697 | 91.220 | 76.100 | +3.10% | +0.37% | 2.33x | 1.2 | 2026-12-22T21:33:59.940094+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | HYPE/USD | 68.39 | 90.343 | 88.123 | +4.94% | -0.01% | 1.23x | 2.9 | 2026-12-22T21:33:59.940094+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 8 | BNB/USD | 459.55 | 81.537 | 65.575 | +4.21% | +0.19% | 2.93x | 3.5 | 2026-12-22T21:33:59.940094+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ETH/USD | 1538.39 | 80.169 | 78.458 | +3.54% | +0.22% | 1.06x | 2.7 | 2026-12-22T21:33:59.940094+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 10 | OP/USD | 0.06273 | 79.249 | 75.309 | +7.41% | -0.54% | 1.66x | 1.6 | 2026-12-22T21:33:59.940094+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | ONDO/USD | 0.15565 | 76.861 | 86.983 | +5.40% | -0.96% | 0.47x | 11.6 | 2026-12-22T21:33:59.940094+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 12 | VVV/USD | 30.115 | 72.473 | 74.829 | +3.46% | -0.92% | 1.23x | 8.0 | 2026-12-22T21:33:59.940094+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDG/USD | 99.990 | 0.0509374 | +0.66% | 0.33x |
| 2 | XBT/USD | 97.376 | 47752.1 | +0.70% | 1.19x |
| 3 | ALGO/USD | 95.248 | 0.10533 | -0.33% | 2.64x |
| 4 | HYPE/USD | 88.123 | 68.39 | -0.01% | 1.23x |
| 5 | ONDO/USD | 86.983 | 0.15565 | -0.96% | 0.47x |
| 6 | SOL/USD | 84.361 | 60.47 | +0.60% | 1.70x |
| 7 | LTC/USD | 80.821 | 43.35 | +0.53% | 5.40x |
| 8 | ETH/USD | 78.458 | 1538.39 | +0.22% | 1.06x |
| 9 | XRP/USD | 76.100 | 0.77697 | +0.37% | 2.33x |
| 10 | OP/USD | 75.309 | 0.06273 | -0.54% | 1.66x |
| 11 | VVV/USD | 74.829 | 30.115 | -0.92% | 1.23x |
| 12 | BNB/USD | 65.575 | 459.55 | +0.19% | 2.93x |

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

- Persisted scans: 5070; predictions: 49465; observations: 3062410.
- Matured sampled outcomes across 1/6/24/48h: 144489; gap abstentions: 49271. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1011 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51174703918 · **Generation:** 5070 · **Legacy run:** 51174703918
**Main quote time:** 2026-12-22T21:34:08.346787+00:00 · **Legacy report time:** 2026-12-22T21:34:48.781757+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10533 | 108.59 | -0.33% | 2.64x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD ⭐ | 47752.1 | 102.79 | +0.70% | 1.19x | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | LTC/USD ⭐ | 43.35 | 98.48 | +0.53% | 5.40x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XDG/USD | 0.0509374 | 96.58 | +0.66% | 0.33x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 5 | SOL/USD ⭐ | 60.47 | 94.30 | +0.60% | 1.70x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XRP/USD ⭐ | 0.77697 | 91.22 | +0.37% | 2.33x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | HYPE/USD | 68.39 | 90.34 | -0.01% | 1.23x | MODERATE 55/100 | HIGH 68/100 | Watch |
| 8 | BNB/USD ⭐ | 459.55 | 81.54 | +0.19% | 2.93x | STRONG 96/100 | HIGH 55/100 | Watch |
| 9 | ETH/USD ⭐ | 1538.39 | 80.17 | +0.22% | 1.06x | STRONG 85/100 | HIGH 62/100 | Watch |
| 10 | OP/USD | 0.06273 | 79.25 | -0.54% | 1.66x | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |
| 11 | ONDO/USD | 0.15565 | 76.86 | -0.96% | 0.47x | WEAK 38/100 | VERY_HIGH 82/100 | Watch |
| 12 | VVV/USD | 30.115 | 72.47 | -0.92% | 1.23x | MODERATE 46/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 43.4 | 100.00 | +0.53% | 5.40x | 13068 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 47739.4 | 100.00 | +0.70% | 1.19x | 168278 | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | SOL/USD ⭐ | 60.48 | 97.96 | +0.60% | 1.70x | 35850 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.77752 | 96.20 | +0.37% | 2.33x | 32483 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1539.62 | 93.02 | +0.22% | 1.06x | 48175 | STRONG 92/100 | HIGH 62/100 | Watch |
| 6 | BNB/USD ⭐ | 459.55 | 88.84 | +0.19% | 2.93x | 3567 | STRONG 99/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD, LTC/USD, SOL/USD, XRP/USD, BNB/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
