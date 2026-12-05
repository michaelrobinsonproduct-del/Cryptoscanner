# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T03:25:30.325717+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47472606795
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 3bb54215ae0a47bf32e671eaec05957584a83229 (atomic ledger/results publication)
**Ledger generation:** 3076 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.03562 | 90.798 | 92.962 | +11.00% | +0.08% | 0.74x | 14.1 | 2026-12-05T03:25:22.631526+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.7193 | 84.904 | 60.620 | +4.37% | +3.48% | 1.69x | 20.9 | 2026-12-05T03:25:22.631526+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.002241 | 80.224 | 57.987 | +1.77% | +1.45% | 21.42x | 8.9 | 2026-12-05T03:25:22.631526+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ENA/USD | 0.0855 | 78.692 | 53.263 | +0.59% | +2.50% | 2.29x | 11.7 | 2026-12-05T03:25:22.631526+00:00 | Not calibrated | STRONG 89/100 | HIGH 61/100 | Consider small entry | WATCH |
| 5 | LTC/USD | 34.25 | 70.857 | 64.771 | +1.81% | +0.94% | 1.14x | 5.8 | 2026-12-05T03:25:22.631526+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 6 | UNI/USD | 3.7529 | 67.173 | 58.236 | +0.92% | +1.44% | 1.17x | 6.4 | 2026-12-05T03:25:22.631526+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 7 | VELO/USD | 0.001987 | 63.188 | 57.265 | +6.26% | +1.85% | 0.67x | 35.4 | 2026-12-05T03:25:22.631526+00:00 | Not calibrated | MODERATE 47/100 | EXTREME 94/100 | Do nothing | WATCH |
| 8 | XLM/USD | 0.104209 | 59.803 | 54.501 | +0.45% | +0.79% | 1.14x | 7.3 | 2026-12-05T03:25:22.631526+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 9 | PLUME/USD | 0.00852 | 56.864 | 38.956 | +1.91% | +1.79% | 1.89x | 11.8 | 2026-12-05T03:25:22.631526+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | OP/USD | 0.06257 | 50.742 | 41.429 | +1.18% | +2.39% | 0.74x | 4.8 | 2026-12-05T03:25:22.631526+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | CC/USD | 0.06493 | 49.353 | 42.288 | +0.59% | +1.64% | 0.89x | 4.6 | 2026-12-05T03:25:22.631526+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 12 | VIRTUAL/USD | 0.268 | 48.960 | 35.874 | +0.64% | +1.40% | 1.61x | 7.5 | 2026-12-05T03:25:22.631526+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 92.962 | 0.03562 | +0.08% | 0.74x |
| 2 | LTC/USD | 64.771 | 34.25 | +0.94% | 1.14x |
| 3 | TRUMP/USD | 60.620 | 0.7193 | +3.48% | 1.69x |
| 4 | UNI/USD | 58.236 | 3.7529 | +1.44% | 1.17x |
| 5 | PUMP/USD | 57.987 | 0.002241 | +1.45% | 21.42x |
| 6 | VELO/USD | 57.265 | 0.001987 | +1.85% | 0.67x |
| 7 | XLM/USD | 54.501 | 0.104209 | +0.79% | 1.14x |
| 8 | ENA/USD | 53.263 | 0.0855 | +2.50% | 2.29x |
| 9 | CC/USD | 42.288 | 0.06493 | +1.64% | 0.89x |
| 10 | OP/USD | 41.429 | 0.06257 | +2.39% | 0.74x |
| 11 | PLUME/USD | 38.956 | 0.00852 | +1.79% | 1.89x |
| 12 | VIRTUAL/USD | 35.874 | 0.268 | +1.40% | 1.61x |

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

- Persisted scans: 3076; predictions: 27911; observations: 1865516.
- Matured sampled outcomes across 1/6/24/48h: 77293; gap abstentions: 30869. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47472606795 · **Generation:** 3076 · **Legacy run:** 47472606795
**Main quote time:** 2026-12-05T03:25:30.325717+00:00 · **Legacy report time:** 2026-12-05T03:26:04.226523+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.03562 | 90.80 | +0.08% | 0.74x | MODERATE 60/100 | VERY_HIGH 76/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.7193 | 84.90 | +3.48% | 1.69x | STRONG 87/100 | VERY_HIGH 77/100 | Watch |
| 3 | PUMP/USD ⭐ | 0.002241 | 80.22 | +1.45% | 21.42x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ENA/USD | 0.0855 | 78.69 | +2.50% | 2.29x | STRONG 89/100 | HIGH 61/100 | Consider small entry |
| 5 | LTC/USD ⭐ | 34.25 | 70.86 | +0.94% | 1.14x | STRONG 80/100 | HIGH 62/100 | Watch |
| 6 | UNI/USD ⭐ | 3.7529 | 67.17 | +1.44% | 1.17x | STRONG 79/100 | HIGH 62/100 | Watch |
| 7 | VELO/USD | 0.001987 | 63.19 | +1.85% | 0.67x | MODERATE 47/100 | EXTREME 94/100 | Do nothing |
| 8 | XLM/USD | 0.104209 | 59.80 | +0.79% | 1.14x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 9 | PLUME/USD | 0.00852 | 56.86 | +1.79% | 1.89x | MODERATE 68/100 | VERY_HIGH 73/100 | Watch |
| 10 | OP/USD | 0.06257 | 50.74 | +2.39% | 0.74x | MODERATE 55/100 | VERY_HIGH 75/100 | Watch |
| 11 | CC/USD | 0.06493 | 49.35 | +1.64% | 0.89x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 12 | VIRTUAL/USD | 0.268 | 48.96 | +1.40% | 1.61x | MODERATE 69/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.7193 | 87.05 | +3.48% | 1.69x | 7974 | STRONG 89/100 | VERY_HIGH 77/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.002249 | 72.03 | +1.45% | 21.42x | 9253 | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 3 | BAT/USD | 0.06001 | 71.29 | +1.35% | 16.72x | 3391 | STRONG 76/100 | VERY_HIGH 82/100 | Watch |
| 4 | LTC/USD ⭐ | 34.31 | 67.63 | +0.94% | 1.14x | 27225 | STRONG 79/100 | HIGH 62/100 | Watch |
| 5 | UNI/USD ⭐ | 3.7586 | 54.89 | +1.44% | 1.17x | 26174 | MODERATE 67/100 | HIGH 68/100 | Watch |

**Same-run overlap:** TRUMP/USD, PUMP/USD, LTC/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
