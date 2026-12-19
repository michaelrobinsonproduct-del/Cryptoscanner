# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T18:02:41.093725+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50520099141
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6021d09b483425707cec5e96363e2bbf053415f2 (atomic ledger/results publication)
**Ledger generation:** 4704 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | WLD/USD | 0.2607 | 96.465 | 81.272 | +11.13% | +0.04% | 2.55x | 11.5 | 2026-12-19T18:02:34.897553+00:00 | Not calibrated | STRONG 88/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TAO/USD | 178.4708 | 96.186 | 96.469 | +8.68% | +0.15% | 0.90x | 7.1 | 2026-12-19T18:02:34.897553+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03839 | 88.153 | 89.922 | +7.00% | +0.03% | 0.81x | 2.6 | 2026-12-19T18:02:34.897553+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1253 | 87.894 | 71.693 | +4.16% | +0.24% | 2.64x | 8.0 | 2026-12-19T18:02:34.897553+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | LTC/USD | 43.03 | 84.868 | 74.781 | +2.99% | +0.09% | 1.96x | 2.3 | 2026-12-19T18:02:34.897553+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0493489 | 84.200 | 69.378 | +3.05% | -0.04% | 2.56x | 0.6 | 2026-12-19T18:02:34.897553+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 59.45 | 83.447 | 75.514 | +3.05% | +0.07% | 1.76x | 1.7 | 2026-12-19T18:02:34.897553+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XMR/USD | 374.34 | 77.108 | 84.740 | +4.57% | -0.37% | 0.42x | 4.5 | 2026-12-19T18:02:34.897553+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | PUMP/USD | 0.002877 | 74.900 | 77.823 | +4.89% | +0.03% | 0.69x | 3.5 | 2026-12-19T18:02:34.897553+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | PROS/USD | 0.5946 | 70.153 | 75.649 | +11.35% | +0.19% | 0.36x | 1.7 | 2026-12-19T18:02:34.897553+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | XBT/USD | 46707.2 | 68.546 | 70.415 | +2.20% | -0.13% | 0.88x | 0.0 | 2026-12-19T18:02:34.897553+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 12 | PEPE/USD | 4.088e-06 | 67.389 | 75.311 | +3.26% | +0.20% | 0.11x | 4.9 | 2026-12-19T18:02:34.897553+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.469 | 178.4708 | +0.15% | 0.90x |
| 2 | NIGHT/USD | 89.922 | 0.03839 | +0.03% | 0.81x |
| 3 | XMR/USD | 84.740 | 374.34 | -0.37% | 0.42x |
| 4 | WLD/USD | 81.272 | 0.2607 | +0.04% | 2.55x |
| 5 | PUMP/USD | 77.823 | 0.002877 | +0.03% | 0.69x |
| 6 | PROS/USD | 75.649 | 0.5946 | +0.19% | 0.36x |
| 7 | SOL/USD | 75.514 | 59.45 | +0.07% | 1.76x |
| 8 | PEPE/USD | 75.311 | 4.088e-06 | +0.20% | 0.11x |
| 9 | LTC/USD | 74.781 | 43.03 | +0.09% | 1.96x |
| 10 | ENA/USD | 71.693 | 0.1253 | +0.24% | 2.64x |
| 11 | XBT/USD | 70.415 | 46707.2 | -0.13% | 0.88x |
| 12 | XDG/USD | 69.378 | 0.0493489 | -0.04% | 2.56x |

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

- Persisted scans: 4704; predictions: 46312; observations: 2842519.
- Matured sampled outcomes across 1/6/24/48h: 136558; gap abstentions: 44702. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50520099141 · **Generation:** 4704 · **Legacy run:** 50520099141
**Main quote time:** 2026-12-19T18:02:41.093725+00:00 · **Legacy report time:** 2026-12-19T18:03:19.510293+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD | 0.2607 | 96.46 | +0.04% | 2.55x | STRONG 88/100 | HIGH 61/100 | Watch |
| 2 | TAO/USD | 178.4708 | 96.19 | +0.15% | 0.90x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 3 | NIGHT/USD | 0.03839 | 88.15 | +0.03% | 0.81x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 4 | ENA/USD ⭐ | 0.1253 | 87.89 | +0.24% | 2.64x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | LTC/USD ⭐ | 43.03 | 84.87 | +0.09% | 1.96x | STRONG 87/100 | HIGH 55/100 | Watch |
| 6 | XDG/USD | 0.0493489 | 84.20 | -0.04% | 2.56x | STRONG 72/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD ⭐ | 59.45 | 83.45 | +0.07% | 1.76x | STRONG 87/100 | HIGH 55/100 | Watch |
| 8 | XMR/USD | 374.34 | 77.11 | -0.37% | 0.42x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 9 | PUMP/USD | 0.002877 | 74.90 | +0.03% | 0.69x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 10 | PROS/USD | 0.5946 | 70.15 | +0.19% | 0.36x | MODERATE 55/100 | VERY_HIGH 82/100 | Watch |
| 11 | XBT/USD | 46707.2 | 68.55 | -0.13% | 0.88x | WEAK 39/100 | HIGH 68/100 | Watch |
| 12 | PEPE/USD | 4.088e-06 | 67.39 | +0.20% | 0.11x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 59.46 | 88.69 | +0.07% | 1.76x | 37317 | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | ENA/USD ⭐ | 0.1254 | 87.22 | +0.24% | 2.64x | 5719 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | LTC/USD ⭐ | 42.97 | 85.66 | +0.09% | 1.96x | 17342 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ENA/USD, LTC/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
