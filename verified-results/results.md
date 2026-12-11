# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T09:45:34.350739+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48756160514
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4663c5ba038bf9d0e52994fe12c5de55e83b5418 (atomic ledger/results publication)
**Ledger generation:** 3780 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.120086 | 86.124 | 67.957 | +2.38% | +0.63% | 6.71x | 3.9 | 2026-12-11T09:45:27.255224+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SENT/USD | 0.024903 | 76.444 | 69.406 | +7.29% | +0.06% | 1.68x | 13.3 | 2026-12-11T09:45:27.255224+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | XMR/USD | 344.82 | 69.322 | 50.429 | +0.39% | +0.95% | 2.42x | 12.2 | 2026-12-11T09:45:27.255224+00:00 | Not calibrated | STRONG 85/100 | HIGH 61/100 | Watch | WATCH |
| 4 | AZTEC/USD | 0.009254 | 67.966 | 57.334 | +4.79% | +1.02% | 1.56x | 14.1 | 2026-12-11T09:45:27.255224+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | CAP/USD | 0.104852 | 64.944 | 66.745 | +4.53% | +0.15% | 0.75x | 8.5 | 2026-12-11T09:45:27.255224+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | LTC/USD | 36.34 | 63.389 | 58.270 | +0.86% | -0.19% | 1.61x | 5.5 | 2026-12-11T09:45:27.255224+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PAXG/USD | 3697.29 | 61.351 | 47.314 | +1.33% | -0.19% | 11.87x | 0.7 | 2026-12-11T09:45:27.255224+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XAUT/USD | 3707.4 | 59.587 | 44.655 | +1.38% | -0.01% | 67.21x | 0.3 | 2026-12-11T09:45:27.255224+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 9 | AKE/USD | 0.00056615 | 59.562 | 62.694 | +6.32% | +0.81% | 0.28x | 26.4 | 2026-12-11T09:45:27.255224+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 94/100 | Do nothing | WATCH |
| 10 | ADA/USD | 0.124814 | 57.364 | 42.099 | +0.43% | +0.05% | 7.21x | 4.8 | 2026-12-11T09:45:27.255224+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 11 | CC/USD | 0.06934 | 55.627 | 42.638 | +1.18% | +0.87% | 1.86x | 1.4 | 2026-12-11T09:45:27.255224+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5717 | 52.085 | 55.908 | +0.26% | +0.21% | 0.51x | 1.7 | 2026-12-11T09:45:27.255224+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SENT/USD | 69.406 | 0.024903 | +0.06% | 1.68x |
| 2 | XLM/USD | 67.957 | 0.120086 | +0.63% | 6.71x |
| 3 | CAP/USD | 66.745 | 0.104852 | +0.15% | 0.75x |
| 4 | AKE/USD | 62.694 | 0.00056615 | +0.81% | 0.28x |
| 5 | LTC/USD | 58.270 | 36.34 | -0.19% | 1.61x |
| 6 | AZTEC/USD | 57.334 | 0.009254 | +1.02% | 1.56x |
| 7 | SUI/USD | 55.908 | 0.5717 | +0.21% | 0.51x |
| 8 | XMR/USD | 50.429 | 344.82 | +0.95% | 2.42x |
| 9 | PAXG/USD | 47.314 | 3697.29 | -0.19% | 11.87x |
| 10 | XAUT/USD | 44.655 | 3707.4 | -0.01% | 67.21x |
| 11 | CC/USD | 42.638 | 0.06934 | +0.87% | 1.86x |
| 12 | ADA/USD | 42.099 | 0.124814 | +0.05% | 7.21x |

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

- Persisted scans: 3780; predictions: 35611; observations: 2288223.
- Matured sampled outcomes across 1/6/24/48h: 101607; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 695 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48756160514 · **Generation:** 3780 · **Legacy run:** 48756160514
**Main quote time:** 2026-12-11T09:45:34.350739+00:00 · **Legacy report time:** 2026-12-11T09:46:15.200066+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.120086 | 86.12 | +0.63% | 6.71x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SENT/USD ⭐ | 0.024903 | 76.44 | +0.06% | 1.68x | STRONG 78/100 | VERY_HIGH 73/100 | Watch |
| 3 | XMR/USD ⭐ | 344.82 | 69.32 | +0.95% | 2.42x | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 4 | AZTEC/USD ⭐ | 0.009254 | 67.97 | +1.02% | 1.56x | STRONG 84/100 | VERY_HIGH 73/100 | Watch |
| 5 | CAP/USD | 0.104852 | 64.94 | +0.15% | 0.75x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 6 | LTC/USD | 36.34 | 63.39 | -0.19% | 1.61x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 7 | PAXG/USD | 3697.29 | 61.35 | -0.19% | 11.87x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 8 | XAUT/USD | 3707.4 | 59.59 | -0.01% | 67.21x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 9 | AKE/USD | 0.00056615 | 59.56 | +0.81% | 0.28x | MODERATE 50/100 | EXTREME 94/100 | Do nothing |
| 10 | ADA/USD | 0.124814 | 57.36 | +0.05% | 7.21x | STRONG 74/100 | HIGH 55/100 | Watch |
| 11 | CC/USD ⭐ | 0.06934 | 55.63 | +0.87% | 1.86x | STRONG 83/100 | HIGH 60/100 | Consider small entry |
| 12 | SUI/USD | 0.5717 | 52.08 | +0.21% | 0.51x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AZTEC/USD ⭐ | 0.009254 | 75.66 | +1.02% | 1.56x | 2627 | STRONG 88/100 | VERY_HIGH 73/100 | Watch |
| 2 | XLM/USD ⭐ | 0.120086 | 74.42 | +0.63% | 6.71x | 9367 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PONS/USD | 0.11 | 73.88 | +0.27% | 1.50x | 4690 | STRONG 77/100 | HIGH 66/100 | Consider small entry |
| 4 | SENT/USD ⭐ | 0.024867 | 73.49 | +0.06% | 1.68x | 4085 | STRONG 77/100 | VERY_HIGH 73/100 | Watch |
| 5 | CC/USD ⭐ | 0.06953 | 60.76 | +0.87% | 1.86x | 4592 | STRONG 85/100 | HIGH 60/100 | Consider small entry |
| 6 | XMR/USD ⭐ | 344.82 | 56.94 | +0.95% | 2.42x | 9574 | STRONG 93/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XLM/USD, SENT/USD, XMR/USD, AZTEC/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
