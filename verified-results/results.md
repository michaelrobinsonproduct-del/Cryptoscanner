# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T18:48:51.875314+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51138691393
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4c1aaa8e14e98c80a0c68b4f12dfe74220aebb95 (atomic ledger/results publication)
**Ledger generation:** 5054 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10565 | 108.322 | 94.316 | +9.61% | -0.20% | 3.83x | 11.4 | 2026-12-22T18:48:43.286237+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15417 | 98.018 | 80.900 | +4.39% | +2.12% | 1.65x | 9.7 | 2026-12-22T18:48:43.286237+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | CC/USD | 0.08375 | 79.806 | 68.950 | +4.35% | -0.83% | 3.30x | 8.4 | 2026-12-22T18:48:43.286237+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SYRUP/USD | 0.06275 | 66.950 | 50.273 | +3.58% | +0.34% | 2.74x | 11.2 | 2026-12-22T18:48:43.286237+00:00 | Not calibrated | STRONG 83/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | XBT/USD | 45245.8 | 60.643 | 58.847 | +0.55% | +0.22% | 1.07x | 0.0 | 2026-12-22T18:48:43.286237+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0478401 | 58.395 | 43.625 | +0.31% | -0.05% | 5.82x | 3.8 | 2026-12-22T18:48:43.286237+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 7 | MON/USD | 0.00765 | 56.911 | 47.680 | +2.96% | -1.15% | 10.26x | 13.1 | 2026-12-22T18:48:43.286237+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ATOM/USD | 0.9158 | 54.229 | 35.875 | +1.79% | +0.67% | 4.48x | 16.4 | 2026-12-22T18:48:43.286237+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | BNB/USD | 442.22 | 53.455 | 38.025 | +0.28% | +0.09% | 3.88x | 2.7 | 2026-12-22T18:48:43.286237+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 10 | TRX/USD | 0.27862 | 44.731 | 49.535 | +0.42% | -0.04% | 0.54x | 2.0 | 2026-12-22T18:48:43.286237+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | DCR/USD | 7.432 | 43.329 | 39.624 | +1.81% | -0.50% | 1.62x | 8.1 | 2026-12-22T18:48:43.286237+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | CAP/USD | 0.096621 | 36.363 | 39.049 | +1.17% | -0.50% | 0.98x | 5.1 | 2026-12-22T18:48:43.286237+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.316 | 0.10565 | -0.20% | 3.83x |
| 2 | ONDO/USD | 80.900 | 0.15417 | +2.12% | 1.65x |
| 3 | CC/USD | 68.950 | 0.08375 | -0.83% | 3.30x |
| 4 | XBT/USD | 58.847 | 45245.8 | +0.22% | 1.07x |
| 5 | SYRUP/USD | 50.273 | 0.06275 | +0.34% | 2.74x |
| 6 | TRX/USD | 49.535 | 0.27862 | -0.04% | 0.54x |
| 7 | MON/USD | 47.680 | 0.00765 | -1.15% | 10.26x |
| 8 | XDG/USD | 43.625 | 0.0478401 | -0.05% | 5.82x |
| 9 | DCR/USD | 39.624 | 7.432 | -0.50% | 1.62x |
| 10 | CAP/USD | 39.049 | 0.096621 | -0.50% | 0.98x |
| 11 | BNB/USD | 38.025 | 442.22 | +0.09% | 3.88x |
| 12 | ATOM/USD | 35.875 | 0.9158 | +0.67% | 4.48x |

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

- Persisted scans: 5054; predictions: 49273; observations: 3052875.
- Matured sampled outcomes across 1/6/24/48h: 144044; gap abstentions: 49153. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1006 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51138691393 · **Generation:** 5054 · **Legacy run:** 51138691393
**Main quote time:** 2026-12-22T18:48:51.875314+00:00 · **Legacy report time:** 2026-12-22T18:49:47.638031+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10565 | 108.32 | -0.20% | 3.83x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | ONDO/USD ⭐ | 0.15417 | 98.02 | +2.12% | 1.65x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | CC/USD | 0.08375 | 79.81 | -0.83% | 3.30x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | SYRUP/USD ⭐ | 0.06275 | 66.95 | +0.34% | 2.74x | STRONG 93/100 | VERY_HIGH 73/100 | Watch |
| 5 | XBT/USD ⭐ | 45245.8 | 60.64 | +0.22% | 1.07x | STRONG 75/100 | HIGH 62/100 | Watch |
| 6 | XDG/USD | 0.0478401 | 58.40 | -0.05% | 5.82x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 7 | MON/USD | 0.00765 | 56.91 | -1.15% | 10.26x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 8 | ATOM/USD | 0.9158 | 54.23 | +0.67% | 4.48x | STRONG 77/100 | VERY_HIGH 73/100 | Watch |
| 9 | BNB/USD | 442.22 | 53.45 | +0.09% | 3.88x | STRONG 72/100 | HIGH 55/100 | Watch |
| 10 | TRX/USD | 0.27862 | 44.73 | -0.04% | 0.54x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | DCR/USD | 7.432 | 43.33 | -0.50% | 1.62x | WEAK 42/100 | VERY_HIGH 73/100 | Watch |
| 12 | CAP/USD | 0.096621 | 36.36 | -0.50% | 0.98x | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.15363 | 93.97 | +2.12% | 1.65x | 23154 | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 2 | SYRUP/USD ⭐ | 0.06274 | 61.76 | +0.34% | 2.74x | 1262 | STRONG 91/100 | VERY_HIGH 73/100 | Watch |
| 3 | XBT/USD ⭐ | 45245.7 | 59.51 | +0.22% | 1.07x | 153518 | STRONG 75/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ONDO/USD, SYRUP/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
