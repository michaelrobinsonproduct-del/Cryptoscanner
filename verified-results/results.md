# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T22:22:20.755102+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50546539902
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 855d98208e20dd21ad60a07290431a76e82ad0d2 (atomic ledger/results publication)
**Ledger generation:** 4722 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 44.08 | 100.768 | 92.401 | +5.50% | +0.59% | 1.54x | 2.3 | 2026-12-19T22:22:14.428261+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XMR/USD | 379.89 | 97.822 | 92.460 | +6.12% | -0.54% | 1.80x | 10.8 | 2026-12-19T22:22:14.428261+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |
| 3 | TAO/USD | 178.6848 | 94.437 | 96.724 | +8.81% | +0.40% | 0.57x | 6.6 | 2026-12-19T22:22:14.428261+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XBT/USD | 47126.5 | 87.318 | 76.838 | +3.12% | +0.16% | 1.97x | 0.0 | 2026-12-19T22:22:14.428261+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03872 | 85.692 | 86.276 | +7.92% | +0.16% | 0.86x | 7.8 | 2026-12-19T22:22:14.428261+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 6 | PEPE/USD | 4.161e-06 | 82.766 | 87.534 | +5.10% | +0.05% | 0.50x | 4.8 | 2026-12-19T22:22:14.428261+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 60.12 | 82.359 | 83.654 | +4.21% | +0.02% | 0.86x | 1.7 | 2026-12-19T22:22:14.428261+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 8 | ETH/USD | 1559.06 | 80.239 | 75.516 | +2.94% | +0.20% | 1.37x | 0.1 | 2026-12-19T22:22:14.428261+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 9 | SUI/USD | 0.6085 | 78.683 | 75.395 | +3.03% | +0.12% | 1.27x | 1.6 | 2026-12-19T22:22:14.428261+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0501019 | 77.548 | 79.663 | +4.62% | -0.07% | 0.82x | 0.4 | 2026-12-19T22:22:14.428261+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 11 | PUMP/USD | 0.002909 | 76.943 | 78.882 | +6.05% | -0.27% | 0.94x | 6.9 | 2026-12-19T22:22:14.428261+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XRP/USD | 0.79367 | 73.885 | 76.345 | +3.07% | +0.03% | 0.74x | 0.3 | 2026-12-19T22:22:14.428261+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.724 | 178.6848 | +0.40% | 0.57x |
| 2 | XMR/USD | 92.460 | 379.89 | -0.54% | 1.80x |
| 3 | LTC/USD | 92.401 | 44.08 | +0.59% | 1.54x |
| 4 | PEPE/USD | 87.534 | 4.161e-06 | +0.05% | 0.50x |
| 5 | NIGHT/USD | 86.276 | 0.03872 | +0.16% | 0.86x |
| 6 | SOL/USD | 83.654 | 60.12 | +0.02% | 0.86x |
| 7 | XDG/USD | 79.663 | 0.0501019 | -0.07% | 0.82x |
| 8 | PUMP/USD | 78.882 | 0.002909 | -0.27% | 0.94x |
| 9 | XBT/USD | 76.838 | 47126.5 | +0.16% | 1.97x |
| 10 | XRP/USD | 76.345 | 0.79367 | +0.03% | 0.74x |
| 11 | ETH/USD | 75.516 | 1559.06 | +0.20% | 1.37x |
| 12 | SUI/USD | 75.395 | 0.6085 | +0.12% | 1.27x |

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

- Persisted scans: 4722; predictions: 46528; observations: 2853355.
- Matured sampled outcomes across 1/6/24/48h: 137086; gap abstentions: 45014. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50546539902 · **Generation:** 4722 · **Legacy run:** 50546539902
**Main quote time:** 2026-12-19T22:22:20.755102+00:00 · **Legacy report time:** 2026-12-19T22:22:57.591957+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 44.08 | 100.77 | +0.59% | 1.54x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD | 379.89 | 97.82 | -0.54% | 1.80x | MODERATE 64/100 | HIGH 67/100 | Watch |
| 3 | TAO/USD | 178.6848 | 94.44 | +0.40% | 0.57x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 4 | XBT/USD ⭐ | 47126.5 | 87.32 | +0.16% | 1.97x | STRONG 89/100 | HIGH 55/100 | Watch |
| 5 | NIGHT/USD | 0.03872 | 85.69 | +0.16% | 0.86x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 6 | PEPE/USD | 4.161e-06 | 82.77 | +0.05% | 0.50x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD | 60.12 | 82.36 | +0.02% | 0.86x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 8 | ETH/USD ⭐ | 1559.06 | 80.24 | +0.20% | 1.37x | STRONG 95/100 | HIGH 55/100 | Watch |
| 9 | SUI/USD ⭐ | 0.6085 | 78.68 | +0.12% | 1.27x | STRONG 74/100 | HIGH 55/100 | Watch |
| 10 | XDG/USD | 0.0501019 | 77.55 | -0.07% | 0.82x | WEAK 44/100 | HIGH 68/100 | Watch |
| 11 | PUMP/USD | 0.002909 | 76.94 | -0.27% | 0.94x | WEAK 43/100 | HIGH 68/100 | Watch |
| 12 | XRP/USD | 0.79367 | 73.89 | +0.03% | 0.74x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 44.17 | 94.88 | +0.59% | 1.54x | 16794 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 47143.2 | 94.20 | +0.16% | 1.97x | 140541 | STRONG 92/100 | HIGH 55/100 | Watch |
| 3 | UNI/USD | 4.5356 | 91.76 | +0.40% | 4.51x | 6926 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1559.81 | 89.78 | +0.20% | 1.37x | 46119 | STRONG 100/100 | HIGH 55/100 | Watch |
| 5 | SUI/USD ⭐ | 0.6092 | 87.94 | +0.12% | 1.27x | 7695 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LTC/USD, XBT/USD, ETH/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
