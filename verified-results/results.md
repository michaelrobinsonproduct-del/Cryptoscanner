# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T17:59:03.990386+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48123878812
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bf20f637f7f112c7d39fc2ea27b82fc52fc682e0 (atomic ledger/results publication)
**Ledger generation:** 3435 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 589; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.0978 | 102.611 | 78.197 | +11.01% | +1.88% | 5.25x | 20.4 | 2026-12-08T17:58:57.293967+00:00 | Not calibrated | STRONG 95/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | XMR/USD | 338.13 | 96.879 | 96.305 | +7.06% | +0.02% | 1.05x | 7.4 | 2026-12-08T17:58:57.293967+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 3 | AAVE/USD | 90.49 | 94.263 | 81.412 | +6.61% | -0.43% | 4.12x | 5.5 | 2026-12-08T17:58:57.293967+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.708e-06 | 82.141 | 69.548 | +3.29% | -0.48% | 4.17x | 2.7 | 2026-12-08T17:58:57.293967+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ANTS/USD | 0.2926 | 79.924 | 69.296 | +6.21% | +1.53% | 1.30x | 13.7 | 2026-12-08T17:58:57.293967+00:00 | Not calibrated | STRONG 70/100 | HIGH 66/100 | Watch | WATCH |
| 6 | SYRUP/USD | 0.07246 | 78.961 | 65.954 | +6.09% | -0.40% | 4.08x | 15.2 | 2026-12-08T17:58:57.293967+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | XRP/USD | 0.79556 | 78.676 | 62.605 | +1.11% | +0.21% | 2.52x | 0.4 | 2026-12-08T17:58:57.293967+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | BILL/USD | 0.00414 | 70.832 | 68.254 | +9.73% | +1.00% | 0.76x | 16.9 | 2026-12-08T17:58:57.293967+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | ADA/USD | 0.129605 | 69.973 | 54.254 | +0.31% | +0.14% | 9.27x | 4.8 | 2026-12-08T17:58:57.293967+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 10 | HYPE/USD | 58.74 | 59.539 | 64.928 | +1.66% | +0.10% | 0.41x | 3.4 | 2026-12-08T17:58:57.293967+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | APE/USD | 0.04108 | 58.782 | 62.352 | +5.60% | -0.44% | 0.86x | 19.5 | 2026-12-08T17:58:57.293967+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 12 | SOL/USD | 60.06 | 57.576 | 64.706 | +1.62% | +0.18% | 0.20x | 3.3 | 2026-12-08T17:58:57.293967+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 96.305 | 338.13 | +0.02% | 1.05x |
| 2 | AAVE/USD | 81.412 | 90.49 | -0.43% | 4.12x |
| 3 | ENA/USD | 78.197 | 0.0978 | +1.88% | 5.25x |
| 4 | PEPE/USD | 69.548 | 3.708e-06 | -0.48% | 4.17x |
| 5 | ANTS/USD | 69.296 | 0.2926 | +1.53% | 1.30x |
| 6 | BILL/USD | 68.254 | 0.00414 | +1.00% | 0.76x |
| 7 | SYRUP/USD | 65.954 | 0.07246 | -0.40% | 4.08x |
| 8 | HYPE/USD | 64.928 | 58.74 | +0.10% | 0.41x |
| 9 | SOL/USD | 64.706 | 60.06 | +0.18% | 0.20x |
| 10 | XRP/USD | 62.605 | 0.79556 | +0.21% | 2.52x |
| 11 | APE/USD | 62.352 | 0.04108 | -0.44% | 0.86x |
| 12 | ADA/USD | 54.254 | 0.129605 | +0.14% | 9.27x |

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

- Persisted scans: 3435; predictions: 32140; observations: 2083149.
- Matured sampled outcomes across 1/6/24/48h: 91759; gap abstentions: 34530. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48123878812 · **Generation:** 3435 · **Legacy run:** 48123878812
**Main quote time:** 2026-12-08T17:59:03.990386+00:00 · **Legacy report time:** 2026-12-08T17:59:40.032781+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.0978 | 102.61 | +1.88% | 5.25x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | XMR/USD | 338.13 | 96.88 | +0.02% | 1.05x | STRONG 73/100 | HIGH 62/100 | Watch |
| 3 | AAVE/USD | 90.49 | 94.26 | -0.43% | 4.12x | STRONG 77/100 | HIGH 61/100 | Watch |
| 4 | PEPE/USD | 3.708e-06 | 82.14 | -0.48% | 4.17x | STRONG 71/100 | HIGH 61/100 | Watch |
| 5 | ANTS/USD ⭐ | 0.2926 | 79.92 | +1.53% | 1.30x | STRONG 80/100 | HIGH 66/100 | Watch |
| 6 | SYRUP/USD | 0.07246 | 78.96 | -0.40% | 4.08x | MODERATE 64/100 | VERY_HIGH 79/100 | Watch |
| 7 | XRP/USD ⭐ | 0.79556 | 78.68 | +0.21% | 2.52x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | BILL/USD | 0.00414 | 70.83 | +1.00% | 0.76x | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |
| 9 | ADA/USD | 0.129605 | 69.97 | +0.14% | 9.27x | STRONG 80/100 | HIGH 55/100 | Watch |
| 10 | HYPE/USD | 58.74 | 59.54 | +0.10% | 0.41x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 11 | APE/USD | 0.04108 | 58.78 | -0.44% | 0.86x | WEAK 29/100 | VERY_HIGH 79/100 | Do nothing |
| 12 | SOL/USD | 60.06 | 57.58 | +0.18% | 0.20x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.098 | 91.71 | +1.88% | 5.25x | 3817 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | XDC/USD | 0.0257 | 84.38 | +0.82% | 4.54x | 4380 | STRONG 92/100 | HIGH 66/100 | Consider small entry |
| 3 | ANTS/USD ⭐ | 0.2924 | 77.39 | +1.53% | 1.30x | 9380 | STRONG 79/100 | HIGH 66/100 | Watch |
| 4 | XRP/USD ⭐ | 0.79506 | 71.06 | +0.21% | 2.52x | 30356 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ENA/USD, ANTS/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
