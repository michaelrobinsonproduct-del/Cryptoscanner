# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T15:56:21.359459+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48817948544
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fe5bb8165571b1bf912b2f69cb96320233413ca6 (atomic ledger/results publication)
**Ledger generation:** 3808 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 38.26 | 107.255 | 95.710 | +6.19% | +1.38% | 1.47x | 5.2 | 2026-12-11T15:56:13.455131+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | GRASS/USD | 0.3375 | 94.624 | 74.186 | +11.06% | +1.09% | 14.63x | 23.8 | 2026-12-11T15:56:13.455131+00:00 | Not calibrated | STRONG 92/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | ALGO/USD | 0.10325 | 94.187 | 92.727 | +6.93% | +0.20% | 1.04x | 14.5 | 2026-12-11T15:56:13.455131+00:00 | Not calibrated | STRONG 77/100 | HIGH 68/100 | Watch | WATCH |
| 4 | SENT/USD | 0.025352 | 72.962 | 71.796 | +9.23% | +0.30% | 0.97x | 8.3 | 2026-12-11T15:56:13.455131+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | XLM/USD | 0.121329 | 71.101 | 70.914 | +3.44% | +1.19% | 0.42x | 2.4 | 2026-12-11T15:56:13.455131+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | DOT/USD | 0.5558 | 65.085 | 59.411 | +4.26% | +1.29% | 0.92x | 9.0 | 2026-12-11T15:56:13.455131+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 7 | CC/USD | 0.07078 | 63.974 | 54.177 | +3.28% | +1.38% | 1.29x | 4.2 | 2026-12-11T15:56:13.455131+00:00 | Not calibrated | MODERATE 67/100 | HIGH 60/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5758 | 63.219 | 60.135 | +0.98% | +0.98% | 0.82x | 3.5 | 2026-12-11T15:56:13.455131+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 9 | BILL/USD | 0.003889 | 61.953 | 63.092 | +5.68% | +0.86% | 0.46x | 15.4 | 2026-12-11T15:56:13.455131+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | TON/USD | 0.781 | 59.684 | 55.408 | +5.11% | +0.65% | 1.10x | 25.7 | 2026-12-11T15:56:13.455131+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 11 | AUD/USD | 0.65221 | 56.990 | 41.783 | +0.49% | +0.04% | 15.12x | 0.9 | 2026-12-11T15:56:13.455131+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 12 | PONS/USD | 0.1176 | 56.740 | 55.238 | +11.36% | +0.77% | 0.76x | 42.8 | 2026-12-11T15:56:13.455131+00:00 | Not calibrated | WEAK 43/100 | EXTREME 96/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 95.710 | 38.26 | +1.38% | 1.47x |
| 2 | ALGO/USD | 92.727 | 0.10325 | +0.20% | 1.04x |
| 3 | GRASS/USD | 74.186 | 0.3375 | +1.09% | 14.63x |
| 4 | SENT/USD | 71.796 | 0.025352 | +0.30% | 0.97x |
| 5 | XLM/USD | 70.914 | 0.121329 | +1.19% | 0.42x |
| 6 | BILL/USD | 63.092 | 0.003889 | +0.86% | 0.46x |
| 7 | SUI/USD | 60.135 | 0.5758 | +0.98% | 0.82x |
| 8 | DOT/USD | 59.411 | 0.5558 | +1.29% | 0.92x |
| 9 | TON/USD | 55.408 | 0.781 | +0.65% | 1.10x |
| 10 | PONS/USD | 55.238 | 0.1176 | +0.77% | 0.76x |
| 11 | CC/USD | 54.177 | 0.07078 | +1.38% | 1.29x |
| 12 | AUD/USD | 41.783 | 0.65221 | +0.04% | 15.12x |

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

- Persisted scans: 3808; predictions: 35947; observations: 2304938.
- Matured sampled outcomes across 1/6/24/48h: 102943; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 704 (sampled only; not a success-rate estimate).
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

**Writer:** 48817948544 · **Generation:** 3808 · **Legacy run:** 48817948544
**Main quote time:** 2026-12-11T15:56:21.359459+00:00 · **Legacy report time:** 2026-12-11T15:57:09.308906+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 38.26 | 107.26 | +1.38% | 1.47x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | GRASS/USD ⭐ | 0.3375 | 94.62 | +1.09% | 14.63x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | ALGO/USD ⭐ | 0.10325 | 94.19 | +0.20% | 1.04x | STRONG 87/100 | HIGH 68/100 | Watch |
| 4 | SENT/USD | 0.025352 | 72.96 | +0.30% | 0.97x | MODERATE 66/100 | VERY_HIGH 74/100 | Watch |
| 5 | XLM/USD | 0.121329 | 71.10 | +1.19% | 0.42x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 6 | DOT/USD | 0.5558 | 65.09 | +1.29% | 0.92x | MODERATE 63/100 | HIGH 67/100 | Watch |
| 7 | CC/USD ⭐ | 0.07078 | 63.97 | +1.38% | 1.29x | STRONG 77/100 | HIGH 60/100 | Watch |
| 8 | SUI/USD | 0.5758 | 63.22 | +0.98% | 0.82x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 9 | BILL/USD | 0.003889 | 61.95 | +0.86% | 0.46x | MODERATE 56/100 | EXTREME 88/100 | Do nothing |
| 10 | TON/USD ⭐ | 0.781 | 59.68 | +0.65% | 1.10x | MODERATE 65/100 | VERY_HIGH 79/100 | Watch |
| 11 | AUD/USD | 0.65221 | 56.99 | +0.04% | 15.12x | STRONG 73/100 | HIGH 55/100 | Watch |
| 12 | PONS/USD | 0.1176 | 56.74 | +0.77% | 0.76x | WEAK 43/100 | EXTREME 96/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 38.27 | 90.99 | +1.38% | 1.47x | 15762 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | GRASS/USD ⭐ | 0.3366 | 87.88 | +1.09% | 14.63x | 3327 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | ALGO/USD ⭐ | 0.1029 | 85.79 | +0.20% | 1.04x | 17859 | STRONG 78/100 | VERY_HIGH 74/100 | Watch |
| 4 | TON/USD ⭐ | 0.781 | 70.54 | +0.65% | 1.10x | 2246 | STRONG 70/100 | VERY_HIGH 79/100 | Watch |
| 5 | CC/USD ⭐ | 0.07069 | 67.96 | +1.38% | 1.29x | 3403 | STRONG 79/100 | HIGH 60/100 | Watch |

**Same-run overlap:** LTC/USD, GRASS/USD, ALGO/USD, CC/USD, TON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
