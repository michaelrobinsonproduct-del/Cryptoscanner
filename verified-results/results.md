# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T17:06:17.434728+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48831178948
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 65f0ef49ac3b0d283a44ec42b408a4dbe8959f30 (atomic ledger/results publication)
**Ledger generation:** 3813 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 38.82 | 106.064 | 98.712 | +7.74% | +0.81% | 1.33x | 2.6 | 2026-12-11T17:06:09.629404+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | GRASS/USD | 0.326 | 99.809 | 77.495 | +7.27% | +1.46% | 2.51x | 15.4 | 2026-12-11T17:06:09.629404+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | SENT/USD | 0.025579 | 92.633 | 75.025 | +10.21% | +1.40% | 2.06x | 2.0 | 2026-12-11T17:06:09.629404+00:00 | Not calibrated | STRONG 100/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | XLM/USD | 0.12134 | 81.537 | 70.397 | +3.45% | +0.91% | 1.66x | 4.0 | 2026-12-11T17:06:09.629404+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | TRUST/USD | 0.08087 | 76.183 | 72.574 | +8.07% | +0.55% | 1.08x | 21.0 | 2026-12-11T17:06:09.629404+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | SUI/USD | 0.5735 | 76.090 | 56.436 | +0.58% | +0.93% | 5.52x | 5.2 | 2026-12-11T17:06:09.629404+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ALGO/USD | 0.10088 | 75.452 | 80.857 | +4.47% | -0.59% | 0.75x | 10.9 | 2026-12-11T17:06:09.629404+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | BCH/USD | 186.23 | 73.228 | 50.533 | +2.48% | +1.54% | 4.05x | 4.8 | 2026-12-11T17:06:09.629404+00:00 | Not calibrated | STRONG 92/100 | HIGH 60/100 | Consider small entry | WATCH |
| 9 | DOT/USD | 0.5472 | 58.632 | 51.774 | +2.64% | +0.86% | 1.25x | 1.8 | 2026-12-11T17:06:09.629404+00:00 | Not calibrated | MODERATE 64/100 | HIGH 60/100 | Watch | WATCH |
| 10 | XAUT/USD | 3697.7 | 58.196 | 41.977 | +1.11% | +0.24% | 3.06x | 0.3 | 2026-12-11T17:06:09.629404+00:00 | Not calibrated | STRONG 84/100 | HIGH 60/100 | Watch | WATCH |
| 11 | QNT/USD | 114.84 | 54.524 | 36.985 | +0.26% | +0.51% | 4.92x | 6.1 | 2026-12-11T17:06:09.629404+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 12 | FUN/USD | 0.01042 | 53.119 | 56.084 | +4.30% | +0.68% | 0.36x | 9.6 | 2026-12-11T17:06:09.629404+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 98.712 | 38.82 | +0.81% | 1.33x |
| 2 | ALGO/USD | 80.857 | 0.10088 | -0.59% | 0.75x |
| 3 | GRASS/USD | 77.495 | 0.326 | +1.46% | 2.51x |
| 4 | SENT/USD | 75.025 | 0.025579 | +1.40% | 2.06x |
| 5 | TRUST/USD | 72.574 | 0.08087 | +0.55% | 1.08x |
| 6 | XLM/USD | 70.397 | 0.12134 | +0.91% | 1.66x |
| 7 | SUI/USD | 56.436 | 0.5735 | +0.93% | 5.52x |
| 8 | FUN/USD | 56.084 | 0.01042 | +0.68% | 0.36x |
| 9 | DOT/USD | 51.774 | 0.5472 | +0.86% | 1.25x |
| 10 | BCH/USD | 50.533 | 186.23 | +1.54% | 4.05x |
| 11 | XAUT/USD | 41.977 | 3697.7 | +0.24% | 3.06x |
| 12 | QNT/USD | 36.985 | 114.84 | +0.51% | 4.92x |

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

- Persisted scans: 3813; predictions: 36007; observations: 2307934.
- Matured sampled outcomes across 1/6/24/48h: 103194; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 705 (sampled only; not a success-rate estimate).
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

**Writer:** 48831178948 · **Generation:** 3813 · **Legacy run:** 48831178948
**Main quote time:** 2026-12-11T17:06:17.434728+00:00 · **Legacy report time:** 2026-12-11T17:06:56.269056+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 38.82 | 106.06 | +0.81% | 1.33x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | GRASS/USD ⭐ | 0.326 | 99.81 | +1.46% | 2.51x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | SENT/USD ⭐ | 0.025579 | 92.63 | +1.40% | 2.06x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 4 | XLM/USD ⭐ | 0.12134 | 81.54 | +0.91% | 1.66x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 5 | TRUST/USD ⭐ | 0.08087 | 76.18 | +0.55% | 1.08x | STRONG 73/100 | VERY_HIGH 74/100 | Watch |
| 6 | SUI/USD | 0.5735 | 76.09 | +0.93% | 5.52x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 7 | ALGO/USD | 0.10088 | 75.45 | -0.59% | 0.75x | WEAK 38/100 | VERY_HIGH 74/100 | Watch |
| 8 | BCH/USD ⭐ | 186.23 | 73.23 | +1.54% | 4.05x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 9 | DOT/USD ⭐ | 0.5472 | 58.63 | +0.86% | 1.25x | STRONG 74/100 | HIGH 60/100 | Watch |
| 10 | XAUT/USD | 3697.7 | 58.20 | +0.24% | 3.06x | STRONG 84/100 | HIGH 60/100 | Watch |
| 11 | QNT/USD | 114.84 | 54.52 | +0.51% | 4.92x | STRONG 82/100 | HIGH 55/100 | Watch |
| 12 | FUN/USD | 0.01042 | 53.12 | +0.68% | 0.36x | MODERATE 57/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 38.96 | 93.47 | +0.81% | 1.33x | 17215 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XLM/USD ⭐ | 0.12141 | 87.39 | +0.91% | 1.66x | 8995 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | GRASS/USD ⭐ | 0.326 | 86.51 | +1.46% | 2.51x | 3235 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | SENT/USD ⭐ | 0.025593 | 79.05 | +1.40% | 2.06x | 4903 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 5 | TRUST/USD ⭐ | 0.08147 | 76.88 | +0.55% | 1.08x | 5719 | STRONG 73/100 | VERY_HIGH 74/100 | Watch |
| 6 | BCH/USD ⭐ | 187.05 | 72.61 | +1.54% | 4.05x | 1801 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 7 | DOT/USD ⭐ | 0.5488 | 71.17 | +0.86% | 1.25x | 13032 | STRONG 81/100 | HIGH 60/100 | Watch |

**Same-run overlap:** LTC/USD, GRASS/USD, SENT/USD, XLM/USD, TRUST/USD, BCH/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
