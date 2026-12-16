# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T10:44:38.935985+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49777239355
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d4ec05bcdc73c54fc1bd8195415daad33ff13b3c (atomic ledger/results publication)
**Ledger generation:** 4371 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 64.02 | 92.617 | 75.895 | +3.21% | +0.34% | 15.78x | 3.1 | 2026-12-16T10:44:32.286181+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 3.547e-06 | 75.385 | 58.973 | +2.60% | +0.28% | 3.91x | 5.6 | 2026-12-16T10:44:32.286181+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 24.022 | 75.020 | 76.290 | +4.36% | -0.13% | 0.94x | 7.1 | 2026-12-16T10:44:32.286181+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 4 | AVAX/USD | 5.625 | 72.162 | 55.290 | +2.46% | +0.37% | 45.41x | 5.3 | 2026-12-16T10:44:32.286181+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | TRUMP/USD | 0.8292 | 65.654 | 66.130 | +9.39% | -0.35% | 1.13x | 26.5 | 2026-12-16T10:44:32.286181+00:00 | Not calibrated | WEAK 33/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | LTC/USD | 41.09 | 65.057 | 59.619 | +1.18% | -1.06% | 2.07x | 7.3 | 2026-12-16T10:44:32.286181+00:00 | Not calibrated | MODERATE 63/100 | HIGH 65/100 | Watch | WATCH |
| 7 | DOT/USD | 0.5451 | 63.969 | 50.250 | +2.16% | -0.26% | 6.17x | 3.7 | 2026-12-16T10:44:32.286181+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 8 | LINK/USD | 6.94721 | 62.481 | 48.139 | +0.35% | -0.13% | 5.30x | 3.3 | 2026-12-16T10:44:32.286181+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XMR/USD | 354.15 | 54.909 | 57.487 | +1.39% | -0.69% | 1.09x | 14.4 | 2026-12-16T10:44:32.286181+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 10 | HBAR/USD | 0.04507 | 54.582 | 41.021 | +0.40% | -0.29% | 3.31x | 2.2 | 2026-12-16T10:44:32.286181+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SOL/USD | 55.08 | 52.690 | 57.412 | +0.47% | -0.20% | 0.63x | 1.8 | 2026-12-16T10:44:32.286181+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.281346 | 47.977 | 45.655 | +0.93% | +0.07% | 1.20x | 3.0 | 2026-12-16T10:44:32.286181+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 76.290 | 24.022 | -0.13% | 0.94x |
| 2 | HYPE/USD | 75.895 | 64.02 | +0.34% | 15.78x |
| 3 | TRUMP/USD | 66.130 | 0.8292 | -0.35% | 1.13x |
| 4 | LTC/USD | 59.619 | 41.09 | -1.06% | 2.07x |
| 5 | PEPE/USD | 58.973 | 3.547e-06 | +0.28% | 3.91x |
| 6 | XMR/USD | 57.487 | 354.15 | -0.69% | 1.09x |
| 7 | SOL/USD | 57.412 | 55.08 | -0.20% | 0.63x |
| 8 | AVAX/USD | 55.290 | 5.625 | +0.37% | 45.41x |
| 9 | DOT/USD | 50.250 | 0.5451 | -0.26% | 6.17x |
| 10 | LINK/USD | 48.139 | 6.94721 | -0.13% | 5.30x |
| 11 | TRX/USD | 45.655 | 0.281346 | +0.07% | 1.20x |
| 12 | HBAR/USD | 41.021 | 0.04507 | -0.29% | 3.31x |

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

- Persisted scans: 4371; predictions: 42346; observations: 2642628.
- Matured sampled outcomes across 1/6/24/48h: 124409; gap abstentions: 39688. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49777239355 · **Generation:** 4371 · **Legacy run:** 49777239355
**Main quote time:** 2026-12-16T10:44:38.935985+00:00 · **Legacy report time:** 2026-12-16T10:45:09.381596+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 64.02 | 92.62 | +0.34% | 15.78x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD | 3.547e-06 | 75.39 | +0.28% | 3.91x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD | 24.022 | 75.02 | -0.13% | 0.94x | WEAK 43/100 | HIGH 68/100 | Watch |
| 4 | AVAX/USD ⭐ | 5.625 | 72.16 | +0.37% | 45.41x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | TRUMP/USD ⭐ | 0.8292 | 65.65 | -0.35% | 1.13x | WEAK 43/100 | EXTREME 85/100 | Do nothing |
| 6 | LTC/USD | 41.09 | 65.06 | -1.06% | 2.07x | MODERATE 63/100 | HIGH 65/100 | Watch |
| 7 | DOT/USD | 0.5451 | 63.97 | -0.26% | 6.17x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 8 | LINK/USD | 6.94721 | 62.48 | -0.13% | 5.30x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 9 | XMR/USD | 354.15 | 54.91 | -0.69% | 1.09x | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing |
| 10 | HBAR/USD | 0.04507 | 54.58 | -0.29% | 3.31x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 11 | SOL/USD | 55.08 | 52.69 | -0.20% | 0.63x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TRX/USD | 0.281346 | 47.98 | +0.07% | 1.20x | MODERATE 49/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63.98 | 93.22 | +0.58% | 61.25x | 17510 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TRUMP/USD ⭐ | 0.8292 | 76.30 | +0.42% | 1.60x | 5352 | STRONG 88/100 | HIGH 66/100 | Consider small entry |
| 3 | BABY/USD | 0.004486 | 74.01 | +0.92% | 1.18x | 3468 | MODERATE 67/100 | VERY_HIGH 80/100 | Watch |
| 4 | AVAX/USD ⭐ | 5.625 | 67.15 | +0.14% | 33.99x | 4073 | STRONG 89/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD, AVAX/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
