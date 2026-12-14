# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T05:16:45.085314+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49217289567
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 318de2fbfe2954b345bc3d1b8fea5ff838814d8b (atomic ledger/results publication)
**Ledger generation:** 4073 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00722 | 89.984 | 66.461 | +6.80% | +1.70% | 17.23x | 27.7 | 2026-12-14T05:16:35.939243+00:00 | Not calibrated | STRONG 90/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09557 | 74.293 | 57.825 | +2.82% | +0.58% | 2.36x | 9.4 | 2026-12-14T05:16:35.939243+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NIGHT/USD | 0.03884 | 71.511 | 53.485 | +2.10% | +0.81% | 2.40x | 2.6 | 2026-12-14T05:16:35.939243+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | TIA/USD | 0.245 | 69.690 | 55.708 | +4.12% | -0.20% | 4.05x | 8.2 | 2026-12-14T05:16:35.939243+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | SOL/USD | 57.92 | 63.619 | 60.109 | +0.85% | -0.02% | 1.36x | 1.7 | 2026-12-14T05:16:35.939243+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.5366 | 60.179 | 60.357 | +1.22% | +0.38% | 0.79x | 6.3 | 2026-12-14T05:16:35.939243+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 7 | LINK/USD | 7.27967 | 56.678 | 41.604 | +1.00% | +0.01% | 6.78x | 4.4 | 2026-12-14T05:16:35.939243+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ETH/USD | 1473.83 | 55.650 | 57.201 | +0.32% | +0.10% | 0.80x | 0.1 | 2026-12-14T05:16:35.939243+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XLM/USD | 0.123795 | 48.856 | 41.187 | +0.44% | +0.28% | 1.63x | 5.8 | 2026-12-14T05:16:35.939243+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0480827 | 47.466 | 41.287 | +0.45% | -0.12% | 1.68x | 0.4 | 2026-12-14T05:16:35.939243+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5734 | 46.639 | 50.458 | +3.07% | +0.16% | 0.54x | 7.0 | 2026-12-14T05:16:35.939243+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5789 | 44.672 | 38.981 | +0.29% | -0.09% | 1.61x | 1.7 | 2026-12-14T05:16:35.939243+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 66.461 | 0.00722 | +1.70% | 17.23x |
| 2 | NEAR/USD | 60.357 | 2.5366 | +0.38% | 0.79x |
| 3 | SOL/USD | 60.109 | 57.92 | -0.02% | 1.36x |
| 4 | ALGO/USD | 57.825 | 0.09557 | +0.58% | 2.36x |
| 5 | ETH/USD | 57.201 | 1473.83 | +0.10% | 0.80x |
| 6 | TIA/USD | 55.708 | 0.245 | -0.20% | 4.05x |
| 7 | NIGHT/USD | 53.485 | 0.03884 | +0.81% | 2.40x |
| 8 | DOT/USD | 50.458 | 0.5734 | +0.16% | 0.54x |
| 9 | LINK/USD | 41.604 | 7.27967 | +0.01% | 6.78x |
| 10 | XDG/USD | 41.287 | 0.0480827 | -0.12% | 1.68x |
| 11 | XLM/USD | 41.187 | 0.123795 | +0.28% | 1.63x |
| 12 | SUI/USD | 38.981 | 0.5789 | -0.09% | 1.61x |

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

- Persisted scans: 4073; predictions: 39074; observations: 2464302.
- Matured sampled outcomes across 1/6/24/48h: 115682; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49217289567 · **Generation:** 4073 · **Legacy run:** 49217289567
**Main quote time:** 2026-12-14T05:16:45.085314+00:00 · **Legacy report time:** 2026-12-14T05:17:38.571627+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00722 | 89.98 | +1.70% | 17.23x | STRONG 100/100 | VERY_HIGH 72/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.09557 | 74.29 | +0.58% | 2.36x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD ⭐ | 0.03884 | 71.51 | +0.81% | 2.40x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | TIA/USD | 0.245 | 69.69 | -0.20% | 4.05x | MODERATE 65/100 | VERY_HIGH 73/100 | Watch |
| 5 | SOL/USD | 57.92 | 63.62 | -0.02% | 1.36x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 6 | NEAR/USD | 2.5366 | 60.18 | +0.38% | 0.79x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 7 | LINK/USD | 7.27967 | 56.68 | +0.01% | 6.78x | STRONG 73/100 | HIGH 55/100 | Watch |
| 8 | ETH/USD | 1473.83 | 55.65 | +0.10% | 0.80x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 9 | XLM/USD | 0.123795 | 48.86 | +0.28% | 1.63x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 10 | XDG/USD | 0.0480827 | 47.47 | -0.12% | 1.68x | WEAK 44/100 | HIGH 61/100 | Watch |
| 11 | DOT/USD | 0.5734 | 46.64 | +0.16% | 0.54x | WEAK 43/100 | VERY_HIGH 75/100 | Watch |
| 12 | SUI/USD | 0.5789 | 44.67 | -0.09% | 1.61x | WEAK 42/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00719 | 86.30 | +1.70% | 17.23x | 3034 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | STRK/USD | 0.0397 | 77.99 | +1.50% | 3.06x | 3630 | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.09581 | 73.79 | +0.58% | 2.36x | 4896 | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 4 | NIGHT/USD ⭐ | 0.03884 | 65.99 | +0.81% | 2.40x | 15447 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 5 | KAS/USD | 0.02464 | 65.48 | +0.73% | 8.74x | 3282 | STRONG 83/100 | HIGH 66/100 | Watch |

**Same-run overlap:** MON/USD, ALGO/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
