# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T08:57:30.026832+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49248682848
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8b15e7bae249880f03a9cd206c19b8d90ff4c108 (atomic ledger/results publication)
**Ledger generation:** 4089 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00743 | 75.833 | 69.766 | +9.91% | +0.13% | 1.54x | 26.9 | 2026-12-14T08:57:20.908853+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 2 | XDC/USD | 0.02475 | 66.526 | 47.471 | +3.43% | +0.81% | 2.98x | 16.2 | 2026-12-14T08:57:20.908853+00:00 | Not calibrated | STRONG 83/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09467 | 62.034 | 49.500 | +1.85% | -0.49% | 3.52x | 8.4 | 2026-12-14T08:57:20.908853+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 4 | UNI/USD | 4.0138 | 61.956 | 46.180 | +1.47% | +0.16% | 2.52x | 4.5 | 2026-12-14T08:57:20.908853+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 5 | CRO/USD | 0.03575 | 56.557 | 64.846 | +8.43% | -0.20% | 0.27x | 25.3 | 2026-12-14T08:57:20.908853+00:00 | Not calibrated | WEAK 23/100 | EXTREME 93/100 | Do nothing | WATCH |
| 6 | XPL/USD | 0.02692 | 51.795 | 45.874 | +2.40% | +1.17% | 1.01x | 7.5 | 2026-12-14T08:57:20.908853+00:00 | Not calibrated | MODERATE 61/100 | HIGH 67/100 | Watch | WATCH |
| 7 | DOT/USD | 0.5603 | 51.313 | 36.670 | +0.72% | -0.07% | 3.38x | 1.8 | 2026-12-14T08:57:20.908853+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 8 | HBAR/USD | 0.04784 | 45.658 | 39.740 | +1.33% | -0.02% | 1.60x | 4.2 | 2026-12-14T08:57:20.908853+00:00 | Not calibrated | WEAK 43/100 | HIGH 66/100 | Watch | WATCH |
| 9 | TIA/USD | 0.2405 | 44.992 | 45.607 | +2.21% | +0.42% | 0.73x | 4.2 | 2026-12-14T08:57:20.908853+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | XCN/USD | 0.002591 | 39.957 | 24.764 | +0.39% | +0.04% | 2.88x | 19.3 | 2026-12-14T08:57:20.908853+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 11 | TRX/USD | 0.277494 | 37.001 | 37.359 | +0.47% | +0.06% | 0.93x | 0.5 | 2026-12-14T08:57:20.908853+00:00 | Not calibrated | WEAK 39/100 | HIGH 67/100 | Watch | WATCH |
| 12 | CC/USD | 0.07086 | 36.207 | 34.890 | +1.04% | -0.11% | 1.19x | 9.9 | 2026-12-14T08:57:20.908853+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 69.766 | 0.00743 | +0.13% | 1.54x |
| 2 | CRO/USD | 64.846 | 0.03575 | -0.20% | 0.27x |
| 3 | ALGO/USD | 49.500 | 0.09467 | -0.49% | 3.52x |
| 4 | XDC/USD | 47.471 | 0.02475 | +0.81% | 2.98x |
| 5 | UNI/USD | 46.180 | 4.0138 | +0.16% | 2.52x |
| 6 | XPL/USD | 45.874 | 0.02692 | +1.17% | 1.01x |
| 7 | TIA/USD | 45.607 | 0.2405 | +0.42% | 0.73x |
| 8 | HBAR/USD | 39.740 | 0.04784 | -0.02% | 1.60x |
| 9 | TRX/USD | 37.359 | 0.277494 | +0.06% | 0.93x |
| 10 | DOT/USD | 36.670 | 0.5603 | -0.07% | 3.38x |
| 11 | CC/USD | 34.890 | 0.07086 | -0.11% | 1.19x |
| 12 | XCN/USD | 24.764 | 0.002591 | +0.04% | 2.88x |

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

- Persisted scans: 4089; predictions: 39261; observations: 2473934.
- Matured sampled outcomes across 1/6/24/48h: 116396; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49248682848 · **Generation:** 4089 · **Legacy run:** 49248682848
**Main quote time:** 2026-12-14T08:57:30.026832+00:00 · **Legacy report time:** 2026-12-14T08:58:27.145877+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00743 | 75.83 | +0.13% | 1.54x | STRONG 73/100 | HIGH 67/100 | Watch |
| 2 | XDC/USD ⭐ | 0.02475 | 66.53 | +0.81% | 2.98x | STRONG 93/100 | VERY_HIGH 73/100 | Watch |
| 3 | ALGO/USD | 0.09467 | 62.03 | -0.49% | 3.52x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 4 | UNI/USD ⭐ | 4.0138 | 61.96 | +0.16% | 2.52x | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | CRO/USD | 0.03575 | 56.56 | -0.20% | 0.27x | WEAK 23/100 | EXTREME 93/100 | Do nothing |
| 6 | XPL/USD ⭐ | 0.02692 | 51.79 | +1.17% | 1.01x | STRONG 71/100 | HIGH 67/100 | Watch |
| 7 | DOT/USD | 0.5603 | 51.31 | -0.07% | 3.38x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 8 | HBAR/USD | 0.04784 | 45.66 | -0.02% | 1.60x | WEAK 43/100 | HIGH 66/100 | Watch |
| 9 | TIA/USD | 0.2405 | 44.99 | +0.42% | 0.73x | MODERATE 52/100 | VERY_HIGH 75/100 | Watch |
| 10 | XCN/USD | 0.002591 | 39.96 | +0.04% | 2.88x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 11 | TRX/USD | 0.277494 | 37.00 | +0.06% | 0.93x | WEAK 39/100 | HIGH 67/100 | Watch |
| 12 | CC/USD | 0.07086 | 36.21 | -0.11% | 1.19x | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00745 | 77.52 | +0.13% | 1.54x | 4472 | STRONG 79/100 | HIGH 61/100 | Watch |
| 2 | XDC/USD ⭐ | 0.02475 | 73.64 | +0.81% | 2.98x | 2546 | STRONG 97/100 | VERY_HIGH 73/100 | Watch |
| 3 | ETH/USD | 1471.79 | 61.46 | +0.07% | 2.81x | 28871 | STRONG 76/100 | HIGH 55/100 | Watch |
| 4 | UNI/USD ⭐ | 4.0138 | 60.56 | +0.16% | 2.52x | 4882 | STRONG 85/100 | HIGH 55/100 | Watch |
| 5 | XPL/USD ⭐ | 0.02684 | 52.41 | +1.17% | 1.01x | 4706 | STRONG 71/100 | HIGH 67/100 | Watch |

**Same-run overlap:** MON/USD, XDC/USD, UNI/USD, XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
