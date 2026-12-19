# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T12:35:22.691472+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50487019594
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e61cce2d40cc5399840b8ee07d20f3859d8d4407 (atomic ledger/results publication)
**Ledger generation:** 4680 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 4.164e-06 | 99.244 | 87.897 | +5.18% | -0.53% | 2.40x | 2.4 | 2026-12-19T12:35:14.537856+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TAO/USD | 180 | 98.207 | 96.709 | +9.61% | +0.26% | 1.02x | 6.6 | 2026-12-19T12:35:14.537856+00:00 | Not calibrated | STRONG 84/100 | HIGH 62/100 | Watch | WATCH |
| 3 | SUI/USD | 0.6126 | 92.249 | 79.444 | +3.73% | -0.44% | 4.86x | 3.3 | 2026-12-19T12:35:14.537856+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XRP/USD | 0.79541 | 91.352 | 77.550 | +3.29% | -0.24% | 3.96x | 1.0 | 2026-12-19T12:35:14.537856+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03885 | 89.718 | 90.378 | +8.28% | -0.21% | 1.04x | 7.7 | 2026-12-19T12:35:14.537856+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0498411 | 89.445 | 76.418 | +4.08% | -0.39% | 2.60x | 1.3 | 2026-12-19T12:35:14.537856+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 60.21 | 85.575 | 84.747 | +4.37% | -0.30% | 1.23x | 1.7 | 2026-12-19T12:35:14.537856+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 8 | WLD/USD | 0.2551 | 84.137 | 79.916 | +8.74% | -1.32% | 2.08x | 11.7 | 2026-12-19T12:35:14.537856+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 9 | XBT/USD | 47109 | 76.658 | 76.570 | +3.08% | -0.12% | 1.07x | 0.0 | 2026-12-19T12:35:14.537856+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 10 | PROS/USD | 0.5829 | 75.879 | 76.022 | +9.16% | +0.73% | 0.62x | 1.7 | 2026-12-19T12:35:14.537856+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | LTC/USD | 43.14 | 74.812 | 75.467 | +3.26% | +0.14% | 0.86x | 4.6 | 2026-12-19T12:35:14.537856+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XLM/USD | 0.11959 | 69.608 | 63.505 | +1.31% | -0.50% | 1.86x | 1.3 | 2026-12-19T12:35:14.537856+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.709 | 180 | +0.26% | 1.02x |
| 2 | NIGHT/USD | 90.378 | 0.03885 | -0.21% | 1.04x |
| 3 | PEPE/USD | 87.897 | 4.164e-06 | -0.53% | 2.40x |
| 4 | SOL/USD | 84.747 | 60.21 | -0.30% | 1.23x |
| 5 | WLD/USD | 79.916 | 0.2551 | -1.32% | 2.08x |
| 6 | SUI/USD | 79.444 | 0.6126 | -0.44% | 4.86x |
| 7 | XRP/USD | 77.550 | 0.79541 | -0.24% | 3.96x |
| 8 | XBT/USD | 76.570 | 47109 | -0.12% | 1.07x |
| 9 | XDG/USD | 76.418 | 0.0498411 | -0.39% | 2.60x |
| 10 | PROS/USD | 76.022 | 0.5829 | +0.73% | 0.62x |
| 11 | LTC/USD | 75.467 | 43.14 | +0.14% | 0.86x |
| 12 | XLM/USD | 63.505 | 0.11959 | -0.50% | 1.86x |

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

- Persisted scans: 4680; predictions: 46024; observations: 2828093.
- Matured sampled outcomes across 1/6/24/48h: 136030; gap abstentions: 44203. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50487019594 · **Generation:** 4680 · **Legacy run:** 50487019594
**Main quote time:** 2026-12-19T12:35:22.691472+00:00 · **Legacy report time:** 2026-12-19T12:35:50.589950+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 4.164e-06 | 99.24 | -0.53% | 2.40x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | TAO/USD ⭐ | 180 | 98.21 | +0.26% | 1.02x | STRONG 94/100 | HIGH 62/100 | Watch |
| 3 | SUI/USD | 0.6126 | 92.25 | -0.44% | 4.86x | STRONG 76/100 | HIGH 61/100 | Watch |
| 4 | XRP/USD | 0.79541 | 91.35 | -0.24% | 3.96x | STRONG 76/100 | HIGH 61/100 | Watch |
| 5 | NIGHT/USD | 0.03885 | 89.72 | -0.21% | 1.04x | MODERATE 55/100 | HIGH 68/100 | Watch |
| 6 | XDG/USD | 0.0498411 | 89.44 | -0.39% | 2.60x | STRONG 75/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 60.21 | 85.57 | -0.30% | 1.23x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 8 | WLD/USD | 0.2551 | 84.14 | -1.32% | 2.08x | MODERATE 67/100 | VERY_HIGH 71/100 | Do nothing |
| 9 | XBT/USD | 47109 | 76.66 | -0.12% | 1.07x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 10 | PROS/USD | 0.5829 | 75.88 | +0.73% | 0.62x | MODERATE 68/100 | VERY_HIGH 75/100 | Watch |
| 11 | LTC/USD | 43.14 | 74.81 | +0.14% | 0.86x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 12 | XLM/USD | 0.11959 | 69.61 | -0.50% | 1.86x | MODERATE 55/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 180.2611 | 94.87 | +0.26% | 1.02x | 13515 | STRONG 92/100 | HIGH 62/100 | Watch |
| 2 | XMR/USD | 369.14 | 79.09 | +0.24% | 1.08x | 10930 | STRONG 75/100 | HIGH 62/100 | Watch |

**Same-run overlap:** TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
