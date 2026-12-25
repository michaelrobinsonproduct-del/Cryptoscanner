# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T17:25:52.563423+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51820875252
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4033e9e698b690d30e1d257988373c4a2fb5ff8e (atomic ledger/results publication)
**Ledger generation:** 5397 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.70691 | 78.336 | 79.938 | +7.40% | -0.07% | 0.87x | 17.7 | 2026-12-25T17:25:44.287489+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03784 | 70.808 | 66.601 | +4.21% | -0.53% | 1.68x | 2.6 | 2026-12-25T17:25:44.287489+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XMR/USD | 393.7 | 67.686 | 70.858 | +2.48% | -0.01% | 0.69x | 3.1 | 2026-12-25T17:25:44.287489+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ETH/USD | 1569.77 | 61.996 | 59.167 | +0.60% | -0.36% | 1.46x | 0.1 | 2026-12-25T17:25:44.287489+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 5 | CC/USD | 0.08582 | 60.612 | 66.488 | +4.02% | -0.66% | 0.74x | 1.2 | 2026-12-25T17:25:44.287489+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XBT/USD | 49449.9 | 58.925 | 58.789 | +0.54% | -0.15% | 1.09x | 0.0 | 2026-12-25T17:25:44.287489+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.458 | 42.720 | 42.519 | +0.86% | +0.06% | 0.99x | 0.7 | 2026-12-25T17:25:44.287489+00:00 | Not calibrated | WEAK 41/100 | HIGH 62/100 | Watch | WATCH |
| 8 | DOT/USD | 0.5604 | 40.420 | 37.428 | +0.25% | -0.37% | 1.49x | 1.8 | 2026-12-25T17:25:44.287489+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 9 | BNB/USD | 465.17 | 30.400 | 37.502 | +0.38% | -0.26% | 0.42x | 1.3 | 2026-12-25T17:25:44.287489+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | ANTS/USD | 0.5003 | 25.255 | 36.284 | +0.72% | -1.61% | 0.70x | 8.0 | 2026-12-25T17:25:44.287489+00:00 | Not calibrated | WEAK 18/100 | EXTREME 85/100 | Do nothing | WATCH |
| 11 | TON/USD | 0.742 | 18.809 | 27.561 | +0.41% | +0.14% | 0.06x | 13.5 | 2026-12-25T17:25:44.287489+00:00 | Not calibrated | WEAK 24/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 79.938 | 0.70691 | -0.07% | 0.87x |
| 2 | XMR/USD | 70.858 | 393.7 | -0.01% | 0.69x |
| 3 | NIGHT/USD | 66.601 | 0.03784 | -0.53% | 1.68x |
| 4 | CC/USD | 66.488 | 0.08582 | -0.66% | 0.74x |
| 5 | ETH/USD | 59.167 | 1569.77 | -0.36% | 1.46x |
| 6 | XBT/USD | 58.789 | 49449.9 | -0.15% | 1.09x |
| 7 | PEARL/USD | 42.519 | 1.458 | +0.06% | 0.99x |
| 8 | BNB/USD | 37.502 | 465.17 | -0.26% | 0.42x |
| 9 | DOT/USD | 37.428 | 0.5604 | -0.37% | 1.49x |
| 10 | ANTS/USD | 36.284 | 0.5003 | -1.61% | 0.70x |
| 11 | TON/USD | 27.561 | 0.742 | +0.14% | 0.06x |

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

- Persisted scans: 5397; predictions: 52450; observations: 3259201.
- Matured sampled outcomes across 1/6/24/48h: 156305; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51820875252 · **Generation:** 5397 · **Legacy run:** 51820875252
**Main quote time:** 2026-12-25T17:25:52.563423+00:00 · **Legacy report time:** 2026-12-25T17:26:18.849344+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.70691 | 78.34 | -0.07% | 0.87x | WEAK 39/100 | VERY_HIGH 74/100 | Watch |
| 2 | NIGHT/USD | 0.03784 | 70.81 | -0.53% | 1.68x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 3 | XMR/USD | 393.7 | 67.69 | -0.01% | 0.69x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 4 | ETH/USD | 1569.77 | 62.00 | -0.36% | 1.46x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 5 | CC/USD | 0.08582 | 60.61 | -0.66% | 0.74x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 6 | XBT/USD | 49449.9 | 58.93 | -0.15% | 1.09x | WEAK 39/100 | HIGH 68/100 | Watch |
| 7 | PEARL/USD | 1.458 | 42.72 | +0.06% | 0.99x | WEAK 41/100 | HIGH 62/100 | Watch |
| 8 | DOT/USD | 0.5604 | 40.42 | -0.37% | 1.49x | WEAK 40/100 | HIGH 66/100 | Watch |
| 9 | BNB/USD | 465.17 | 30.40 | -0.26% | 0.42x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | ANTS/USD | 0.5003 | 25.25 | -1.61% | 0.70x | WEAK 18/100 | EXTREME 85/100 | Do nothing |
| 11 | TON/USD | 0.742 | 18.81 | +0.14% | 0.06x | WEAK 24/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD | 0.108355 | 81.80 | +1.97% | 1.31x | 9352 | STRONG 76/100 | HIGH 67/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
