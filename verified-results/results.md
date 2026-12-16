# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T04:54:15.454655+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49721338657
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9a95334076e00cbb85d9786b148913c54060fb69 (atomic ledger/results publication)
**Ledger generation:** 4338 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 151.3734 | 101.625 | 84.939 | +4.82% | +0.34% | 2.58x | 7.6 | 2026-12-16T04:54:06.909752+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | LTC/USD | 42.78 | 90.435 | 90.067 | +5.34% | +0.31% | 0.88x | 4.7 | 2026-12-16T04:54:06.909752+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ETH/USD | 1405.42 | 78.653 | 67.973 | +1.90% | -0.08% | 2.11x | 0.7 | 2026-12-16T04:54:06.909752+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 4 | FARTCOIN/USD | 0.06066 | 71.058 | 64.149 | +4.30% | -1.45% | 2.41x | 13.2 | 2026-12-16T04:54:06.909752+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 5 | XMR/USD | 357 | 70.729 | 68.028 | +2.20% | +0.40% | 1.07x | 4.8 | 2026-12-16T04:54:06.909752+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 6 | HYPE/USD | 63.46 | 67.036 | 70.349 | +2.31% | +0.05% | 0.64x | 1.6 | 2026-12-16T04:54:06.909752+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | DOT/USD | 0.5458 | 65.337 | 50.878 | +2.29% | +0.33% | 2.28x | 1.8 | 2026-12-16T04:54:06.909752+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Watch | WATCH |
| 8 | SOL/USD | 55.84 | 65.055 | 67.129 | +1.86% | -0.11% | 0.85x | 1.8 | 2026-12-16T04:54:06.909752+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 9 | BNB/USD | 433.73 | 64.993 | 57.574 | +0.84% | +0.05% | 1.72x | 1.4 | 2026-12-16T04:54:06.909752+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 10 | TRUMP/USD | 0.7995 | 64.552 | 66.094 | +5.47% | +0.21% | 0.74x | 10.0 | 2026-12-16T04:54:06.909752+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | VVV/USD | 24.075 | 64.534 | 76.856 | +4.59% | -0.83% | 0.18x | 8.3 | 2026-12-16T04:54:06.909752+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XBT/USD | 44932.1 | 60.768 | 65.961 | +1.57% | -0.15% | 0.56x | 0.0 | 2026-12-16T04:54:06.909752+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 90.067 | 42.78 | +0.31% | 0.88x |
| 2 | TAO/USD | 84.939 | 151.3734 | +0.34% | 2.58x |
| 3 | VVV/USD | 76.856 | 24.075 | -0.83% | 0.18x |
| 4 | HYPE/USD | 70.349 | 63.46 | +0.05% | 0.64x |
| 5 | XMR/USD | 68.028 | 357 | +0.40% | 1.07x |
| 6 | ETH/USD | 67.973 | 1405.42 | -0.08% | 2.11x |
| 7 | SOL/USD | 67.129 | 55.84 | -0.11% | 0.85x |
| 8 | TRUMP/USD | 66.094 | 0.7995 | +0.21% | 0.74x |
| 9 | XBT/USD | 65.961 | 44932.1 | -0.15% | 0.56x |
| 10 | FARTCOIN/USD | 64.149 | 0.06066 | -1.45% | 2.41x |
| 11 | BNB/USD | 57.574 | 433.73 | +0.05% | 1.72x |
| 12 | DOT/USD | 50.878 | 0.5458 | +0.33% | 2.28x |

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

- Persisted scans: 4338; predictions: 41950; observations: 2622885.
- Matured sampled outcomes across 1/6/24/48h: 123611; gap abstentions: 39109. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49721338657 · **Generation:** 4338 · **Legacy run:** 49721338657
**Main quote time:** 2026-12-16T04:54:15.454655+00:00 · **Legacy report time:** 2026-12-16T04:54:42.317337+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 151.3734 | 101.62 | +0.34% | 2.58x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD | 42.78 | 90.44 | +0.31% | 0.88x | STRONG 75/100 | HIGH 62/100 | Watch |
| 3 | ETH/USD | 1405.42 | 78.65 | -0.08% | 2.11x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 4 | FARTCOIN/USD | 0.06066 | 71.06 | -1.45% | 2.41x | MODERATE 61/100 | VERY_HIGH 71/100 | Do nothing |
| 5 | XMR/USD ⭐ | 357 | 70.73 | +0.40% | 1.07x | STRONG 80/100 | HIGH 62/100 | Watch |
| 6 | HYPE/USD | 63.46 | 67.04 | +0.05% | 0.64x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 7 | DOT/USD | 0.5458 | 65.34 | +0.33% | 2.28x | STRONG 88/100 | HIGH 60/100 | Watch |
| 8 | SOL/USD | 55.84 | 65.06 | -0.11% | 0.85x | WEAK 38/100 | HIGH 68/100 | Watch |
| 9 | BNB/USD | 433.73 | 64.99 | +0.05% | 1.72x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 10 | TRUMP/USD | 0.7995 | 64.55 | +0.21% | 0.74x | MODERATE 57/100 | VERY_HIGH 81/100 | Watch |
| 11 | VVV/USD | 24.075 | 64.53 | -0.83% | 0.18x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 12 | XBT/USD | 44932.1 | 60.77 | -0.15% | 0.56x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 151.3734 | 92.32 | +0.34% | 2.58x | 8701 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 357 | 79.34 | +0.40% | 1.07x | 10541 | STRONG 85/100 | HIGH 62/100 | Watch |
| 3 | TRUST/USD | 0.07719 | 74.96 | +1.07% | 1.09x | 4269 | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** TAO/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
