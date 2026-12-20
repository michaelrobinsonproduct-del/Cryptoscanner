# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T13:17:59.797535+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50629342655
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 755a05a0d08abb71be28c8c1b3f474f9a608faf5 (atomic ledger/results publication)
**Ledger generation:** 4784 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 30.849 | 113.653 | 94.646 | +7.96% | +2.01% | 1.89x | 10.7 | 2026-12-20T13:17:51.129932+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.10923 | 91.746 | 71.509 | +4.55% | +1.05% | 2.83x | 6.4 | 2026-12-20T13:17:51.129932+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PIEVERSE/USD | 3.8634 | 89.408 | 68.620 | +7.45% | +1.16% | 10.24x | 20.5 | 2026-12-20T13:17:51.129932+00:00 | Not calibrated | STRONG 90/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | SOL/USD | 60.94 | 84.496 | 62.078 | +1.13% | +1.48% | 9.55x | 1.6 | 2026-12-20T13:17:51.129932+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XRP/USD | 0.79584 | 78.961 | 57.453 | +0.36% | +1.30% | 2.69x | 0.1 | 2026-12-20T13:17:51.129932+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | STRK/USD | 0.0496 | 75.787 | 80.243 | +11.51% | -0.62% | 0.86x | 14.1 | 2026-12-20T13:17:51.129932+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0508064 | 74.401 | 51.010 | +1.37% | +1.68% | 49.44x | 0.9 | 2026-12-20T13:17:51.129932+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | HYPE/USD | 66.75 | 74.109 | 55.489 | +0.39% | +0.72% | 14.34x | 4.5 | 2026-12-20T13:17:51.129932+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | LINK/USD | 8.03461 | 68.506 | 49.958 | +1.68% | +0.71% | 13.77x | 5.7 | 2026-12-20T13:17:51.129932+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.04005 | 66.260 | 55.971 | +2.67% | +0.99% | 1.53x | 2.5 | 2026-12-20T13:17:51.129932+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ADA/USD | 0.13434 | 63.872 | 41.769 | +0.58% | +1.42% | 7.74x | 7.4 | 2026-12-20T13:17:51.129932+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 12 | EIGEN/USD | 0.0886 | 56.782 | 55.836 | +4.85% | +0.91% | 0.64x | 22.6 | 2026-12-20T13:17:51.129932+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.646 | 30.849 | +2.01% | 1.89x |
| 2 | STRK/USD | 80.243 | 0.0496 | -0.62% | 0.86x |
| 3 | ALGO/USD | 71.509 | 0.10923 | +1.05% | 2.83x |
| 4 | PIEVERSE/USD | 68.620 | 3.8634 | +1.16% | 10.24x |
| 5 | SOL/USD | 62.078 | 60.94 | +1.48% | 9.55x |
| 6 | XRP/USD | 57.453 | 0.79584 | +1.30% | 2.69x |
| 7 | NIGHT/USD | 55.971 | 0.04005 | +0.99% | 1.53x |
| 8 | EIGEN/USD | 55.836 | 0.0886 | +0.91% | 0.64x |
| 9 | HYPE/USD | 55.489 | 66.75 | +0.72% | 14.34x |
| 10 | XDG/USD | 51.010 | 0.0508064 | +1.68% | 49.44x |
| 11 | LINK/USD | 49.958 | 8.03461 | +0.71% | 13.77x |
| 12 | ADA/USD | 41.769 | 0.13434 | +1.42% | 7.74x |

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

- Persisted scans: 4784; predictions: 47051; observations: 2890698.
- Matured sampled outcomes across 1/6/24/48h: 138931; gap abstentions: 45719. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50629342655 · **Generation:** 4784 · **Legacy run:** 50629342655
**Main quote time:** 2026-12-20T13:17:59.797535+00:00 · **Legacy report time:** 2026-12-20T13:18:40.185198+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 30.849 | 113.65 | +2.01% | 1.89x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10923 | 91.75 | +1.05% | 2.83x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PIEVERSE/USD ⭐ | 3.8634 | 89.41 | +1.16% | 10.24x | STRONG 100/100 | VERY_HIGH 72/100 | Watch |
| 4 | SOL/USD ⭐ | 60.94 | 84.50 | +1.48% | 9.55x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.79584 | 78.96 | +1.30% | 2.69x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | STRK/USD | 0.0496 | 75.79 | -0.62% | 0.86x | WEAK 38/100 | VERY_HIGH 74/100 | Watch |
| 7 | XDG/USD | 0.0508064 | 74.40 | +1.68% | 49.44x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 8 | HYPE/USD ⭐ | 66.75 | 74.11 | +0.72% | 14.34x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | LINK/USD ⭐ | 8.03461 | 68.51 | +0.71% | 13.77x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 10 | NIGHT/USD ⭐ | 0.04005 | 66.26 | +0.99% | 1.53x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 11 | ADA/USD | 0.13434 | 63.87 | +1.42% | 7.74x | STRONG 87/100 | HIGH 55/100 | Watch |
| 12 | EIGEN/USD | 0.0886 | 56.78 | +0.91% | 0.64x | MODERATE 48/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 30.945 | 94.62 | +2.01% | 1.89x | 8992 | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10913 | 92.19 | +1.05% | 2.83x | 6937 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PIEVERSE/USD ⭐ | 3.8634 | 83.79 | +1.16% | 10.24x | 3411 | STRONG 97/100 | VERY_HIGH 72/100 | Watch |
| 4 | PONS/USD | 0.1643 | 83.00 | +4.93% | 2.09x | 3621 | STRONG 91/100 | VERY_HIGH 83/100 | Watch |
| 5 | NIGHT/USD ⭐ | 0.04018 | 78.27 | +0.99% | 1.53x | 13046 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD ⭐ | 60.99 | 75.71 | +1.48% | 9.55x | 27184 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | PEARL/USD | 1.5043 | 64.23 | +1.07% | 1.24x | 7708 | MODERATE 57/100 | VERY_HIGH 79/100 | Watch |
| 8 | XRP/USD ⭐ | 0.796 | 62.95 | +1.30% | 2.69x | 17378 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 9 | LINK/USD ⭐ | 8.03209 | 61.30 | +0.71% | 13.77x | 3991 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 10 | HYPE/USD ⭐ | 66.75 | 60.87 | +0.72% | 14.34x | 7586 | STRONG 95/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** VVV/USD, ALGO/USD, PIEVERSE/USD, SOL/USD, XRP/USD, HYPE/USD, LINK/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
