# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T12:51:33.932176+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51787066336
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5306bf46528c68c455530b4b1c93b88eb3555200 (atomic ledger/results publication)
**Ledger generation:** 5378 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03888 | 89.914 | 85.048 | +7.08% | -0.49% | 1.73x | 2.6 | 2026-12-25T12:51:27.368449+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 2 | DGAI/USD | 0.7061 | 83.746 | 81.399 | +7.27% | +0.65% | 0.91x | 14.0 | 2026-12-25T12:51:27.368449+00:00 | Not calibrated | MODERATE 67/100 | HIGH 68/100 | Watch | WATCH |
| 3 | DOT/USD | 0.5789 | 74.345 | 59.604 | +3.56% | -0.05% | 6.16x | 1.7 | 2026-12-25T12:51:27.368449+00:00 | Not calibrated | MODERATE 67/100 | HIGH 66/100 | Watch | WATCH |
| 4 | ETH/USD | 1607.41 | 70.344 | 76.053 | +3.01% | -0.26% | 0.56x | 0.1 | 2026-12-25T12:51:27.368449+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XBT/USD | 50277.6 | 69.783 | 70.569 | +2.23% | -0.35% | 1.10x | 0.0 | 2026-12-25T12:51:27.368449+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XRP/USD | 0.82853 | 68.786 | 70.323 | +2.23% | -0.34% | 1.02x | 0.6 | 2026-12-25T12:51:27.368449+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XMR/USD | 391.8 | 67.732 | 64.585 | +1.99% | -0.19% | 1.41x | 8.7 | 2026-12-25T12:51:27.368449+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5979 | 65.575 | 71.685 | +2.50% | -0.32% | 0.55x | 1.7 | 2026-12-25T12:51:27.368449+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | BNB/USD | 471.84 | 62.654 | 48.024 | +1.82% | -0.07% | 4.14x | 1.9 | 2026-12-25T12:51:27.368449+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0508829 | 60.917 | 63.215 | +1.41% | -0.49% | 1.01x | 3.3 | 2026-12-25T12:51:27.368449+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 11 | SOL/USD | 62.24 | 58.019 | 66.208 | +1.72% | -0.34% | 0.35x | 1.6 | 2026-12-25T12:51:27.368449+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | AAVE/USD | 98.3 | 56.728 | 63.731 | +4.21% | -0.31% | 0.46x | 7.1 | 2026-12-25T12:51:27.368449+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 85.048 | 0.03888 | -0.49% | 1.73x |
| 2 | DGAI/USD | 81.399 | 0.7061 | +0.65% | 0.91x |
| 3 | ETH/USD | 76.053 | 1607.41 | -0.26% | 0.56x |
| 4 | SUI/USD | 71.685 | 0.5979 | -0.32% | 0.55x |
| 5 | XBT/USD | 70.569 | 50277.6 | -0.35% | 1.10x |
| 6 | XRP/USD | 70.323 | 0.82853 | -0.34% | 1.02x |
| 7 | SOL/USD | 66.208 | 62.24 | -0.34% | 0.35x |
| 8 | XMR/USD | 64.585 | 391.8 | -0.19% | 1.41x |
| 9 | AAVE/USD | 63.731 | 98.3 | -0.31% | 0.46x |
| 10 | XDG/USD | 63.215 | 0.0508829 | -0.49% | 1.01x |
| 11 | DOT/USD | 59.604 | 0.5789 | -0.05% | 6.16x |
| 12 | BNB/USD | 48.024 | 471.84 | -0.07% | 4.14x |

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

- Persisted scans: 5378; predictions: 52234; observations: 3247744.
- Matured sampled outcomes across 1/6/24/48h: 155471; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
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

**Writer:** 51787066336 · **Generation:** 5378 · **Legacy run:** 51787066336
**Main quote time:** 2026-12-25T12:51:33.932176+00:00 · **Legacy report time:** 2026-12-25T12:52:00.623853+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03888 | 89.91 | -0.49% | 1.73x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 2 | DGAI/USD | 0.7061 | 83.75 | +0.65% | 0.91x | MODERATE 67/100 | HIGH 68/100 | Watch |
| 3 | DOT/USD | 0.5789 | 74.34 | -0.05% | 6.16x | MODERATE 67/100 | HIGH 66/100 | Watch |
| 4 | ETH/USD | 1607.41 | 70.34 | -0.26% | 0.56x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 5 | XBT/USD | 50277.6 | 69.78 | -0.35% | 1.10x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 6 | XRP/USD | 0.82853 | 68.79 | -0.34% | 1.02x | WEAK 44/100 | HIGH 68/100 | Watch |
| 7 | XMR/USD | 391.8 | 67.73 | -0.19% | 1.41x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 8 | SUI/USD | 0.5979 | 65.58 | -0.32% | 0.55x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 9 | BNB/USD | 471.84 | 62.65 | -0.07% | 4.14x | MODERATE 61/100 | HIGH 66/100 | Watch |
| 10 | XDG/USD | 0.0508829 | 60.92 | -0.49% | 1.01x | WEAK 40/100 | HIGH 68/100 | Watch |
| 11 | SOL/USD | 62.24 | 58.02 | -0.34% | 0.35x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | AAVE/USD | 98.3 | 56.73 | -0.31% | 0.46x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZBCN/USD | 0.001473 | 80.81 | +0.68% | 4.73x | 2944 | STRONG 80/100 | EXTREME 89/100 | Do nothing |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
