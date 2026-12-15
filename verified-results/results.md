# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T10:08:45.084899+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49513601493
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 025987c3c5ec2ac2140bd73401f72b979620df51 (atomic ledger/results publication)
**Ledger generation:** 4230 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03602 | 84.257 | 82.372 | +4.68% | -0.19% | 1.29x | 2.8 | 2026-12-15T10:08:36.986835+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SAPIEN/USD | 0.04224 | 75.914 | 69.686 | +9.94% | +1.23% | 1.01x | 14.2 | 2026-12-15T10:08:36.986835+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | MON/USD | 0.0079 | 75.620 | 73.119 | +8.67% | +0.51% | 1.00x | 25.2 | 2026-12-15T10:08:36.986835+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | TAO/USD | 148.4417 | 71.581 | 69.678 | +2.85% | +0.81% | 0.79x | 10.5 | 2026-12-15T10:08:36.986835+00:00 | Not calibrated | MODERATE 61/100 | HIGH 68/100 | Watch | WATCH |
| 5 | USELESS/USD | 0.08204 | 69.477 | 69.585 | +8.95% | +0.72% | 0.63x | 21.9 | 2026-12-15T10:08:36.986835+00:00 | Not calibrated | MODERATE 55/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | ALGO/USD | 0.09425 | 68.711 | 68.819 | +3.57% | +0.84% | 0.57x | 9.6 | 2026-12-15T10:08:36.986835+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XMR/USD | 354.75 | 66.589 | 53.805 | +0.43% | -0.44% | 2.55x | 8.5 | 2026-12-15T10:08:36.986835+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XAUT/USD | 3693.3 | 60.407 | 44.349 | +1.27% | +0.21% | 5.65x | 0.3 | 2026-12-15T10:08:36.986835+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Watch | WATCH |
| 9 | QNT/USD | 113.23 | 60.048 | 53.462 | +1.83% | -0.29% | 1.80x | 8.0 | 2026-12-15T10:08:36.986835+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 10 | INJ/USD | 4.796 | 58.573 | 66.231 | +3.74% | -0.19% | 0.33x | 4.2 | 2026-12-15T10:08:36.986835+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ADA/USD | 0.119912 | 55.871 | 55.638 | +1.88% | +0.67% | 0.69x | 6.6 | 2026-12-15T10:08:36.986835+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ONDO/USD | 0.2043 | 54.150 | 35.505 | +0.34% | +0.73% | 4.53x | 4.9 | 2026-12-15T10:08:36.986835+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 82.372 | 0.03602 | -0.19% | 1.29x |
| 2 | MON/USD | 73.119 | 0.0079 | +0.51% | 1.00x |
| 3 | SAPIEN/USD | 69.686 | 0.04224 | +1.23% | 1.01x |
| 4 | TAO/USD | 69.678 | 148.4417 | +0.81% | 0.79x |
| 5 | USELESS/USD | 69.585 | 0.08204 | +0.72% | 0.63x |
| 6 | ALGO/USD | 68.819 | 0.09425 | +0.84% | 0.57x |
| 7 | INJ/USD | 66.231 | 4.796 | -0.19% | 0.33x |
| 8 | ADA/USD | 55.638 | 0.119912 | +0.67% | 0.69x |
| 9 | XMR/USD | 53.805 | 354.75 | -0.44% | 2.55x |
| 10 | QNT/USD | 53.462 | 113.23 | -0.29% | 1.80x |
| 11 | XAUT/USD | 44.349 | 3693.3 | +0.21% | 5.65x |
| 12 | ONDO/USD | 35.505 | 0.2043 | +0.73% | 4.53x |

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

- Persisted scans: 4230; predictions: 40672; observations: 2558805.
- Matured sampled outcomes across 1/6/24/48h: 121541; gap abstentions: 36790. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49513601493 · **Generation:** 4230 · **Legacy run:** 49513601493
**Main quote time:** 2026-12-15T10:08:45.084899+00:00 · **Legacy report time:** 2026-12-15T10:09:13.985980+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03602 | 84.26 | -0.19% | 1.29x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 2 | SAPIEN/USD ⭐ | 0.04224 | 75.91 | +1.23% | 1.01x | STRONG 78/100 | VERY_HIGH 73/100 | Watch |
| 3 | MON/USD | 0.0079 | 75.62 | +0.51% | 1.00x | MODERATE 58/100 | VERY_HIGH 74/100 | Watch |
| 4 | TAO/USD | 148.4417 | 71.58 | +0.81% | 0.79x | MODERATE 61/100 | HIGH 68/100 | Watch |
| 5 | USELESS/USD | 0.08204 | 69.48 | +0.72% | 0.63x | MODERATE 55/100 | EXTREME 87/100 | Do nothing |
| 6 | ALGO/USD | 0.09425 | 68.71 | +0.84% | 0.57x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 7 | XMR/USD | 354.75 | 66.59 | -0.44% | 2.55x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 8 | XAUT/USD | 3693.3 | 60.41 | +0.21% | 5.65x | STRONG 85/100 | HIGH 60/100 | Watch |
| 9 | QNT/USD | 113.23 | 60.05 | -0.29% | 1.80x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 10 | INJ/USD | 4.796 | 58.57 | -0.19% | 0.33x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ADA/USD | 0.119912 | 55.87 | +0.67% | 0.69x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 12 | ONDO/USD | 0.2043 | 54.15 | +0.73% | 4.53x | STRONG 82/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SAPIEN/USD ⭐ | 0.04218 | 74.80 | +1.23% | 1.01x | 4784 | STRONG 77/100 | VERY_HIGH 73/100 | Watch |
| 2 | FET/USD | 0.0839 | 61.70 | +0.24% | 3.25x | 2490 | STRONG 76/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** SAPIEN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
