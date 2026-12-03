# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T02:19:05.195304+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47018112674
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 6bd9c063de50f965f99ebc75b816f81acf06e085 (atomic ledger/results publication)
**Ledger generation:** 2805 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 394.73 | 82.860 | 64.033 | +1.58% | +0.77% | 2.80x | 4.1 | 2026-12-03T02:18:58.768287+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1663.39 | 77.366 | 62.636 | +1.10% | -0.05% | 5.80x | 0.1 | 2026-12-03T02:18:58.768287+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 777.87 | 75.818 | 60.355 | +1.03% | +0.09% | 4.52x | 3.7 | 2026-12-03T02:18:58.768287+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SUI/USD | 0.6634 | 68.716 | 54.242 | +0.79% | -0.11% | 3.06x | 1.5 | 2026-12-03T02:18:58.768287+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 71.14 | 58.770 | 60.852 | +0.94% | -0.11% | 0.85x | 1.4 | 2026-12-03T02:18:58.768287+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | XBT/USD | 59377.5 | 56.105 | 61.075 | +0.87% | -0.04% | 0.52x | 0.0 | 2026-12-03T02:18:58.768287+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | TAO/USD | 183.218 | 54.380 | 51.549 | +0.87% | +0.26% | 1.15x | 7.9 | 2026-12-03T02:18:58.768287+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 8 | NEAR/USD | 3.1535 | 52.724 | 57.357 | +0.38% | +0.22% | 0.43x | 0.6 | 2026-12-03T02:18:58.768287+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XRP/USD | 0.9306 | 48.979 | 58.181 | +0.46% | -0.10% | 0.13x | 0.1 | 2026-12-03T02:18:58.768287+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ADA/USD | 0.144136 | 46.823 | 47.242 | +0.36% | +0.15% | 0.88x | 5.8 | 2026-12-03T02:18:58.768287+00:00 | Not calibrated | WEAK 43/100 | HIGH 62/100 | Watch | WATCH |
| 11 | UNI/USD | 4.8162 | 45.613 | 47.541 | +1.76% | +0.23% | 0.69x | 3.9 | 2026-12-03T02:18:58.768287+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | MON/USD | 0.00918 | 42.491 | 51.471 | +1.44% | -0.33% | 0.26x | 10.9 | 2026-12-03T02:18:58.768287+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 64.033 | 394.73 | +0.77% | 2.80x |
| 2 | ETH/USD | 62.636 | 1663.39 | -0.05% | 5.80x |
| 3 | XBT/USD | 61.075 | 59377.5 | -0.04% | 0.52x |
| 4 | SOL/USD | 60.852 | 71.14 | -0.11% | 0.85x |
| 5 | ZEC/USD | 60.355 | 777.87 | +0.09% | 4.52x |
| 6 | XRP/USD | 58.181 | 0.9306 | -0.10% | 0.13x |
| 7 | NEAR/USD | 57.357 | 3.1535 | +0.22% | 0.43x |
| 8 | SUI/USD | 54.242 | 0.6634 | -0.11% | 3.06x |
| 9 | TAO/USD | 51.549 | 183.218 | +0.26% | 1.15x |
| 10 | MON/USD | 51.471 | 0.00918 | -0.33% | 0.26x |
| 11 | UNI/USD | 47.541 | 4.8162 | +0.23% | 0.69x |
| 12 | ADA/USD | 47.242 | 0.144136 | +0.15% | 0.88x |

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

- Persisted scans: 2805; predictions: 25701; observations: 1701139.
- Matured sampled outcomes across 1/6/24/48h: 71458; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 364 (sampled only; not a success-rate estimate).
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

**Writer:** 47018112674 · **Generation:** 2805 · **Legacy run:** 47018112674
**Main quote time:** 2026-12-03T02:19:05.195304+00:00 · **Legacy report time:** 2026-12-03T02:20:03.626811+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 394.73 | 82.86 | +0.77% | 2.80x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD | 1663.39 | 77.37 | -0.05% | 5.80x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 777.87 | 75.82 | +0.09% | 4.52x | STRONG 83/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD | 0.6634 | 68.72 | -0.11% | 3.06x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD | 71.14 | 58.77 | -0.11% | 0.85x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 6 | XBT/USD | 59377.5 | 56.11 | -0.04% | 0.52x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | TAO/USD | 183.218 | 54.38 | +0.26% | 1.15x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 8 | NEAR/USD | 3.1535 | 52.72 | +0.22% | 0.43x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 9 | XRP/USD | 0.9306 | 48.98 | -0.10% | 0.13x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ADA/USD | 0.144136 | 46.82 | +0.15% | 0.88x | WEAK 43/100 | HIGH 62/100 | Watch |
| 11 | UNI/USD | 4.8162 | 45.61 | +0.23% | 0.69x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 12 | MON/USD | 0.00918 | 42.49 | -0.33% | 0.26x | WEAK 21/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 394.47 | 64.23 | +0.97% | 2.54x | 12311 | STRONG 92/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
