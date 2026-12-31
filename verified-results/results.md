# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T03:20:31.471189+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52892327174
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b79da530fe3707e5b07a00929a40f0fb2dea1ffa (atomic ledger/results publication)
**Ledger generation:** 6011 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.1047 | 100.897 | 97.613 | +7.57% | +0.39% | 1.13x | 4.8 | 2026-12-31T03:20:22.668140+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.003688 | 95.372 | 85.599 | +5.92% | -0.81% | 2.38x | 13.6 | 2026-12-31T03:20:22.668140+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 3 | STRK/USD | 0.08197 | 92.076 | 89.016 | +11.39% | -1.72% | 2.17x | 22.0 | 2026-12-31T03:20:22.668140+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 4 | ETH/USD | 1638.45 | 86.257 | 74.237 | +2.75% | -0.23% | 2.32x | 0.1 | 2026-12-31T03:20:22.668140+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.6609 | 83.097 | 81.191 | +4.39% | +0.34% | 1.02x | 9.0 | 2026-12-31T03:20:22.668140+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0477181 | 79.850 | 65.182 | +1.46% | -0.07% | 4.18x | 0.1 | 2026-12-31T03:20:22.668140+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 7 | HYPE/USD | 68.85 | 79.740 | 82.625 | +4.05% | +0.31% | 0.56x | 1.5 | 2026-12-31T03:20:22.668140+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PENGU/USD | 0.003816 | 78.010 | 89.469 | +7.43% | -0.86% | 0.28x | 5.2 | 2026-12-31T03:20:22.668140+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5718 | 74.242 | 74.794 | +2.95% | +0.30% | 0.80x | 1.8 | 2026-12-31T03:20:22.668140+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 10 | LIGHTER/USD | 2.532 | 73.740 | 79.832 | +5.24% | -0.59% | 0.69x | 7.9 | 2026-12-31T03:20:22.668140+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XLM/USD | 0.110951 | 73.363 | 72.236 | +2.47% | +0.40% | 0.91x | 0.1 | 2026-12-31T03:20:22.668140+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 12 | DASH/USD | 35.374 | 69.085 | 73.766 | +3.39% | -0.31% | 0.69x | 9.9 | 2026-12-31T03:20:22.668140+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 97.613 | 0.1047 | +0.39% | 1.13x |
| 2 | PENGU/USD | 89.469 | 0.003816 | -0.86% | 0.28x |
| 3 | STRK/USD | 89.016 | 0.08197 | -1.72% | 2.17x |
| 4 | PUMP/USD | 85.599 | 0.003688 | -0.81% | 2.38x |
| 5 | HYPE/USD | 82.625 | 68.85 | +0.31% | 0.56x |
| 6 | NEAR/USD | 81.191 | 2.6609 | +0.34% | 1.02x |
| 7 | LIGHTER/USD | 79.832 | 2.532 | -0.59% | 0.69x |
| 8 | SUI/USD | 74.794 | 0.5718 | +0.30% | 0.80x |
| 9 | ETH/USD | 74.237 | 1638.45 | -0.23% | 2.32x |
| 10 | DASH/USD | 73.766 | 35.374 | -0.31% | 0.69x |
| 11 | XLM/USD | 72.236 | 0.110951 | +0.40% | 0.91x |
| 12 | XDG/USD | 65.182 | 0.0477181 | -0.07% | 4.18x |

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

- Persisted scans: 6011; predictions: 58152; observations: 3630186.
- Matured sampled outcomes across 1/6/24/48h: 178089; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1187 (sampled only; not a success-rate estimate).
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

**Writer:** 52892327174 · **Generation:** 6011 · **Legacy run:** 52892327174
**Main quote time:** 2026-12-31T03:20:31.471189+00:00 · **Legacy report time:** 2026-12-31T03:21:14.411636+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.1047 | 100.90 | +0.39% | 1.13x | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | PUMP/USD | 0.003688 | 95.37 | -0.81% | 2.38x | STRONG 73/100 | HIGH 67/100 | Watch |
| 3 | STRK/USD | 0.08197 | 92.08 | -1.72% | 2.17x | MODERATE 66/100 | VERY_HIGH 77/100 | Do nothing |
| 4 | ETH/USD | 1638.45 | 86.26 | -0.23% | 2.32x | STRONG 73/100 | HIGH 61/100 | Watch |
| 5 | NEAR/USD ⭐ | 2.6609 | 83.10 | +0.34% | 1.02x | STRONG 87/100 | HIGH 62/100 | Watch |
| 6 | XDG/USD | 0.0477181 | 79.85 | -0.07% | 4.18x | STRONG 70/100 | HIGH 61/100 | Watch |
| 7 | HYPE/USD | 68.85 | 79.74 | +0.31% | 0.56x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 8 | PENGU/USD | 0.003816 | 78.01 | -0.86% | 0.28x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 9 | SUI/USD | 0.5718 | 74.24 | +0.30% | 0.80x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 10 | LIGHTER/USD | 2.532 | 73.74 | -0.59% | 0.69x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 11 | XLM/USD | 0.110951 | 73.36 | +0.40% | 0.91x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 12 | DASH/USD | 35.374 | 69.09 | -0.31% | 0.69x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.1048 | 99.80 | +0.39% | 1.13x | 16058 | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.6559 | 86.10 | +0.34% | 1.02x | 33211 | STRONG 83/100 | HIGH 68/100 | Watch |
| 3 | ACU/USD | 0.1147 | 77.88 | +0.79% | 1.20x | 20916 | STRONG 74/100 | HIGH 62/100 | Watch |

**Same-run overlap:** CC/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
