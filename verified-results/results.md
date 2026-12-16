# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T05:14:44.639042+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49724045550
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 185af516a62c19c7b683d2d24b9deb2cd4a6f6ec (atomic ledger/results publication)
**Ledger generation:** 4340 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 42.41 | 91.314 | 83.668 | +4.43% | -0.07% | 1.80x | 4.7 | 2026-12-16T05:14:38.169125+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.8178 | 88.445 | 76.080 | +7.89% | +2.09% | 1.19x | 3.7 | 2026-12-16T05:14:38.169125+00:00 | Not calibrated | STRONG 79/100 | HIGH 67/100 | Watch | WATCH |
| 3 | HYPE/USD | 63.66 | 86.746 | 71.825 | +2.63% | -0.02% | 16.04x | 3.1 | 2026-12-16T05:14:38.169125+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 44992.5 | 83.277 | 66.916 | +1.70% | +0.27% | 3.03x | 0.0 | 2026-12-16T05:14:38.169125+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XMR/USD | 357.42 | 83.257 | 68.593 | +2.32% | -0.07% | 2.83x | 5.3 | 2026-12-16T05:14:38.169125+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ETH/USD | 1406.93 | 81.285 | 69.059 | +2.01% | +0.17% | 2.14x | 0.1 | 2026-12-16T05:14:38.169125+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 7 | PONS/USD | 0.148 | 78.025 | 73.043 | +7.79% | +0.54% | 1.23x | 6.8 | 2026-12-16T05:14:38.169125+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | XRP/USD | 0.74687 | 76.727 | 61.050 | +0.87% | +0.14% | 2.95x | 0.1 | 2026-12-16T05:14:38.169125+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 9 | TAO/USD | 150.6516 | 74.394 | 81.982 | +4.32% | -0.16% | 0.32x | 6.5 | 2026-12-16T05:14:38.169125+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | SOL/USD | 55.91 | 73.859 | 68.024 | +1.99% | +0.14% | 1.51x | 1.8 | 2026-12-16T05:14:38.169125+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ZEC/USD | 631.63 | 71.078 | 69.539 | +2.37% | +0.48% | 0.91x | 4.1 | 2026-12-16T05:14:38.169125+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 12 | VVV/USD | 24.123 | 70.707 | 78.715 | +4.80% | +0.18% | 0.11x | 7.5 | 2026-12-16T05:14:38.169125+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 83.668 | 42.41 | -0.07% | 1.80x |
| 2 | TAO/USD | 81.982 | 150.6516 | -0.16% | 0.32x |
| 3 | VVV/USD | 78.715 | 24.123 | +0.18% | 0.11x |
| 4 | TRUMP/USD | 76.080 | 0.8178 | +2.09% | 1.19x |
| 5 | PONS/USD | 73.043 | 0.148 | +0.54% | 1.23x |
| 6 | HYPE/USD | 71.825 | 63.66 | -0.02% | 16.04x |
| 7 | ZEC/USD | 69.539 | 631.63 | +0.48% | 0.91x |
| 8 | ETH/USD | 69.059 | 1406.93 | +0.17% | 2.14x |
| 9 | XMR/USD | 68.593 | 357.42 | -0.07% | 2.83x |
| 10 | SOL/USD | 68.024 | 55.91 | +0.14% | 1.51x |
| 11 | XBT/USD | 66.916 | 44992.5 | +0.27% | 3.03x |
| 12 | XRP/USD | 61.050 | 0.74687 | +0.14% | 2.95x |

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

- Persisted scans: 4340; predictions: 41974; observations: 2624079.
- Matured sampled outcomes across 1/6/24/48h: 123659; gap abstentions: 39145. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49724045550 · **Generation:** 4340 · **Legacy run:** 49724045550
**Main quote time:** 2026-12-16T05:14:44.639042+00:00 · **Legacy report time:** 2026-12-16T05:15:19.200470+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 42.41 | 91.31 | -0.07% | 1.80x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.8178 | 88.44 | +2.09% | 1.19x | STRONG 89/100 | HIGH 67/100 | Watch |
| 3 | HYPE/USD ⭐ | 63.66 | 86.75 | -0.02% | 16.04x | STRONG 83/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD | 44992.5 | 83.28 | +0.27% | 3.03x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 5 | XMR/USD ⭐ | 357.42 | 83.26 | -0.07% | 2.83x | STRONG 82/100 | HIGH 61/100 | Watch |
| 6 | ETH/USD | 1406.93 | 81.29 | +0.17% | 2.14x | STRONG 86/100 | HIGH 55/100 | Watch |
| 7 | PONS/USD ⭐ | 0.148 | 78.03 | +0.54% | 1.23x | STRONG 84/100 | VERY_HIGH 74/100 | Watch |
| 8 | XRP/USD | 0.74687 | 76.73 | +0.14% | 2.95x | STRONG 83/100 | HIGH 55/100 | Watch |
| 9 | TAO/USD | 150.6516 | 74.39 | -0.16% | 0.32x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 10 | SOL/USD | 55.91 | 73.86 | +0.14% | 1.51x | STRONG 72/100 | HIGH 55/100 | Watch |
| 11 | ZEC/USD | 631.63 | 71.08 | +0.48% | 0.91x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 12 | VVV/USD | 24.123 | 70.71 | +0.18% | 0.11x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63.66 | 88.63 | +0.08% | 11.25x | 17630 | STRONG 99/100 | HIGH 55/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.8184 | 81.29 | +2.49% | 1.52x | 4353 | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 3 | XMR/USD ⭐ | 357.42 | 75.78 | +0.12% | 2.41x | 10415 | STRONG 93/100 | HIGH 55/100 | Watch |
| 4 | PONS/USD ⭐ | 0.1481 | 74.49 | +0.82% | 1.30x | 4980 | STRONG 77/100 | VERY_HIGH 73/100 | Watch |
| 5 | TRUST/USD | 0.07778 | 74.13 | +0.32% | 1.19x | 4224 | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** TRUMP/USD, HYPE/USD, XMR/USD, PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
