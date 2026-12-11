# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T02:26:05.038513+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48697217072
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 42e4f7db849bf383c62a37c2439e5f106803529f (atomic ledger/results publication)
**Ledger generation:** 3747 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.045 | 94.334 | 75.646 | +6.79% | +1.86% | 1.94x | 22.3 | 2026-12-11T02:25:57.341123+00:00 | Not calibrated | STRONG 82/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | LTC/USD | 36.5 | 79.969 | 62.761 | +1.30% | +0.44% | 11.44x | 2.7 | 2026-12-11T02:25:57.341123+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1455.25 | 75.828 | 58.354 | +0.48% | +0.49% | 3.33x | 0.1 | 2026-12-11T02:25:57.341123+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 58.18 | 73.299 | 56.919 | +0.40% | +0.28% | 2.79x | 1.7 | 2026-12-11T02:25:57.341123+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XBT/USD | 47055.9 | 69.774 | 57.661 | +0.38% | +0.34% | 2.04x | 0.0 | 2026-12-11T02:25:57.341123+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.09932 | 68.136 | 69.471 | +2.86% | +0.92% | 0.40x | 11.1 | 2026-12-11T02:25:57.341123+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XMR/USD | 350 | 66.735 | 63.180 | +1.90% | +0.49% | 1.11x | 0.3 | 2026-12-11T02:25:57.341123+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5766 | 66.384 | 56.054 | +1.12% | +0.31% | 1.88x | 1.7 | 2026-12-11T02:25:57.341123+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 9 | AVAX/USD | 5.625 | 56.866 | 42.191 | +0.75% | +0.29% | 2.32x | 5.3 | 2026-12-11T02:25:57.341123+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.6319 | 53.108 | 56.275 | +0.51% | +0.19% | 0.59x | 4.6 | 2026-12-11T02:25:57.341123+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | CAP/USD | 0.101008 | 52.055 | 41.115 | +0.70% | -0.81% | 2.78x | 6.1 | 2026-12-11T02:25:57.341123+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 12 | BNB/USD | 442.12 | 46.731 | 40.291 | +0.40% | +0.38% | 1.46x | 2.0 | 2026-12-11T02:25:57.341123+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 75.646 | 0.045 | +1.86% | 1.94x |
| 2 | ALGO/USD | 69.471 | 0.09932 | +0.92% | 0.40x |
| 3 | XMR/USD | 63.180 | 350 | +0.49% | 1.11x |
| 4 | LTC/USD | 62.761 | 36.5 | +0.44% | 11.44x |
| 5 | ETH/USD | 58.354 | 1455.25 | +0.49% | 3.33x |
| 6 | XBT/USD | 57.661 | 47055.9 | +0.34% | 2.04x |
| 7 | SOL/USD | 56.919 | 58.18 | +0.28% | 2.79x |
| 8 | NEAR/USD | 56.275 | 2.6319 | +0.19% | 0.59x |
| 9 | SUI/USD | 56.054 | 0.5766 | +0.31% | 1.88x |
| 10 | AVAX/USD | 42.191 | 5.625 | +0.29% | 2.32x |
| 11 | CAP/USD | 41.115 | 0.101008 | -0.81% | 2.78x |
| 12 | BNB/USD | 40.291 | 442.12 | +0.38% | 1.46x |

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

- Persisted scans: 3747; predictions: 35226; observations: 2268574.
- Matured sampled outcomes across 1/6/24/48h: 100152; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 660 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48697217072 · **Generation:** 3747 · **Legacy run:** 48697217072
**Main quote time:** 2026-12-11T02:26:05.038513+00:00 · **Legacy report time:** 2026-12-11T02:26:56.828848+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.045 | 94.33 | +1.86% | 1.94x | STRONG 92/100 | HIGH 67/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 36.5 | 79.97 | +0.44% | 11.44x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1455.25 | 75.83 | +0.49% | 3.33x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 58.18 | 73.30 | +0.28% | 2.79x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 47055.9 | 69.77 | +0.34% | 2.04x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ALGO/USD | 0.09932 | 68.14 | +0.92% | 0.40x | MODERATE 59/100 | VERY_HIGH 76/100 | Watch |
| 7 | XMR/USD ⭐ | 350 | 66.74 | +0.49% | 1.11x | STRONG 78/100 | HIGH 62/100 | Watch |
| 8 | SUI/USD ⭐ | 0.5766 | 66.38 | +0.31% | 1.88x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 9 | AVAX/USD | 5.625 | 56.87 | +0.29% | 2.32x | STRONG 83/100 | HIGH 55/100 | Watch |
| 10 | NEAR/USD | 2.6319 | 53.11 | +0.19% | 0.59x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 11 | CAP/USD | 0.101008 | 52.05 | -0.81% | 2.78x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 12 | BNB/USD | 442.12 | 46.73 | +0.38% | 1.46x | MODERATE 68/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.0448 | 86.39 | +1.86% | 1.94x | 7270 | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 349.94 | 72.95 | +0.49% | 1.11x | 7550 | STRONG 81/100 | HIGH 62/100 | Watch |
| 3 | ETH/USD ⭐ | 1456.2 | 67.94 | +0.49% | 3.33x | 41445 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD ⭐ | 36.5 | 66.01 | +0.44% | 11.44x | 13846 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 47081.4 | 62.38 | +0.34% | 2.04x | 133196 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 6 | SUI/USD ⭐ | 0.5763 | 58.77 | +0.31% | 1.88x | 4672 | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 7 | SOL/USD ⭐ | 58.16 | 57.46 | +0.28% | 2.79x | 35093 | STRONG 94/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** STRK/USD, LTC/USD, ETH/USD, SOL/USD, XBT/USD, XMR/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
