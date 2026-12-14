# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T13:41:43.551766+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49299450697
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e11e70a71ea2df2cdc043135fc660dc1cb3d8fb2 (atomic ledger/results publication)
**Ledger generation:** 4115 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 155.1484 | 99.502 | 77.092 | +4.64% | +1.48% | 2.51x | 12.0 | 2026-12-14T13:41:34.432496+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 62.33 | 71.184 | 64.222 | +1.43% | +0.70% | 1.35x | 1.6 | 2026-12-14T13:41:34.432496+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 3 | MON/USD | 0.00744 | 64.265 | 70.853 | +10.06% | -0.14% | 0.41x | 27.0 | 2026-12-14T13:41:34.432496+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | PIEVERSE/USD | 4.9852 | 60.365 | 42.397 | +2.11% | +0.59% | 2.78x | 10.4 | 2026-12-14T13:41:34.432496+00:00 | Not calibrated | STRONG 80/100 | HIGH 66/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.8056 | 55.606 | 70.177 | +9.95% | -2.46% | 0.77x | 17.4 | 2026-12-14T13:41:34.432496+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 6 | FARTCOIN/USD | 0.05867 | 52.888 | 37.546 | +1.52% | +0.07% | 4.81x | 10.2 | 2026-12-14T13:41:34.432496+00:00 | Not calibrated | MODERATE 66/100 | HIGH 66/100 | Watch | WATCH |
| 7 | WLFI/USD | 0.00677 | 50.706 | 61.416 | +6.45% | -1.02% | 0.44x | 29.7 | 2026-12-14T13:41:34.432496+00:00 | Not calibrated | WEAK 20/100 | EXTREME 100/100 | Do nothing | WATCH |
| 8 | DOT/USD | 0.5594 | 50.553 | 34.746 | +0.56% | +0.16% | 3.44x | 3.6 | 2026-12-14T13:41:34.432496+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 9 | TIA/USD | 0.2409 | 45.672 | 44.866 | +2.38% | -0.33% | 1.25x | 8.3 | 2026-12-14T13:41:34.432496+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | SUI/USD | 0.5794 | 41.060 | 40.079 | +0.38% | +0.21% | 0.99x | 3.5 | 2026-12-14T13:41:34.432496+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 11 | TRX/USD | 0.27795 | 38.962 | 39.294 | +0.63% | +0.04% | 0.95x | 1.0 | 2026-12-14T13:41:34.432496+00:00 | Not calibrated | WEAK 39/100 | HIGH 67/100 | Watch | WATCH |
| 12 | UNI/USD | 4.0162 | 38.025 | 47.351 | +1.53% | -0.04% | 0.09x | 4.2 | 2026-12-14T13:41:34.432496+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 77.092 | 155.1484 | +1.48% | 2.51x |
| 2 | MON/USD | 70.853 | 0.00744 | -0.14% | 0.41x |
| 3 | TRUMP/USD | 70.177 | 0.8056 | -2.46% | 0.77x |
| 4 | HYPE/USD | 64.222 | 62.33 | +0.70% | 1.35x |
| 5 | WLFI/USD | 61.416 | 0.00677 | -1.02% | 0.44x |
| 6 | UNI/USD | 47.351 | 4.0162 | -0.04% | 0.09x |
| 7 | TIA/USD | 44.866 | 0.2409 | -0.33% | 1.25x |
| 8 | PIEVERSE/USD | 42.397 | 4.9852 | +0.59% | 2.78x |
| 9 | SUI/USD | 40.079 | 0.5794 | +0.21% | 0.99x |
| 10 | TRX/USD | 39.294 | 0.27795 | +0.04% | 0.95x |
| 11 | FARTCOIN/USD | 37.546 | 0.05867 | +0.07% | 4.81x |
| 12 | DOT/USD | 34.746 | 0.5594 | +0.16% | 3.44x |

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

- Persisted scans: 4115; predictions: 39553; observations: 2489586.
- Matured sampled outcomes across 1/6/24/48h: 117367; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49299450697 · **Generation:** 4115 · **Legacy run:** 49299450697
**Main quote time:** 2026-12-14T13:41:43.551766+00:00 · **Legacy report time:** 2026-12-14T13:42:23.117058+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 155.1484 | 99.50 | +1.48% | 2.51x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 62.33 | 71.18 | +0.70% | 1.35x | STRONG 91/100 | HIGH 55/100 | Watch |
| 3 | MON/USD | 0.00744 | 64.27 | -0.14% | 0.41x | WEAK 27/100 | EXTREME 88/100 | Do nothing |
| 4 | PIEVERSE/USD | 4.9852 | 60.37 | +0.59% | 2.78x | STRONG 80/100 | HIGH 66/100 | Watch |
| 5 | TRUMP/USD | 0.8056 | 55.61 | -2.46% | 0.77x | WEAK 28/100 | VERY_HIGH 83/100 | Do nothing |
| 6 | FARTCOIN/USD | 0.05867 | 52.89 | +0.07% | 4.81x | MODERATE 66/100 | HIGH 66/100 | Watch |
| 7 | WLFI/USD | 0.00677 | 50.71 | -1.02% | 0.44x | WEAK 20/100 | EXTREME 100/100 | Do nothing |
| 8 | DOT/USD | 0.5594 | 50.55 | +0.16% | 3.44x | STRONG 70/100 | HIGH 60/100 | Watch |
| 9 | TIA/USD | 0.2409 | 45.67 | -0.33% | 1.25x | WEAK 33/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | SUI/USD | 0.5794 | 41.06 | +0.21% | 0.99x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 11 | TRX/USD | 0.27795 | 38.96 | +0.04% | 0.95x | WEAK 39/100 | HIGH 67/100 | Watch |
| 12 | UNI/USD | 4.0162 | 38.02 | -0.04% | 0.09x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 155.7462 | 93.58 | +1.48% | 2.51x | 6559 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 62.33 | 66.24 | +0.70% | 1.35x | 10237 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** TAO/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
