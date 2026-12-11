# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T08:35:51.796037+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48745293375
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6834da0f72deb0816a2667dbc1454deef4cabc85 (atomic ledger/results publication)
**Ledger generation:** 3776 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09983 | 70.122 | 72.688 | +3.39% | +0.05% | 0.72x | 12.0 | 2026-12-11T08:35:42.742331+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | XLM/USD | 0.12049 | 67.501 | 68.404 | +2.73% | +0.02% | 0.90x | 7.6 | 2026-12-11T08:35:42.742331+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 3 | LTC/USD | 36.65 | 62.561 | 62.957 | +1.72% | +1.36% | 0.28x | 8.2 | 2026-12-11T08:35:42.742331+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SENT/USD | 0.024067 | 60.845 | 50.132 | +3.69% | -0.86% | 2.93x | 13.3 | 2026-12-11T08:35:42.742331+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | CAP/USD | 0.103674 | 60.190 | 59.791 | +3.36% | +0.40% | 0.84x | 6.1 | 2026-12-11T08:35:42.742331+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 6 | RIVER/USD | 0.7057 | 57.363 | 64.762 | +9.26% | -0.62% | 0.57x | 22.7 | 2026-12-11T08:35:42.742331+00:00 | Not calibrated | WEAK 24/100 | EXTREME 100/100 | Do nothing | WATCH |
| 7 | GBP/USD | 1.29596 | 56.461 | 57.697 | +0.43% | +0.12% | 0.82x | 0.6 | 2026-12-11T08:35:42.742331+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 8 | TRX/USD | 0.269547 | 51.353 | 42.886 | +0.47% | +0.11% | 1.79x | 1.9 | 2026-12-11T08:35:42.742331+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0471834 | 50.388 | 49.145 | +0.61% | +0.67% | 0.79x | 2.4 | 2026-12-11T08:35:42.742331+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 10 | PAXG/USD | 3691.51 | 49.592 | 45.552 | +1.18% | +0.22% | 1.29x | 1.1 | 2026-12-11T08:35:42.742331+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ENA/USD | 0.094 | 49.230 | 44.260 | +1.18% | +0.97% | 1.01x | 10.6 | 2026-12-11T08:35:42.742331+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 12 | PEARL/USD | 1.4766 | 38.437 | 37.707 | +0.72% | +0.13% | 1.01x | 1.4 | 2026-12-11T08:35:42.742331+00:00 | Not calibrated | WEAK 44/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 72.688 | 0.09983 | +0.05% | 0.72x |
| 2 | XLM/USD | 68.404 | 0.12049 | +0.02% | 0.90x |
| 3 | RIVER/USD | 64.762 | 0.7057 | -0.62% | 0.57x |
| 4 | LTC/USD | 62.957 | 36.65 | +1.36% | 0.28x |
| 5 | CAP/USD | 59.791 | 0.103674 | +0.40% | 0.84x |
| 6 | GBP/USD | 57.697 | 1.29596 | +0.12% | 0.82x |
| 7 | SENT/USD | 50.132 | 0.024067 | -0.86% | 2.93x |
| 8 | XDG/USD | 49.145 | 0.0471834 | +0.67% | 0.79x |
| 9 | PAXG/USD | 45.552 | 3691.51 | +0.22% | 1.29x |
| 10 | ENA/USD | 44.260 | 0.094 | +0.97% | 1.01x |
| 11 | TRX/USD | 42.886 | 0.269547 | +0.11% | 1.79x |
| 12 | PEARL/USD | 37.707 | 1.4766 | +0.13% | 1.01x |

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

- Persisted scans: 3776; predictions: 35563; observations: 2285836.
- Matured sampled outcomes across 1/6/24/48h: 101341; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 691 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48745293375 · **Generation:** 3776 · **Legacy run:** 48745293375
**Main quote time:** 2026-12-11T08:35:51.796037+00:00 · **Legacy report time:** 2026-12-11T08:36:42.550847+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09983 | 70.12 | +0.05% | 0.72x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 2 | XLM/USD | 0.12049 | 67.50 | +0.02% | 0.90x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 3 | LTC/USD | 36.65 | 62.56 | +1.36% | 0.28x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 4 | SENT/USD | 0.024067 | 60.85 | -0.86% | 2.93x | MODERATE 55/100 | VERY_HIGH 79/100 | Watch |
| 5 | CAP/USD | 0.103674 | 60.19 | +0.40% | 0.84x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 6 | RIVER/USD | 0.7057 | 57.36 | -0.62% | 0.57x | WEAK 24/100 | EXTREME 100/100 | Do nothing |
| 7 | GBP/USD | 1.29596 | 56.46 | +0.12% | 0.82x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 8 | TRX/USD | 0.269547 | 51.35 | +0.11% | 1.79x | MODERATE 61/100 | HIGH 55/100 | Watch |
| 9 | XDG/USD | 0.0471834 | 50.39 | +0.67% | 0.79x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 10 | PAXG/USD ⭐ | 3691.51 | 49.59 | +0.22% | 1.29x | STRONG 70/100 | HIGH 55/100 | Watch |
| 11 | ENA/USD | 0.094 | 49.23 | +0.97% | 1.01x | MODERATE 55/100 | HIGH 68/100 | Watch |
| 12 | PEARL/USD | 1.4766 | 38.44 | +0.13% | 1.01x | WEAK 44/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PAXG/USD ⭐ | 3690.96 | 53.31 | +0.22% | 1.29x | 2247 | STRONG 72/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PAXG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
