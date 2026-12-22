# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T02:53:57.620490+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50957490231
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7a6d2d08d65f72bd634fc4f07e5036873d5c5161 (atomic ledger/results publication)
**Ledger generation:** 4960 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.15623 | 88.715 | 89.759 | +5.79% | -0.01% | 0.90x | 11.5 | 2026-12-22T02:53:49.485372+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | ZEC/USD | 620.31 | 86.947 | 65.542 | +1.82% | +1.28% | 6.63x | 4.4 | 2026-12-22T02:53:49.485372+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1500.55 | 77.060 | 61.930 | +0.99% | +0.03% | 4.47x | 0.1 | 2026-12-22T02:53:49.485372+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 4 | VVV/USD | 29.928 | 69.199 | 69.995 | +2.82% | -1.03% | 1.44x | 8.7 | 2026-12-22T02:53:49.485372+00:00 | Not calibrated | MODERATE 55/100 | HIGH 65/100 | Watch | WATCH |
| 5 | XBT/USD | 45423.3 | 68.022 | 61.608 | +0.95% | -0.04% | 1.66x | 0.0 | 2026-12-22T02:53:49.485372+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TAO/USD | 167.8378 | 67.933 | 50.724 | +0.64% | +0.44% | 2.54x | 5.4 | 2026-12-22T02:53:49.485372+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 7 | UNI/USD | 4.3377 | 62.663 | 45.803 | +1.12% | +0.37% | 3.02x | 5.8 | 2026-12-22T02:53:49.485372+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.931e-06 | 52.823 | 38.076 | +0.49% | -0.05% | 2.67x | 2.5 | 2026-12-22T02:53:49.485372+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 9 | XLM/USD | 0.111751 | 51.447 | 50.159 | +0.32% | -0.10% | 1.18x | 1.0 | 2026-12-22T02:53:49.485372+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 10 | AVAX/USD | 5.744 | 50.387 | 36.602 | +0.28% | -0.24% | 4.52x | 3.5 | 2026-12-22T02:53:49.485372+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 11 | LTC/USD | 42.01 | 49.395 | 57.327 | +0.84% | -0.19% | 0.30x | 2.4 | 2026-12-22T02:53:49.485372+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | LINK/USD | 7.7143 | 48.698 | 42.878 | +0.30% | +0.12% | 1.52x | 4.6 | 2026-12-22T02:53:49.485372+00:00 | Not calibrated | MODERATE 59/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 89.759 | 0.15623 | -0.01% | 0.90x |
| 2 | VVV/USD | 69.995 | 29.928 | -1.03% | 1.44x |
| 3 | ZEC/USD | 65.542 | 620.31 | +1.28% | 6.63x |
| 4 | ETH/USD | 61.930 | 1500.55 | +0.03% | 4.47x |
| 5 | XBT/USD | 61.608 | 45423.3 | -0.04% | 1.66x |
| 6 | LTC/USD | 57.327 | 42.01 | -0.19% | 0.30x |
| 7 | TAO/USD | 50.724 | 167.8378 | +0.44% | 2.54x |
| 8 | XLM/USD | 50.159 | 0.111751 | -0.10% | 1.18x |
| 9 | UNI/USD | 45.803 | 4.3377 | +0.37% | 3.02x |
| 10 | LINK/USD | 42.878 | 7.7143 | +0.12% | 1.52x |
| 11 | PEPE/USD | 38.076 | 3.931e-06 | -0.05% | 2.67x |
| 12 | AVAX/USD | 36.602 | 5.744 | -0.24% | 4.52x |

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

- Persisted scans: 4960; predictions: 48235; observations: 2996956.
- Matured sampled outcomes across 1/6/24/48h: 141823; gap abstentions: 48578. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50957490231 · **Generation:** 4960 · **Legacy run:** 50957490231
**Main quote time:** 2026-12-22T02:53:57.620490+00:00 · **Legacy report time:** 2026-12-22T02:54:48.102578+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD | 0.15623 | 88.71 | -0.01% | 0.90x | WEAK 44/100 | VERY_HIGH 74/100 | Watch |
| 2 | ZEC/USD ⭐ | 620.31 | 86.95 | +1.28% | 6.63x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD | 1500.55 | 77.06 | +0.03% | 4.47x | STRONG 84/100 | HIGH 55/100 | Watch |
| 4 | VVV/USD | 29.928 | 69.20 | -1.03% | 1.44x | MODERATE 55/100 | HIGH 65/100 | Watch |
| 5 | XBT/USD | 45423.3 | 68.02 | -0.04% | 1.66x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 6 | TAO/USD | 167.8378 | 67.93 | +0.44% | 2.54x | STRONG 89/100 | HIGH 55/100 | Watch |
| 7 | UNI/USD | 4.3377 | 62.66 | +0.37% | 3.02x | STRONG 86/100 | HIGH 55/100 | Watch |
| 8 | PEPE/USD | 3.931e-06 | 52.82 | -0.05% | 2.67x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 9 | XLM/USD | 0.111751 | 51.45 | -0.10% | 1.18x | WEAK 36/100 | HIGH 68/100 | Watch |
| 10 | AVAX/USD | 5.744 | 50.39 | -0.24% | 4.52x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 11 | LTC/USD | 42.01 | 49.39 | -0.19% | 0.30x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | LINK/USD | 7.7143 | 48.70 | +0.12% | 1.52x | MODERATE 59/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 617.62 | 68.69 | +1.28% | 6.63x | 22835 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | DCR/USD | 7.43 | 58.17 | +0.54% | 6.39x | 3516 | STRONG 84/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
