# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T02:41:36.534465+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50955226783
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a42d3b56d4fdf50849a8936fa016b0cdd98fe395 (atomic ledger/results publication)
**Ledger generation:** 4959 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.15628 | 86.474 | 87.128 | +5.82% | +0.46% | 0.70x | 17.3 | 2026-12-22T02:41:27.578255+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | ETH/USD | 1501.94 | 81.417 | 62.585 | +1.09% | +0.77% | 3.33x | 0.1 | 2026-12-22T02:41:27.578255+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 30.008 | 72.550 | 71.163 | +3.09% | +0.70% | 0.79x | 8.7 | 2026-12-22T02:41:27.578255+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ZEC/USD | 613.95 | 71.505 | 58.619 | +0.77% | +1.03% | 1.77x | 3.6 | 2026-12-22T02:41:27.578255+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XBT/USD | 45473.4 | 65.385 | 62.388 | +1.06% | +0.56% | 1.02x | 0.0 | 2026-12-22T02:41:27.578255+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 6 | LTC/USD | 42.28 | 62.795 | 61.486 | +1.49% | +0.74% | 0.76x | 4.7 | 2026-12-22T02:41:27.578255+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 7 | DCR/USD | 7.391 | 59.134 | 38.939 | +1.25% | +1.04% | 6.59x | 2.7 | 2026-12-22T02:41:27.578255+00:00 | Not calibrated | STRONG 85/100 | HIGH 67/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.09733 | 51.965 | 56.690 | +0.98% | +0.03% | 0.51x | 10.3 | 2026-12-22T02:41:27.578255+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XLM/USD | 0.11189 | 51.231 | 50.291 | +0.44% | +0.29% | 0.95x | 2.9 | 2026-12-22T02:41:27.578255+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 10 | BCH/USD | 181.3 | 50.814 | 51.458 | +2.75% | +0.33% | 0.77x | 9.4 | 2026-12-22T02:41:27.578255+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.94e-06 | 49.848 | 39.701 | +0.72% | +0.79% | 1.62x | 2.5 | 2026-12-22T02:41:27.578255+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 12 | LINK/USD | 7.72346 | 43.012 | 43.426 | +0.42% | +0.46% | 0.73x | 5.3 | 2026-12-22T02:41:27.578255+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 87.128 | 0.15628 | +0.46% | 0.70x |
| 2 | VVV/USD | 71.163 | 30.008 | +0.70% | 0.79x |
| 3 | ETH/USD | 62.585 | 1501.94 | +0.77% | 3.33x |
| 4 | XBT/USD | 62.388 | 45473.4 | +0.56% | 1.02x |
| 5 | LTC/USD | 61.486 | 42.28 | +0.74% | 0.76x |
| 6 | ZEC/USD | 58.619 | 613.95 | +1.03% | 1.77x |
| 7 | ALGO/USD | 56.690 | 0.09733 | +0.03% | 0.51x |
| 8 | BCH/USD | 51.458 | 181.3 | +0.33% | 0.77x |
| 9 | XLM/USD | 50.291 | 0.11189 | +0.29% | 0.95x |
| 10 | LINK/USD | 43.426 | 7.72346 | +0.46% | 0.73x |
| 11 | PEPE/USD | 39.701 | 3.94e-06 | +0.79% | 1.62x |
| 12 | DCR/USD | 38.939 | 7.391 | +1.04% | 6.59x |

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

- Persisted scans: 4959; predictions: 48223; observations: 2996352.
- Matured sampled outcomes across 1/6/24/48h: 141804; gap abstentions: 48564. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50955226783 · **Generation:** 4959 · **Legacy run:** 50955226783
**Main quote time:** 2026-12-22T02:41:36.534465+00:00 · **Legacy report time:** 2026-12-22T02:42:21.332456+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD | 0.15628 | 86.47 | +0.46% | 0.70x | MODERATE 68/100 | VERY_HIGH 76/100 | Watch |
| 2 | ETH/USD ⭐ | 1501.94 | 81.42 | +0.77% | 3.33x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD | 30.008 | 72.55 | +0.70% | 0.79x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 4 | ZEC/USD ⭐ | 613.95 | 71.50 | +1.03% | 1.77x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 45473.4 | 65.39 | +0.56% | 1.02x | STRONG 78/100 | HIGH 62/100 | Watch |
| 6 | LTC/USD | 42.28 | 62.80 | +0.74% | 0.76x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 7 | DCR/USD | 7.391 | 59.13 | +1.04% | 6.59x | STRONG 85/100 | HIGH 67/100 | Watch |
| 8 | ALGO/USD | 0.09733 | 51.96 | +0.03% | 0.51x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 9 | XLM/USD | 0.11189 | 51.23 | +0.29% | 0.95x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 10 | BCH/USD | 181.3 | 50.81 | +0.33% | 0.77x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 11 | PEPE/USD | 3.94e-06 | 49.85 | +0.79% | 1.62x | STRONG 70/100 | HIGH 60/100 | Watch |
| 12 | LINK/USD | 7.72346 | 43.01 | +0.46% | 0.73x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1503.55 | 76.53 | +0.77% | 3.33x | 43023 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 45520.5 | 67.65 | +0.56% | 1.02x | 157232 | STRONG 79/100 | HIGH 62/100 | Watch |
| 3 | ZEC/USD ⭐ | 621.24 | 66.82 | +1.03% | 1.77x | 22067 | STRONG 83/100 | HIGH 61/100 | Consider small entry |
| 4 | SUI/USD | 0.5612 | 52.64 | +0.66% | 1.37x | 6404 | STRONG 71/100 | HIGH 55/100 | Watch |
| 5 | HYPE/USD | 65.29 | 52.02 | +0.72% | 1.44x | 12527 | STRONG 71/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD, ZEC/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
