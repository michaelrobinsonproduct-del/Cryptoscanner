# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T14:56:43.481347+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47663642833
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** fce5a215f78501436ce80fc887104358fa5ce572 (atomic ledger/results publication)
**Ledger generation:** 3259 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0483454 | 113.888 | 99.141 | +8.66% | -0.05% | 3.04x | 1.7 | 2026-12-06T14:56:36.658195+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | HYPE/USD | 62.35 | 108.109 | 95.740 | +6.16% | -0.53% | 5.13x | 4.8 | 2026-12-06T14:56:36.658195+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1424.43 | 99.760 | 99.965 | +7.27% | -0.52% | 1.24x | 0.1 | 2026-12-06T14:56:36.658195+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 4 | AAVE/USD | 83.11 | 99.490 | 87.009 | +8.97% | -0.50% | 4.91x | 6.0 | 2026-12-06T14:56:36.658195+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 60.97 | 96.821 | 98.360 | +7.82% | -0.03% | 0.86x | 3.3 | 2026-12-06T14:56:36.658195+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 6 | TAO/USD | 153.918 | 96.782 | 96.718 | +6.79% | -0.43% | 1.22x | 6.6 | 2026-12-06T14:56:36.658195+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XBT/USD | 45879.5 | 92.069 | 98.409 | +6.63% | -0.68% | 0.71x | 3.2 | 2026-12-06T14:56:36.658195+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | INJ/USD | 5.368 | 88.788 | 97.209 | +10.02% | -1.20% | 0.76x | 5.6 | 2026-12-06T14:56:36.658195+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | UNI/USD | 4.0169 | 88.240 | 96.763 | +7.27% | -0.83% | 0.56x | 6.5 | 2026-12-06T14:56:36.658195+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | SUI/USD | 0.592 | 85.675 | 91.992 | +5.53% | -0.40% | 0.57x | 3.4 | 2026-12-06T14:56:36.658195+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | BNB/USD | 452.87 | 85.481 | 89.242 | +6.62% | -0.36% | 0.80x | 3.3 | 2026-12-06T14:56:36.658195+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XRP/USD | 0.76942 | 84.980 | 84.998 | +4.39% | -0.62% | 1.31x | 1.4 | 2026-12-06T14:56:36.658195+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.965 | 1424.43 | -0.52% | 1.24x |
| 2 | XDG/USD | 99.141 | 0.0483454 | -0.05% | 3.04x |
| 3 | XBT/USD | 98.409 | 45879.5 | -0.68% | 0.71x |
| 4 | SOL/USD | 98.360 | 60.97 | -0.03% | 0.86x |
| 5 | INJ/USD | 97.209 | 5.368 | -1.20% | 0.76x |
| 6 | UNI/USD | 96.763 | 4.0169 | -0.83% | 0.56x |
| 7 | TAO/USD | 96.718 | 153.918 | -0.43% | 1.22x |
| 8 | HYPE/USD | 95.740 | 62.35 | -0.53% | 5.13x |
| 9 | SUI/USD | 91.992 | 0.592 | -0.40% | 0.57x |
| 10 | BNB/USD | 89.242 | 452.87 | -0.36% | 0.80x |
| 11 | AAVE/USD | 87.009 | 83.11 | -0.50% | 4.91x |
| 12 | XRP/USD | 84.998 | 0.76942 | -0.62% | 1.31x |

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

- Persisted scans: 3259; predictions: 30069; observations: 1976559.
- Matured sampled outcomes across 1/6/24/48h: 84404; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 542 (sampled only; not a success-rate estimate).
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

**Writer:** 47663642833 · **Generation:** 3259 · **Legacy run:** 47663642833
**Main quote time:** 2026-12-06T14:56:43.481347+00:00 · **Legacy report time:** 2026-12-06T14:57:12.074771+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD | 0.0483454 | 113.89 | -0.05% | 3.04x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD | 62.35 | 108.11 | -0.53% | 5.13x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1424.43 | 99.76 | -0.52% | 1.24x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 4 | AAVE/USD | 83.11 | 99.49 | -0.50% | 4.91x | STRONG 80/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD | 60.97 | 96.82 | -0.03% | 0.86x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 6 | TAO/USD | 153.918 | 96.78 | -0.43% | 1.22x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 7 | XBT/USD | 45879.5 | 92.07 | -0.68% | 0.71x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 8 | INJ/USD | 5.368 | 88.79 | -1.20% | 0.76x | MODERATE 49/100 | VERY_HIGH 72/100 | Watch |
| 9 | UNI/USD | 4.0169 | 88.24 | -0.83% | 0.56x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 10 | SUI/USD | 0.592 | 85.67 | -0.40% | 0.57x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 11 | BNB/USD | 452.87 | 85.48 | -0.36% | 0.80x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 12 | XRP/USD | 0.76942 | 84.98 | -0.62% | 1.31x | MODERATE 62/100 | HIGH 61/100 | Watch |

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
