# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T19:26:07.201609+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49015394786
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 150bb7384a8d323b0f3dbda95314888623be15a4 (atomic ledger/results publication)
**Ledger generation:** 3931 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00712 | 92.117 | 73.440 | +9.54% | +2.60% | 1.57x | 14.0 | 2026-12-12T19:26:00.445009+00:00 | Not calibrated | STRONG 86/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | DGAI/USD | 0.83382 | 84.965 | 83.546 | +8.57% | -0.08% | 1.18x | 12.2 | 2026-12-12T19:26:00.445009+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | FLR/USD | 0.00433 | 72.589 | 70.778 | +7.90% | +0.16% | 1.10x | 11.6 | 2026-12-12T19:26:00.445009+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 4 | LTC/USD | 39.65 | 65.730 | 71.664 | +2.56% | +0.00% | 0.41x | 2.5 | 2026-12-12T19:26:00.445009+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XBT/USD | 47704.2 | 63.206 | 66.496 | +1.64% | +0.02% | 0.66x | 0.0 | 2026-12-12T19:26:00.445009+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | JUP/USD | 0.20116 | 60.416 | 48.702 | +3.00% | -0.45% | 2.39x | 10.0 | 2026-12-12T19:26:00.445009+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 7 | ZEC/USD | 725.56 | 56.918 | 62.452 | +1.20% | +0.31% | 0.29x | 1.9 | 2026-12-12T19:26:00.445009+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ETH/USD | 1462.07 | 56.650 | 61.377 | +0.92% | +0.14% | 0.46x | 0.1 | 2026-12-12T19:26:00.445009+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XRP/USD | 0.7797 | 54.408 | 60.009 | +0.72% | +0.01% | 0.44x | 0.1 | 2026-12-12T19:26:00.445009+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SOL/USD | 57.49 | 48.980 | 56.574 | +0.35% | +0.07% | 0.21x | 1.7 | 2026-12-12T19:26:00.445009+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TRX/USD | 0.272466 | 46.097 | 48.513 | +1.80% | +0.03% | 0.74x | 1.5 | 2026-12-12T19:26:00.445009+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | AVAX/USD | 5.724 | 42.090 | 44.313 | +0.77% | +0.16% | 0.70x | 1.7 | 2026-12-12T19:26:00.445009+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 83.546 | 0.83382 | -0.08% | 1.18x |
| 2 | MON/USD | 73.440 | 0.00712 | +2.60% | 1.57x |
| 3 | LTC/USD | 71.664 | 39.65 | +0.00% | 0.41x |
| 4 | FLR/USD | 70.778 | 0.00433 | +0.16% | 1.10x |
| 5 | XBT/USD | 66.496 | 47704.2 | +0.02% | 0.66x |
| 6 | ZEC/USD | 62.452 | 725.56 | +0.31% | 0.29x |
| 7 | ETH/USD | 61.377 | 1462.07 | +0.14% | 0.46x |
| 8 | XRP/USD | 60.009 | 0.7797 | +0.01% | 0.44x |
| 9 | SOL/USD | 56.574 | 57.49 | +0.07% | 0.21x |
| 10 | JUP/USD | 48.702 | 0.20116 | -0.45% | 2.39x |
| 11 | TRX/USD | 48.513 | 0.272466 | +0.03% | 0.74x |
| 12 | AVAX/USD | 44.313 | 5.724 | +0.16% | 0.70x |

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

- Persisted scans: 3931; predictions: 37409; observations: 2378818.
- Matured sampled outcomes across 1/6/24/48h: 108737; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 862 (sampled only; not a success-rate estimate).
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

**Writer:** 49015394786 · **Generation:** 3931 · **Legacy run:** 49015394786
**Main quote time:** 2026-12-12T19:26:07.201609+00:00 · **Legacy report time:** 2026-12-12T19:26:57.869292+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00712 | 92.12 | +2.60% | 1.57x | STRONG 96/100 | HIGH 66/100 | Consider small entry |
| 2 | DGAI/USD | 0.83382 | 84.96 | -0.08% | 1.18x | MODERATE 47/100 | VERY_HIGH 74/100 | Watch |
| 3 | FLR/USD ⭐ | 0.00433 | 72.59 | +0.16% | 1.10x | MODERATE 66/100 | VERY_HIGH 80/100 | Watch |
| 4 | LTC/USD | 39.65 | 65.73 | +0.00% | 0.41x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 5 | XBT/USD | 47704.2 | 63.21 | +0.02% | 0.66x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 6 | JUP/USD | 0.20116 | 60.42 | -0.45% | 2.39x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 7 | ZEC/USD | 725.56 | 56.92 | +0.31% | 0.29x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 8 | ETH/USD | 1462.07 | 56.65 | +0.14% | 0.46x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 9 | XRP/USD | 0.7797 | 54.41 | +0.01% | 0.44x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | SOL/USD | 57.49 | 48.98 | +0.07% | 0.21x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 11 | TRX/USD | 0.272466 | 46.10 | +0.03% | 0.74x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 12 | AVAX/USD | 5.724 | 42.09 | +0.16% | 0.70x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00713 | 83.35 | +2.60% | 1.57x | 2687 | STRONG 87/100 | VERY_HIGH 72/100 | Watch |
| 2 | FLR/USD ⭐ | 0.004328 | 68.43 | +0.16% | 1.10x | 2233 | MODERATE 64/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** MON/USD, FLR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
