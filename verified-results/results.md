# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T17:17:49.376015+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50515419786
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4188414bedad2ca3b8e6e1a59968b5f05fb5d0ce (atomic ledger/results publication)
**Ledger generation:** 4700 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03855 | 104.779 | 90.425 | +7.44% | -0.13% | 4.08x | 2.6 | 2026-12-19T17:17:41.301622+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TAO/USD | 180.9016 | 94.741 | 96.149 | +10.16% | -0.47% | 1.09x | 7.7 | 2026-12-19T17:17:41.301622+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XMR/USD | 378.02 | 93.101 | 91.164 | +5.60% | +0.00% | 1.19x | 6.1 | 2026-12-19T17:17:41.301622+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ETH/USD | 1557.67 | 88.759 | 74.874 | +2.84% | -0.22% | 4.60x | 0.1 | 2026-12-19T17:17:41.301622+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 47012.1 | 88.566 | 75.086 | +2.87% | -0.30% | 2.65x | 0.0 | 2026-12-19T17:17:41.301622+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 6 | LTC/USD | 43.15 | 88.089 | 74.475 | +3.28% | -0.28% | 2.95x | 7.0 | 2026-12-19T17:17:41.301622+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PEPE/USD | 4.158e-06 | 83.418 | 86.586 | +5.03% | +0.12% | 0.62x | 4.8 | 2026-12-19T17:17:41.301622+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | WLD/USD | 0.2615 | 79.132 | 82.860 | +11.47% | +0.54% | 0.36x | 7.7 | 2026-12-19T17:17:41.301622+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SOL/USD | 60.03 | 79.002 | 82.560 | +4.06% | -0.28% | 0.79x | 1.7 | 2026-12-19T17:17:41.301622+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0499751 | 76.550 | 77.022 | +4.36% | -0.26% | 1.08x | 0.9 | 2026-12-19T17:17:41.301622+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 11 | PUMP/USD | 0.002882 | 70.028 | 77.713 | +5.07% | -0.14% | 0.30x | 6.9 | 2026-12-19T17:17:41.301622+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XRP/USD | 0.79415 | 68.395 | 76.845 | +3.13% | -0.25% | 0.28x | 0.1 | 2026-12-19T17:17:41.301622+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.149 | 180.9016 | -0.47% | 1.09x |
| 2 | XMR/USD | 91.164 | 378.02 | +0.00% | 1.19x |
| 3 | NIGHT/USD | 90.425 | 0.03855 | -0.13% | 4.08x |
| 4 | PEPE/USD | 86.586 | 4.158e-06 | +0.12% | 0.62x |
| 5 | WLD/USD | 82.860 | 0.2615 | +0.54% | 0.36x |
| 6 | SOL/USD | 82.560 | 60.03 | -0.28% | 0.79x |
| 7 | PUMP/USD | 77.713 | 0.002882 | -0.14% | 0.30x |
| 8 | XDG/USD | 77.022 | 0.0499751 | -0.26% | 1.08x |
| 9 | XRP/USD | 76.845 | 0.79415 | -0.25% | 0.28x |
| 10 | XBT/USD | 75.086 | 47012.1 | -0.30% | 2.65x |
| 11 | ETH/USD | 74.874 | 1557.67 | -0.22% | 4.60x |
| 12 | LTC/USD | 74.475 | 43.15 | -0.28% | 2.95x |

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

- Persisted scans: 4700; predictions: 46264; observations: 2840112.
- Matured sampled outcomes across 1/6/24/48h: 136510; gap abstentions: 44618. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50515419786 · **Generation:** 4700 · **Legacy run:** 50515419786
**Main quote time:** 2026-12-19T17:17:49.376015+00:00 · **Legacy report time:** 2026-12-19T17:18:26.424218+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03855 | 104.78 | -0.13% | 4.08x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | TAO/USD | 180.9016 | 94.74 | -0.47% | 1.09x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 3 | XMR/USD | 378.02 | 93.10 | +0.00% | 1.19x | STRONG 72/100 | HIGH 62/100 | Watch |
| 4 | ETH/USD | 1557.67 | 88.76 | -0.22% | 4.60x | STRONG 74/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 47012.1 | 88.57 | -0.30% | 2.65x | STRONG 74/100 | HIGH 61/100 | Watch |
| 6 | LTC/USD | 43.15 | 88.09 | -0.28% | 2.95x | STRONG 74/100 | HIGH 61/100 | Watch |
| 7 | PEPE/USD | 4.158e-06 | 83.42 | +0.12% | 0.62x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 8 | WLD/USD | 0.2615 | 79.13 | +0.54% | 0.36x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 9 | SOL/USD | 60.03 | 79.00 | -0.28% | 0.79x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 10 | XDG/USD | 0.0499751 | 76.55 | -0.26% | 1.08x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 11 | PUMP/USD | 0.002882 | 70.03 | -0.14% | 0.30x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 12 | XRP/USD | 0.79415 | 68.40 | -0.25% | 0.28x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |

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
