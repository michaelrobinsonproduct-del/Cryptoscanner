# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T22:44:37.247067+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51188697942
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f4fcd5055860620145e02db6333346e30d21a28c (atomic ledger/results publication)
**Ledger generation:** 5077 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 48348.6 | 105.627 | 99.948 | +7.45% | -1.86% | 2.84x | 0.1 | 2026-12-22T22:44:30.282015+00:00 | Not calibrated | STRONG 80/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | XDG/USD | 0.051207 | 101.154 | 97.217 | +7.37% | -2.21% | 4.68x | 5.6 | 2026-12-22T22:44:30.282015+00:00 | Not calibrated | STRONG 80/100 | HIGH 65/100 | Do nothing | WATCH |
| 3 | ONDO/USD | 0.15952 | 99.287 | 94.033 | +8.02% | -1.95% | 2.88x | 11.9 | 2026-12-22T22:44:30.282015+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 4 | SOL/USD | 61.27 | 98.348 | 93.215 | +5.69% | -1.51% | 2.27x | 3.3 | 2026-12-22T22:44:30.282015+00:00 | Not calibrated | STRONG 79/100 | HIGH 65/100 | Do nothing | WATCH |
| 5 | HYPE/USD | 68.84 | 92.888 | 92.967 | +5.63% | -1.01% | 1.50x | 2.9 | 2026-12-22T22:44:30.282015+00:00 | Not calibrated | MODERATE 66/100 | HIGH 65/100 | Watch | WATCH |
| 6 | XRP/USD | 0.7835 | 88.610 | 81.978 | +3.96% | -1.67% | 3.90x | 1.5 | 2026-12-22T22:44:30.282015+00:00 | Not calibrated | STRONG 74/100 | HIGH 65/100 | Do nothing | WATCH |
| 7 | NEAR/USD | 2.268 | 88.140 | 81.935 | +4.19% | -1.34% | 2.29x | 4.9 | 2026-12-22T22:44:30.282015+00:00 | Not calibrated | STRONG 74/100 | HIGH 65/100 | Do nothing | WATCH |
| 8 | VVV/USD | 30.386 | 87.759 | 81.290 | +4.39% | -1.71% | 7.23x | 8.9 | 2026-12-22T22:44:30.282015+00:00 | Not calibrated | STRONG 74/100 | HIGH 65/100 | Do nothing | WATCH |
| 9 | ALGO/USD | 0.10721 | 86.269 | 95.332 | +11.23% | -0.86% | 0.52x | 9.3 | 2026-12-22T22:44:30.282015+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5828 | 81.492 | 81.971 | +4.22% | -1.62% | 1.76x | 5.1 | 2026-12-22T22:44:30.282015+00:00 | Not calibrated | MODERATE 61/100 | HIGH 65/100 | Do nothing | WATCH |
| 11 | INJ/USD | 5.111 | 77.269 | 69.625 | +4.20% | -0.45% | 1.99x | 3.9 | 2026-12-22T22:44:30.282015+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 12 | LTC/USD | 43.3 | 75.647 | 80.246 | +3.94% | -0.99% | 1.03x | 4.6 | 2026-12-22T22:44:30.282015+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.948 | 48348.6 | -1.86% | 2.84x |
| 2 | XDG/USD | 97.217 | 0.051207 | -2.21% | 4.68x |
| 3 | ALGO/USD | 95.332 | 0.10721 | -0.86% | 0.52x |
| 4 | ONDO/USD | 94.033 | 0.15952 | -1.95% | 2.88x |
| 5 | SOL/USD | 93.215 | 61.27 | -1.51% | 2.27x |
| 6 | HYPE/USD | 92.967 | 68.84 | -1.01% | 1.50x |
| 7 | XRP/USD | 81.978 | 0.7835 | -1.67% | 3.90x |
| 8 | SUI/USD | 81.971 | 0.5828 | -1.62% | 1.76x |
| 9 | NEAR/USD | 81.935 | 2.268 | -1.34% | 2.29x |
| 10 | VVV/USD | 81.290 | 30.386 | -1.71% | 7.23x |
| 11 | LTC/USD | 80.246 | 43.3 | -0.99% | 1.03x |
| 12 | INJ/USD | 69.625 | 5.111 | -0.45% | 1.99x |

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

- Persisted scans: 5077; predictions: 49549; observations: 3066588.
- Matured sampled outcomes across 1/6/24/48h: 144703; gap abstentions: 49341. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1011 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51188697942 · **Generation:** 5077 · **Legacy run:** 51188697942
**Main quote time:** 2026-12-22T22:44:37.247067+00:00 · **Legacy report time:** 2026-12-22T22:45:27.604548+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 48348.6 | 105.63 | -1.86% | 2.84x | STRONG 80/100 | HIGH 65/100 | Do nothing |
| 2 | XDG/USD | 0.051207 | 101.15 | -2.21% | 4.68x | STRONG 80/100 | HIGH 65/100 | Do nothing |
| 3 | ONDO/USD | 0.15952 | 99.29 | -1.95% | 2.88x | STRONG 75/100 | VERY_HIGH 71/100 | Do nothing |
| 4 | SOL/USD | 61.27 | 98.35 | -1.51% | 2.27x | STRONG 79/100 | HIGH 65/100 | Do nothing |
| 5 | HYPE/USD ⭐ | 68.84 | 92.89 | -1.01% | 1.50x | STRONG 76/100 | HIGH 65/100 | Watch |
| 6 | XRP/USD | 0.7835 | 88.61 | -1.67% | 3.90x | STRONG 74/100 | HIGH 65/100 | Do nothing |
| 7 | NEAR/USD ⭐ | 2.268 | 88.14 | -1.34% | 2.29x | STRONG 84/100 | HIGH 65/100 | Do nothing |
| 8 | VVV/USD | 30.386 | 87.76 | -1.71% | 7.23x | STRONG 74/100 | HIGH 65/100 | Do nothing |
| 9 | ALGO/USD | 0.10721 | 86.27 | -0.86% | 0.52x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 10 | SUI/USD | 0.5828 | 81.49 | -1.62% | 1.76x | MODERATE 61/100 | HIGH 65/100 | Do nothing |
| 11 | INJ/USD | 5.111 | 77.27 | -0.45% | 1.99x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 12 | LTC/USD ⭐ | 43.3 | 75.65 | -0.99% | 1.03x | MODERATE 58/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 69.1 | 97.52 | +0.89% | 1.16x | 13315 | STRONG 94/100 | HIGH 62/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.274 | 91.61 | +0.13% | 2.56x | 19817 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | CC/USD | 0.08333 | 90.82 | +0.28% | 2.11x | 9149 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD ⭐ | 43.36 | 89.73 | +0.67% | 1.39x | 14373 | STRONG 100/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD, NEAR/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
