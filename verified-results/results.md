# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T21:09:59.395979+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50539007733
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f04a45069071bebe4432f2ce7ff5f42b676e2ead (atomic ledger/results publication)
**Ledger generation:** 4717 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 44.14 | 104.216 | 92.275 | +5.65% | -0.61% | 3.41x | 4.5 | 2026-12-19T21:09:51.575661+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1326 | 96.039 | 93.122 | +10.22% | +1.79% | 0.40x | 7.5 | 2026-12-19T21:09:51.575661+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.002914 | 95.845 | 82.321 | +6.23% | +0.66% | 2.02x | 6.9 | 2026-12-19T21:09:51.575661+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | TAO/USD | 178.6184 | 94.741 | 97.900 | +8.76% | +0.37% | 0.50x | 4.2 | 2026-12-19T21:09:51.575661+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XMR/USD | 378.49 | 94.069 | 92.218 | +5.73% | -0.74% | 1.56x | 5.8 | 2026-12-19T21:09:51.575661+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SOL/USD | 60.26 | 87.862 | 85.354 | +4.45% | +0.05% | 1.23x | 1.7 | 2026-12-19T21:09:51.575661+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03904 | 85.540 | 89.681 | +8.81% | +0.36% | 0.40x | 2.6 | 2026-12-19T21:09:51.575661+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PEPE/USD | 4.151e-06 | 82.206 | 85.213 | +4.85% | -0.02% | 0.71x | 7.2 | 2026-12-19T21:09:51.575661+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | SUI/USD | 0.6058 | 77.188 | 71.362 | +2.57% | -0.23% | 1.70x | 3.3 | 2026-12-19T21:09:51.575661+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 10 | WLD/USD | 0.2624 | 75.830 | 81.535 | +11.85% | +0.12% | 0.37x | 11.4 | 2026-12-19T21:09:51.575661+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | ETH/USD | 1558.69 | 75.200 | 75.088 | +2.91% | -0.03% | 1.02x | 0.6 | 2026-12-19T21:09:51.575661+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XBT/USD | 47238.9 | 73.372 | 77.787 | +3.37% | -0.12% | 0.62x | 1.6 | 2026-12-19T21:09:51.575661+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 97.900 | 178.6184 | +0.37% | 0.50x |
| 2 | ENA/USD | 93.122 | 0.1326 | +1.79% | 0.40x |
| 3 | LTC/USD | 92.275 | 44.14 | -0.61% | 3.41x |
| 4 | XMR/USD | 92.218 | 378.49 | -0.74% | 1.56x |
| 5 | NIGHT/USD | 89.681 | 0.03904 | +0.36% | 0.40x |
| 6 | SOL/USD | 85.354 | 60.26 | +0.05% | 1.23x |
| 7 | PEPE/USD | 85.213 | 4.151e-06 | -0.02% | 0.71x |
| 8 | PUMP/USD | 82.321 | 0.002914 | +0.66% | 2.02x |
| 9 | WLD/USD | 81.535 | 0.2624 | +0.12% | 0.37x |
| 10 | XBT/USD | 77.787 | 47238.9 | -0.12% | 0.62x |
| 11 | ETH/USD | 75.088 | 1558.69 | -0.03% | 1.02x |
| 12 | SUI/USD | 71.362 | 0.6058 | -0.23% | 1.70x |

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

- Persisted scans: 4717; predictions: 46468; observations: 2850345.
- Matured sampled outcomes across 1/6/24/48h: 136894; gap abstentions: 44966. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50539007733 · **Generation:** 4717 · **Legacy run:** 50539007733
**Main quote time:** 2026-12-19T21:09:59.395979+00:00 · **Legacy report time:** 2026-12-19T21:10:40.240326+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 44.14 | 104.22 | -0.61% | 3.41x | STRONG 90/100 | HIGH 61/100 | Watch |
| 2 | ENA/USD | 0.1326 | 96.04 | +1.79% | 0.40x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 3 | PUMP/USD ⭐ | 0.002914 | 95.84 | +0.66% | 2.02x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | TAO/USD ⭐ | 178.6184 | 94.74 | +0.37% | 0.50x | STRONG 87/100 | VERY_HIGH 70/100 | Watch |
| 5 | XMR/USD ⭐ | 378.49 | 94.07 | -0.74% | 1.56x | STRONG 77/100 | HIGH 61/100 | Watch |
| 6 | SOL/USD ⭐ | 60.26 | 87.86 | +0.05% | 1.23x | STRONG 79/100 | HIGH 62/100 | Watch |
| 7 | NIGHT/USD ⭐ | 0.03904 | 85.54 | +0.36% | 0.40x | STRONG 83/100 | VERY_HIGH 70/100 | Watch |
| 8 | PEPE/USD | 4.151e-06 | 82.21 | -0.02% | 0.71x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 9 | SUI/USD | 0.6058 | 77.19 | -0.23% | 1.70x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 10 | WLD/USD | 0.2624 | 75.83 | +0.12% | 0.37x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 11 | ETH/USD ⭐ | 1558.69 | 75.20 | -0.03% | 1.02x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 12 | XBT/USD ⭐ | 47238.9 | 73.37 | -0.12% | 0.62x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 44.19 | 100.00 | +0.27% | 2.73x | 17714 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 60.25 | 100.00 | +0.67% | 1.84x | 36002 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 47195 | 100.00 | +0.57% | 3.38x | 143793 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XDG/USD | 0.0498757 | 95.92 | +0.53% | 1.50x | 8769 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 5 | NIGHT/USD ⭐ | 0.03906 | 94.89 | +1.72% | 1.07x | 19501 | STRONG 92/100 | HIGH 62/100 | Watch |
| 6 | TAO/USD ⭐ | 178.6075 | 90.51 | +1.20% | 1.35x | 14368 | STRONG 100/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD ⭐ | 1556.45 | 88.75 | +0.67% | 2.74x | 48127 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | UNI/USD | 4.5202 | 87.98 | +0.63% | 5.06x | 7463 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 9 | XMR/USD ⭐ | 378.91 | 87.10 | +0.06% | 1.29x | 11088 | STRONG 79/100 | HIGH 55/100 | Watch |
| 10 | PROS/USD | 0.5967 | 84.51 | +0.47% | 1.15x | 3590 | STRONG 77/100 | VERY_HIGH 74/100 | Watch |
| 11 | PUMP/USD ⭐ | 0.002914 | 81.30 | +0.59% | 1.24x | 5585 | STRONG 86/100 | HIGH 62/100 | Watch |

**Same-run overlap:** LTC/USD, PUMP/USD, TAO/USD, XMR/USD, SOL/USD, NIGHT/USD, ETH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
