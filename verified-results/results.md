# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T07:36:07.876855+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52075259265
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** adc56f769c6cadd52783ef484642b4b08d18ebe8 (atomic ledger/results publication)
**Ledger generation:** 5551 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 60.27 | 73.592 | 58.259 | +0.58% | +0.07% | 6.96x | 1.7 | 2026-12-27T07:35:59.437326+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 2 | STRK/USD | 0.06512 | 66.718 | 74.646 | +6.74% | -0.96% | 0.69x | 16.9 | 2026-12-27T07:35:59.437326+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 3 | SUI/USD | 0.5743 | 63.708 | 48.271 | +0.72% | +0.09% | 3.60x | 1.7 | 2026-12-27T07:35:59.437326+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XBT/USD | 49528.9 | 63.695 | 58.267 | +0.47% | +0.01% | 1.54x | 0.0 | 2026-12-27T07:35:59.437326+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ETH/USD | 1588.29 | 57.995 | 58.504 | +0.64% | -0.04% | 0.97x | 2.0 | 2026-12-27T07:35:59.437326+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | XRP/USD | 0.80617 | 57.945 | 56.279 | +0.26% | +0.02% | 1.15x | 1.1 | 2026-12-27T07:35:59.437326+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ZEC/USD | 810.65 | 56.189 | 59.626 | +0.87% | +0.03% | 0.64x | 3.0 | 2026-12-27T07:35:59.437326+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.10728 | 55.023 | 45.737 | +1.05% | -1.14% | 8.35x | 5.6 | 2026-12-27T07:35:59.437326+00:00 | Not calibrated | MODERATE 58/100 | HIGH 65/100 | Watch | WATCH |
| 9 | UNI/USD | 4.5699 | 52.477 | 40.068 | +0.57% | +0.08% | 2.20x | 7.4 | 2026-12-27T07:35:59.437326+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.03909 | 49.632 | 51.867 | +1.96% | +0.13% | 0.71x | 2.6 | 2026-12-27T07:35:59.437326+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | RIVER/USD | 1.2434 | 48.571 | 46.785 | +2.76% | +0.21% | 1.07x | 9.7 | 2026-12-27T07:35:59.437326+00:00 | Not calibrated | MODERATE 59/100 | HIGH 67/100 | Watch | WATCH |
| 12 | BNB/USD | 470.58 | 45.286 | 37.185 | +0.85% | +0.13% | 1.74x | 3.0 | 2026-12-27T07:35:59.437326+00:00 | Not calibrated | MODERATE 58/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 74.646 | 0.06512 | -0.96% | 0.69x |
| 2 | ZEC/USD | 59.626 | 810.65 | +0.03% | 0.64x |
| 3 | ETH/USD | 58.504 | 1588.29 | -0.04% | 0.97x |
| 4 | XBT/USD | 58.267 | 49528.9 | +0.01% | 1.54x |
| 5 | SOL/USD | 58.259 | 60.27 | +0.07% | 6.96x |
| 6 | XRP/USD | 56.279 | 0.80617 | +0.02% | 1.15x |
| 7 | NIGHT/USD | 51.867 | 0.03909 | +0.13% | 0.71x |
| 8 | SUI/USD | 48.271 | 0.5743 | +0.09% | 3.60x |
| 9 | RIVER/USD | 46.785 | 1.2434 | +0.21% | 1.07x |
| 10 | ALGO/USD | 45.737 | 0.10728 | -1.14% | 8.35x |
| 11 | UNI/USD | 40.068 | 4.5699 | +0.08% | 2.20x |
| 12 | BNB/USD | 37.185 | 470.58 | +0.13% | 1.74x |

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

- Persisted scans: 5551; predictions: 53488; observations: 3352099.
- Matured sampled outcomes across 1/6/24/48h: 162205; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52075259265 · **Generation:** 5551 · **Legacy run:** 52075259265
**Main quote time:** 2026-12-27T07:36:07.876855+00:00 · **Legacy report time:** 2026-12-27T07:36:35.104311+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 60.27 | 73.59 | +0.07% | 6.96x | STRONG 92/100 | HIGH 55/100 | Watch |
| 2 | STRK/USD | 0.06512 | 66.72 | -0.96% | 0.69x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 3 | SUI/USD ⭐ | 0.5743 | 63.71 | +0.09% | 3.60x | STRONG 87/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD | 49528.9 | 63.70 | +0.01% | 1.54x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD | 1588.29 | 57.99 | -0.04% | 0.97x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 6 | XRP/USD | 0.80617 | 57.94 | +0.02% | 1.15x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 7 | ZEC/USD | 810.65 | 56.19 | +0.03% | 0.64x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 8 | ALGO/USD | 0.10728 | 55.02 | -1.14% | 8.35x | MODERATE 58/100 | HIGH 65/100 | Watch |
| 9 | UNI/USD | 4.5699 | 52.48 | +0.08% | 2.20x | STRONG 71/100 | HIGH 55/100 | Watch |
| 10 | NIGHT/USD | 0.03909 | 49.63 | +0.13% | 0.71x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 11 | RIVER/USD ⭐ | 1.2434 | 48.57 | +0.21% | 1.07x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 12 | BNB/USD | 470.58 | 45.29 | +0.13% | 1.74x | MODERATE 58/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 60.25 | 63.49 | +0.07% | 6.96x | 22532 | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | SUI/USD ⭐ | 0.5743 | 58.86 | +0.09% | 3.60x | 4074 | STRONG 84/100 | HIGH 55/100 | Watch |
| 3 | RIVER/USD ⭐ | 1.2434 | 53.43 | +0.21% | 1.07x | 2161 | STRONG 72/100 | HIGH 67/100 | Watch |
| 4 | DGAI/USD | 0.69918 | 48.62 | +0.26% | 1.10x | 36593 | MODERATE 49/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** SOL/USD, SUI/USD, RIVER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
