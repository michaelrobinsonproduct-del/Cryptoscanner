# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T19:49:15.293189+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48389472692
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** af3911d2a4f8a11c1472f0ed5f5c876170c76603 (atomic ledger/results publication)
**Ledger generation:** 3582 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 49596.4 | 93.416 | 87.377 | +4.87% | +0.64% | 1.28x | 3.4 | 2026-12-09T19:49:08.076858+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 2 | HYPE/USD | 62.17 | 85.102 | 87.022 | +4.80% | +0.86% | 0.38x | 3.2 | 2026-12-09T19:49:08.076858+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ETH/USD | 1481.24 | 80.863 | 80.162 | +3.70% | +0.88% | 0.63x | 1.5 | 2026-12-09T19:49:08.076858+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | CAP/USD | 0.093104 | 71.389 | 66.097 | +11.66% | +0.23% | 1.41x | 32.0 | 2026-12-09T19:49:08.076858+00:00 | Not calibrated | STRONG 71/100 | HIGH 67/100 | Watch | WATCH |
| 5 | SOL/USD | 61.07 | 69.237 | 70.485 | +2.33% | +0.43% | 0.66x | 1.6 | 2026-12-09T19:49:08.076858+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | AERO/USD | 0.328 | 65.054 | 63.850 | +5.16% | +1.15% | 0.55x | 12.3 | 2026-12-09T19:49:08.076858+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | XMR/USD | 348.19 | 64.625 | 53.005 | +0.39% | -0.15% | 2.24x | 9.5 | 2026-12-09T19:49:08.076858+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 8 | VVV/USD | 23.763 | 63.624 | 64.367 | +3.33% | +0.75% | 0.55x | 8.4 | 2026-12-09T19:49:08.076858+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | DOT/USD | 0.5281 | 63.185 | 46.857 | +0.63% | +0.27% | 4.18x | 1.9 | 2026-12-09T19:49:08.076858+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XRP/USD | 0.79768 | 59.989 | 62.890 | +1.16% | +0.49% | 0.46x | 0.5 | 2026-12-09T19:49:08.076858+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | LTC/USD | 35.42 | 59.327 | 61.067 | +1.37% | +0.48% | 0.59x | 5.6 | 2026-12-09T19:49:08.076858+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ADA/USD | 0.128761 | 54.510 | 58.615 | +0.97% | +0.21% | 0.48x | 6.4 | 2026-12-09T19:49:08.076858+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 87.377 | 49596.4 | +0.64% | 1.28x |
| 2 | HYPE/USD | 87.022 | 62.17 | +0.86% | 0.38x |
| 3 | ETH/USD | 80.162 | 1481.24 | +0.88% | 0.63x |
| 4 | SOL/USD | 70.485 | 61.07 | +0.43% | 0.66x |
| 5 | CAP/USD | 66.097 | 0.093104 | +0.23% | 1.41x |
| 6 | VVV/USD | 64.367 | 23.763 | +0.75% | 0.55x |
| 7 | AERO/USD | 63.850 | 0.328 | +1.15% | 0.55x |
| 8 | XRP/USD | 62.890 | 0.79768 | +0.49% | 0.46x |
| 9 | LTC/USD | 61.067 | 35.42 | +0.48% | 0.59x |
| 10 | ADA/USD | 58.615 | 0.128761 | +0.21% | 0.48x |
| 11 | XMR/USD | 53.005 | 348.19 | -0.15% | 2.24x |
| 12 | DOT/USD | 46.857 | 0.5281 | +0.27% | 4.18x |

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

- Persisted scans: 3582; predictions: 33712; observations: 2170602.
- Matured sampled outcomes across 1/6/24/48h: 94603; gap abstentions: 36529. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48389472692 · **Generation:** 3582 · **Legacy run:** 48389472692
**Main quote time:** 2026-12-09T19:49:15.293189+00:00 · **Legacy report time:** 2026-12-09T19:49:42.539641+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 49596.4 | 93.42 | +0.64% | 1.28x | STRONG 92/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD | 62.17 | 85.10 | +0.86% | 0.38x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 3 | ETH/USD | 1481.24 | 80.86 | +0.88% | 0.63x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 4 | CAP/USD ⭐ | 0.093104 | 71.39 | +0.23% | 1.41x | STRONG 81/100 | HIGH 67/100 | Watch |
| 5 | SOL/USD | 61.07 | 69.24 | +0.43% | 0.66x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 6 | AERO/USD | 0.328 | 65.05 | +1.15% | 0.55x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |
| 7 | XMR/USD | 348.19 | 64.63 | -0.15% | 2.24x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 8 | VVV/USD | 23.763 | 63.62 | +0.75% | 0.55x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 9 | DOT/USD | 0.5281 | 63.19 | +0.27% | 4.18x | STRONG 87/100 | HIGH 55/100 | Watch |
| 10 | XRP/USD | 0.79768 | 59.99 | +0.49% | 0.46x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 11 | LTC/USD | 35.42 | 59.33 | +0.48% | 0.59x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 12 | ADA/USD | 0.128761 | 54.51 | +0.21% | 0.48x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 49602.8 | 97.69 | +0.64% | 1.28x | 167999 | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | TRUST/USD | 0.0788 | 86.67 | +1.06% | 1.99x | 16353 | STRONG 83/100 | HIGH 61/100 | Consider small entry |
| 3 | CAP/USD ⭐ | 0.092779 | 76.60 | +0.23% | 1.41x | 11810 | STRONG 88/100 | HIGH 61/100 | Watch |
| 4 | ZRO/USD | 0.658 | 72.91 | +1.23% | 1.94x | 2929 | STRONG 71/100 | HIGH 67/100 | Watch |

**Same-run overlap:** XBT/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
