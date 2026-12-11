# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T16:55:29.058730+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48829326560
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 76ae1ddcc4d4512f448d82a1f3b03b98358d4dd8 (atomic ledger/results publication)
**Ledger generation:** 3812 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 38.8 | 111.909 | 97.423 | +7.69% | +1.63% | 1.64x | 5.2 | 2026-12-11T16:55:21.135488+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TRUST/USD | 0.08017 | 84.962 | 74.184 | +7.14% | +2.00% | 1.08x | 17.5 | 2026-12-11T16:55:21.135488+00:00 | Not calibrated | STRONG 72/100 | HIGH 68/100 | Watch | WATCH |
| 3 | GRASS/USD | 0.3232 | 82.496 | 75.593 | +6.35% | +0.09% | 1.64x | 18.5 | 2026-12-11T16:55:21.135488+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.102 | 82.428 | 91.493 | +5.63% | -0.63% | 0.41x | 5.9 | 2026-12-11T16:55:21.135488+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XLM/USD | 0.12125 | 79.579 | 68.771 | +3.37% | +0.29% | 1.93x | 6.2 | 2026-12-11T16:55:21.135488+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SENT/USD | 0.025451 | 71.790 | 72.819 | +9.66% | +0.21% | 0.79x | 6.3 | 2026-12-11T16:55:21.135488+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | XAUT/USD | 3690 | 55.075 | 40.332 | +0.90% | -0.05% | 8.23x | 0.5 | 2026-12-11T16:55:21.135488+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 8 | PIEVERSE/USD | 4.5985 | 50.087 | 57.949 | +4.95% | +0.27% | 0.08x | 19.8 | 2026-12-11T16:55:21.135488+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | DOT/USD | 0.5444 | 44.242 | 45.323 | +2.12% | -0.46% | 1.12x | 7.3 | 2026-12-11T16:55:21.135488+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | FUN/USD | 0.01034 | 44.177 | 50.440 | +3.50% | +0.10% | 0.33x | 9.7 | 2026-12-11T16:55:21.135488+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | BCH/USD | 184.17 | 39.920 | 42.447 | +1.34% | +0.29% | 0.60x | 4.3 | 2026-12-11T16:55:21.135488+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | DGAI/USD | 0.76347 | 39.232 | 39.076 | +0.78% | +0.07% | 0.98x | 21.9 | 2026-12-11T16:55:21.135488+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 97.423 | 38.8 | +1.63% | 1.64x |
| 2 | ALGO/USD | 91.493 | 0.102 | -0.63% | 0.41x |
| 3 | GRASS/USD | 75.593 | 0.3232 | +0.09% | 1.64x |
| 4 | TRUST/USD | 74.184 | 0.08017 | +2.00% | 1.08x |
| 5 | SENT/USD | 72.819 | 0.025451 | +0.21% | 0.79x |
| 6 | XLM/USD | 68.771 | 0.12125 | +0.29% | 1.93x |
| 7 | PIEVERSE/USD | 57.949 | 4.5985 | +0.27% | 0.08x |
| 8 | FUN/USD | 50.440 | 0.01034 | +0.10% | 0.33x |
| 9 | DOT/USD | 45.323 | 0.5444 | -0.46% | 1.12x |
| 10 | BCH/USD | 42.447 | 184.17 | +0.29% | 0.60x |
| 11 | XAUT/USD | 40.332 | 3690 | -0.05% | 8.23x |
| 12 | DGAI/USD | 39.076 | 0.76347 | +0.07% | 0.98x |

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

- Persisted scans: 3812; predictions: 35995; observations: 2307334.
- Matured sampled outcomes across 1/6/24/48h: 103158; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 705 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48829326560 · **Generation:** 3812 · **Legacy run:** 48829326560
**Main quote time:** 2026-12-11T16:55:29.058730+00:00 · **Legacy report time:** 2026-12-11T16:56:15.831090+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 38.8 | 111.91 | +1.63% | 1.64x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TRUST/USD ⭐ | 0.08017 | 84.96 | +2.00% | 1.08x | STRONG 82/100 | HIGH 68/100 | Watch |
| 3 | GRASS/USD ⭐ | 0.3232 | 82.50 | +0.09% | 1.64x | STRONG 81/100 | HIGH 61/100 | Watch |
| 4 | ALGO/USD | 0.102 | 82.43 | -0.63% | 0.41x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 5 | XLM/USD ⭐ | 0.12125 | 79.58 | +0.29% | 1.93x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 6 | SENT/USD | 0.025451 | 71.79 | +0.21% | 0.79x | MODERATE 66/100 | VERY_HIGH 74/100 | Watch |
| 7 | XAUT/USD | 3690 | 55.07 | -0.05% | 8.23x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 8 | PIEVERSE/USD | 4.5985 | 50.09 | +0.27% | 0.08x | MODERATE 50/100 | VERY_HIGH 81/100 | Watch |
| 9 | DOT/USD | 0.5444 | 44.24 | -0.46% | 1.12x | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | FUN/USD | 0.01034 | 44.18 | +0.10% | 0.33x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 11 | BCH/USD | 184.17 | 39.92 | +0.29% | 0.60x | MODERATE 50/100 | VERY_HIGH 75/100 | Watch |
| 12 | DGAI/USD | 0.76347 | 39.23 | +0.07% | 0.98x | WEAK 30/100 | VERY_HIGH 74/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 38.75 | 100.00 | +1.63% | 1.64x | 16828 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XLM/USD ⭐ | 0.121409 | 82.82 | +0.29% | 1.93x | 8948 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | TRUST/USD ⭐ | 0.08017 | 81.08 | +2.00% | 1.08x | 5682 | STRONG 81/100 | HIGH 68/100 | Watch |
| 4 | GRASS/USD ⭐ | 0.3232 | 79.05 | +0.09% | 1.64x | 3313 | STRONG 75/100 | HIGH 67/100 | Watch |

**Same-run overlap:** LTC/USD, TRUST/USD, GRASS/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
