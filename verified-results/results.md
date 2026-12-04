# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T01:09:29.211469+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47240389708
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** d34b13836d71dc1cb4e80fd02ce20a7b9ffba8b4 (atomic ledger/results publication)
**Ledger generation:** 2931 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10082 | 93.999 | 88.072 | +7.29% | +0.16% | 1.51x | 23.9 | 2026-12-04T01:09:22.770672+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 2 | PAXG/USD | 3730.04 | 74.901 | 58.035 | +0.58% | +0.37% | 3.36x | 2.0 | 2026-12-04T01:09:22.770672+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XRP/USD | 0.87055 | 67.413 | 70.972 | +2.46% | +0.38% | 0.45x | 2.5 | 2026-12-04T01:09:22.770672+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ZEC/USD | 967.29 | 65.535 | 67.773 | +2.54% | -0.69% | 1.12x | 10.1 | 2026-12-04T01:09:22.770672+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | SUI/USD | 0.6623 | 65.177 | 66.737 | +1.89% | -0.23% | 0.96x | 3.0 | 2026-12-04T01:09:22.770672+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 6 | SOL/USD | 69.68 | 63.144 | 64.475 | +1.46% | -0.25% | 0.99x | 1.4 | 2026-12-04T01:09:22.770672+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XDG/USD | 0.057431 | 60.943 | 66.891 | +1.94% | -0.10% | 0.46x | 3.4 | 2026-12-04T01:09:22.770672+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | HBAR/USD | 0.05106 | 59.856 | 64.403 | +2.14% | -0.41% | 0.75x | 3.9 | 2026-12-04T01:09:22.770672+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XBT/USD | 53444.8 | 59.630 | 64.001 | +1.30% | +0.05% | 0.54x | 0.1 | 2026-12-04T01:09:22.770672+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | DASH/USD | 32.718 | 58.652 | 63.480 | +1.80% | -0.33% | 0.68x | 8.3 | 2026-12-04T01:09:22.770672+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XAUT/USD | 3727.4 | 57.308 | 53.661 | +0.54% | +0.33% | 1.20x | 0.3 | 2026-12-04T01:09:22.770672+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 12 | CLOUD/USD | 0.0638 | 57.038 | 68.075 | +10.57% | -0.48% | 0.13x | 15.7 | 2026-12-04T01:09:22.770672+00:00 | Not calibrated | WEAK 29/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 88.072 | 0.10082 | +0.16% | 1.51x |
| 2 | XRP/USD | 70.972 | 0.87055 | +0.38% | 0.45x |
| 3 | CLOUD/USD | 68.075 | 0.0638 | -0.48% | 0.13x |
| 4 | ZEC/USD | 67.773 | 967.29 | -0.69% | 1.12x |
| 5 | XDG/USD | 66.891 | 0.057431 | -0.10% | 0.46x |
| 6 | SUI/USD | 66.737 | 0.6623 | -0.23% | 0.96x |
| 7 | SOL/USD | 64.475 | 69.68 | -0.25% | 0.99x |
| 8 | HBAR/USD | 64.403 | 0.05106 | -0.41% | 0.75x |
| 9 | XBT/USD | 64.001 | 53444.8 | +0.05% | 0.54x |
| 10 | DASH/USD | 63.480 | 32.718 | -0.33% | 0.68x |
| 11 | PAXG/USD | 58.035 | 3730.04 | +0.37% | 3.36x |
| 12 | XAUT/USD | 53.661 | 3727.4 | +0.33% | 1.20x |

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

- Persisted scans: 2931; predictions: 26849; observations: 1777940.
- Matured sampled outcomes across 1/6/24/48h: 73924; gap abstentions: 28844. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47240389708 · **Generation:** 2931 · **Legacy run:** 47240389708
**Main quote time:** 2026-12-04T01:09:29.211469+00:00 · **Legacy report time:** 2026-12-04T01:10:32.247616+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10082 | 94.00 | +0.16% | 1.51x | STRONG 82/100 | HIGH 67/100 | Watch |
| 2 | PAXG/USD | 3730.04 | 74.90 | +0.37% | 3.36x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD | 0.87055 | 67.41 | +0.38% | 0.45x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 4 | ZEC/USD | 967.29 | 65.54 | -0.69% | 1.12x | WEAK 38/100 | VERY_HIGH 74/100 | Watch |
| 5 | SUI/USD ⭐ | 0.6623 | 65.18 | -0.23% | 0.96x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 6 | SOL/USD ⭐ | 69.68 | 63.14 | -0.25% | 0.99x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 7 | XDG/USD | 0.057431 | 60.94 | -0.10% | 0.46x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 8 | HBAR/USD ⭐ | 0.05106 | 59.86 | -0.41% | 0.75x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 9 | XBT/USD | 53444.8 | 59.63 | +0.05% | 0.54x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 10 | DASH/USD | 32.718 | 58.65 | -0.33% | 0.68x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XAUT/USD | 3727.4 | 57.31 | +0.33% | 1.20x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 12 | CLOUD/USD | 0.0638 | 57.04 | -0.48% | 0.13x | WEAK 29/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10014 | 100.00 | +3.59% | 4.36x | 50461 | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | SUI/USD ⭐ | 0.6617 | 71.74 | +0.88% | 1.38x | 26935 | STRONG 91/100 | HIGH 55/100 | Watch |
| 3 | PEPE/USD | 3.37e-06 | 70.49 | +0.96% | 1.41x | 11552 | STRONG 80/100 | HIGH 55/100 | Watch |
| 4 | HBAR/USD ⭐ | 0.05106 | 67.53 | +0.89% | 1.28x | 18613 | STRONG 79/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD ⭐ | 69.66 | 65.34 | +0.58% | 1.06x | 99419 | STRONG 78/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ALGO/USD, SUI/USD, SOL/USD, HBAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
