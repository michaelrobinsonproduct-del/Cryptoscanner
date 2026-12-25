# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T19:55:59.170194+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51838997592
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d8c7a1ec43c319daae220aacf11ac044fddcdfb5 (atomic ledger/results publication)
**Ledger generation:** 5406 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 404.3 | 109.326 | 89.595 | +5.24% | +0.95% | 3.12x | 4.2 | 2026-12-25T19:55:53.329227+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | DGAI/USD | 0.71253 | 79.487 | 81.441 | +8.25% | -0.21% | 0.91x | 14.6 | 2026-12-25T19:55:53.329227+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | CAP/USD | 0.106174 | 76.829 | 79.910 | +10.77% | +0.49% | 0.45x | 6.1 | 2026-12-25T19:55:53.329227+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SAPIEN/USD | 0.04665 | 68.771 | 60.330 | +4.39% | -1.31% | 29.41x | 2.1 | 2026-12-25T19:55:53.329227+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 5 | CC/USD | 0.08587 | 68.649 | 66.910 | +4.08% | +0.12% | 1.12x | 1.2 | 2026-12-25T19:55:53.329227+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ETH/USD | 1574.75 | 66.760 | 61.401 | +0.92% | -0.06% | 1.56x | 0.1 | 2026-12-25T19:55:53.329227+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03787 | 63.590 | 66.920 | +4.30% | +0.21% | 0.56x | 2.6 | 2026-12-25T19:55:53.329227+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XRP/USD | 0.81411 | 61.365 | 57.986 | +0.45% | -0.13% | 1.40x | 0.4 | 2026-12-25T19:55:53.329227+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XBT/USD | 49431 | 55.125 | 58.520 | +0.50% | -0.02% | 0.67x | 0.0 | 2026-12-25T19:55:53.329227+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | USELESS/USD | 0.12465 | 55.003 | 57.340 | +5.12% | +0.96% | 0.29x | 23.3 | 2026-12-25T19:55:53.329227+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | PEARL/USD | 1.4657 | 49.792 | 42.020 | +1.40% | +0.15% | 1.70x | 6.8 | 2026-12-25T19:55:53.329227+00:00 | Not calibrated | MODERATE 60/100 | HIGH 60/100 | Watch | WATCH |
| 12 | ANTS/USD | 0.5003 | 46.370 | 36.416 | +0.72% | -1.01% | 8.01x | 8.0 | 2026-12-25T19:55:53.329227+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 89.595 | 404.3 | +0.95% | 3.12x |
| 2 | DGAI/USD | 81.441 | 0.71253 | -0.21% | 0.91x |
| 3 | CAP/USD | 79.910 | 0.106174 | +0.49% | 0.45x |
| 4 | NIGHT/USD | 66.920 | 0.03787 | +0.21% | 0.56x |
| 5 | CC/USD | 66.910 | 0.08587 | +0.12% | 1.12x |
| 6 | ETH/USD | 61.401 | 1574.75 | -0.06% | 1.56x |
| 7 | SAPIEN/USD | 60.330 | 0.04665 | -1.31% | 29.41x |
| 8 | XBT/USD | 58.520 | 49431 | -0.02% | 0.67x |
| 9 | XRP/USD | 57.986 | 0.81411 | -0.13% | 1.40x |
| 10 | USELESS/USD | 57.340 | 0.12465 | +0.96% | 0.29x |
| 11 | PEARL/USD | 42.020 | 1.4657 | +0.15% | 1.70x |
| 12 | ANTS/USD | 36.416 | 0.5003 | -1.01% | 8.01x |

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

- Persisted scans: 5406; predictions: 52546; observations: 3264628.
- Matured sampled outcomes across 1/6/24/48h: 156789; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51838997592 · **Generation:** 5406 · **Legacy run:** 51838997592
**Main quote time:** 2026-12-25T19:55:59.170194+00:00 · **Legacy report time:** 2026-12-25T19:56:21.606125+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 404.3 | 109.33 | +0.95% | 3.12x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DGAI/USD | 0.71253 | 79.49 | -0.21% | 0.91x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 3 | CAP/USD | 0.106174 | 76.83 | +0.49% | 0.45x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 4 | SAPIEN/USD | 0.04665 | 68.77 | -1.31% | 29.41x | MODERATE 64/100 | VERY_HIGH 77/100 | Do nothing |
| 5 | CC/USD ⭐ | 0.08587 | 68.65 | +0.12% | 1.12x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 6 | ETH/USD | 1574.75 | 66.76 | -0.06% | 1.56x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 7 | NIGHT/USD | 0.03787 | 63.59 | +0.21% | 0.56x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 8 | XRP/USD | 0.81411 | 61.37 | -0.13% | 1.40x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 9 | XBT/USD | 49431 | 55.13 | -0.02% | 0.67x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | USELESS/USD | 0.12465 | 55.00 | +0.96% | 0.29x | MODERATE 48/100 | EXTREME 87/100 | Do nothing |
| 11 | PEARL/USD | 1.4657 | 49.79 | +0.15% | 1.70x | MODERATE 60/100 | HIGH 60/100 | Watch |
| 12 | ANTS/USD | 0.5003 | 46.37 | -1.01% | 8.01x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 404.29 | 95.84 | +0.95% | 3.12x | 11625 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.08596 | 86.51 | +0.12% | 1.12x | 8514 | STRONG 78/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XMR/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
