# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T11:50:37.822331+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48775889360
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1cc4ad3d541ea1363297f91a9c02a6a167a8960f (atomic ledger/results publication)
**Ledger generation:** 3789 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.5768 | 76.629 | 62.235 | +1.16% | -0.12% | 9.81x | 1.7 | 2026-12-11T11:50:31.566965+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CAP/USD | 0.104955 | 73.826 | 69.748 | +4.63% | +0.61% | 1.10x | 4.7 | 2026-12-11T11:50:31.566965+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 3 | GRASS/USD | 0.3157 | 71.580 | 58.634 | +3.88% | -0.41% | 2.70x | 15.9 | 2026-12-11T11:50:31.566965+00:00 | Not calibrated | MODERATE 61/100 | HIGH 67/100 | Watch | WATCH |
| 4 | LTC/USD | 36.61 | 68.604 | 64.903 | +1.61% | -0.57% | 1.66x | 2.7 | 2026-12-11T11:50:31.566965+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PAXG/USD | 3713.15 | 65.969 | 50.020 | +1.77% | +0.19% | 15.05x | 1.8 | 2026-12-11T11:50:31.566965+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.09774 | 63.932 | 59.461 | +1.22% | +0.54% | 1.17x | 8.2 | 2026-12-11T11:50:31.566965+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XAUT/USD | 3718.2 | 62.424 | 46.750 | +1.67% | +0.13% | 138.61x | 0.3 | 2026-12-11T11:50:31.566965+00:00 | Not calibrated | STRONG 76/100 | HIGH 60/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0472654 | 61.731 | 55.259 | +0.79% | -0.16% | 1.73x | 0.6 | 2026-12-11T11:50:31.566965+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XLM/USD | 0.1206 | 61.090 | 70.406 | +2.82% | +0.01% | 0.06x | 6.0 | 2026-12-11T11:50:31.566965+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SENT/USD | 0.024601 | 60.979 | 69.194 | +5.99% | -0.34% | 0.35x | 7.7 | 2026-12-11T11:50:31.566965+00:00 | Not calibrated | WEAK 35/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.269843 | 58.974 | 43.022 | +0.58% | +0.19% | 5.37x | 2.7 | 2026-12-11T11:50:31.566965+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 12 | ETH/USD | 1457.79 | 58.626 | 59.582 | +0.66% | -0.07% | 0.94x | 0.1 | 2026-12-11T11:50:31.566965+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XLM/USD | 70.406 | 0.1206 | +0.01% | 0.06x |
| 2 | CAP/USD | 69.748 | 0.104955 | +0.61% | 1.10x |
| 3 | SENT/USD | 69.194 | 0.024601 | -0.34% | 0.35x |
| 4 | LTC/USD | 64.903 | 36.61 | -0.57% | 1.66x |
| 5 | SUI/USD | 62.235 | 0.5768 | -0.12% | 9.81x |
| 6 | ETH/USD | 59.582 | 1457.79 | -0.07% | 0.94x |
| 7 | ALGO/USD | 59.461 | 0.09774 | +0.54% | 1.17x |
| 8 | GRASS/USD | 58.634 | 0.3157 | -0.41% | 2.70x |
| 9 | XDG/USD | 55.259 | 0.0472654 | -0.16% | 1.73x |
| 10 | PAXG/USD | 50.020 | 3713.15 | +0.19% | 15.05x |
| 11 | XAUT/USD | 46.750 | 3718.2 | +0.13% | 138.61x |
| 12 | TRX/USD | 43.022 | 0.269843 | +0.19% | 5.37x |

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

- Persisted scans: 3789; predictions: 35719; observations: 2293587.
- Matured sampled outcomes across 1/6/24/48h: 102017; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 702 (sampled only; not a success-rate estimate).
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

**Writer:** 48775889360 · **Generation:** 3789 · **Legacy run:** 48775889360
**Main quote time:** 2026-12-11T11:50:37.822331+00:00 · **Legacy report time:** 2026-12-11T11:51:28.024979+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD | 0.5768 | 76.63 | -0.12% | 9.81x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | CAP/USD ⭐ | 0.104955 | 73.83 | +0.61% | 1.10x | STRONG 82/100 | HIGH 62/100 | Watch |
| 3 | GRASS/USD | 0.3157 | 71.58 | -0.41% | 2.70x | MODERATE 61/100 | HIGH 67/100 | Watch |
| 4 | LTC/USD | 36.61 | 68.60 | -0.57% | 1.66x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 5 | PAXG/USD | 3713.15 | 65.97 | +0.19% | 15.05x | STRONG 78/100 | HIGH 55/100 | Watch |
| 6 | ALGO/USD | 0.09774 | 63.93 | +0.54% | 1.17x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 7 | XAUT/USD ⭐ | 3718.2 | 62.42 | +0.13% | 138.61x | STRONG 86/100 | HIGH 60/100 | Watch |
| 8 | XDG/USD | 0.0472654 | 61.73 | -0.16% | 1.73x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 9 | XLM/USD | 0.1206 | 61.09 | +0.01% | 0.06x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 10 | SENT/USD | 0.024601 | 60.98 | -0.34% | 0.35x | WEAK 35/100 | EXTREME 88/100 | Do nothing |
| 11 | TRX/USD | 0.269843 | 58.97 | +0.19% | 5.37x | STRONG 74/100 | HIGH 55/100 | Watch |
| 12 | ETH/USD | 1457.79 | 58.63 | -0.07% | 0.94x | WEAK 34/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.104641 | 80.79 | +0.61% | 1.10x | 8856 | STRONG 85/100 | HIGH 62/100 | Watch |
| 2 | XAUT/USD ⭐ | 3717.4 | 67.76 | +0.13% | 138.61x | 2732 | STRONG 89/100 | HIGH 60/100 | Watch |

**Same-run overlap:** CAP/USD, XAUT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
