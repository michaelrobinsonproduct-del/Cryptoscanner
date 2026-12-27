# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T09:40:50.533394+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52088863691
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 538b1494b86a705108cecb81b6195e83b49a720a (atomic ledger/results publication)
**Ledger generation:** 5560 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 49752.8 | 75.333 | 61.446 | +0.92% | -0.22% | 2.52x | 0.0 | 2026-12-27T09:40:41.869901+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XMR/USD | 391.27 | 73.576 | 54.282 | +0.56% | +0.86% | 7.26x | 9.2 | 2026-12-27T09:40:41.869901+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | BLESS/USD | 0.011 | 62.633 | 58.846 | +10.05% | -0.53% | 1.65x | 34.5 | 2026-12-27T09:40:41.869901+00:00 | Not calibrated | WEAK 41/100 | EXTREME 85/100 | Do nothing | WATCH |
| 4 | ETH/USD | 1595.73 | 62.113 | 62.780 | +1.12% | -0.33% | 1.10x | 0.1 | 2026-12-27T09:40:41.869901+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 5 | LTC/USD | 42.4 | 56.452 | 46.458 | +0.52% | +0.00% | 2.00x | 2.4 | 2026-12-27T09:40:41.869901+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 60.41 | 55.333 | 59.897 | +0.82% | -0.25% | 0.67x | 1.7 | 2026-12-27T09:40:41.869901+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XRP/USD | 0.80637 | 54.818 | 56.453 | +0.29% | -0.21% | 0.94x | 1.1 | 2026-12-27T09:40:41.869901+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | UNI/USD | 4.6971 | 52.654 | 60.379 | +3.37% | -0.60% | 0.53x | 7.6 | 2026-12-27T09:40:41.869901+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | BNB/USD | 469.22 | 49.489 | 35.435 | +0.56% | -0.19% | 3.09x | 2.3 | 2026-12-27T09:40:41.869901+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.0391 | 48.845 | 52.574 | +1.98% | +0.20% | 0.52x | 2.6 | 2026-12-27T09:40:41.869901+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ZEC/USD | 810.48 | 47.935 | 58.613 | +0.85% | -0.63% | 0.25x | 4.7 | 2026-12-27T09:40:41.869901+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.287003 | 45.400 | 36.388 | +0.45% | +0.01% | 1.89x | 0.0 | 2026-12-27T09:40:41.869901+00:00 | Not calibrated | MODERATE 58/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 62.780 | 1595.73 | -0.33% | 1.10x |
| 2 | XBT/USD | 61.446 | 49752.8 | -0.22% | 2.52x |
| 3 | UNI/USD | 60.379 | 4.6971 | -0.60% | 0.53x |
| 4 | SOL/USD | 59.897 | 60.41 | -0.25% | 0.67x |
| 5 | BLESS/USD | 58.846 | 0.011 | -0.53% | 1.65x |
| 6 | ZEC/USD | 58.613 | 810.48 | -0.63% | 0.25x |
| 7 | XRP/USD | 56.453 | 0.80637 | -0.21% | 0.94x |
| 8 | XMR/USD | 54.282 | 391.27 | +0.86% | 7.26x |
| 9 | NIGHT/USD | 52.574 | 0.0391 | +0.20% | 0.52x |
| 10 | LTC/USD | 46.458 | 42.4 | +0.00% | 2.00x |
| 11 | TRX/USD | 36.388 | 0.287003 | +0.01% | 1.89x |
| 12 | BNB/USD | 35.435 | 469.22 | -0.19% | 3.09x |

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

- Persisted scans: 5560; predictions: 53596; observations: 3357535.
- Matured sampled outcomes across 1/6/24/48h: 162445; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52088863691 · **Generation:** 5560 · **Legacy run:** 52088863691
**Main quote time:** 2026-12-27T09:40:50.533394+00:00 · **Legacy report time:** 2026-12-27T09:41:14.174590+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 49752.8 | 75.33 | -0.22% | 2.52x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | XMR/USD | 391.27 | 73.58 | +0.86% | 7.26x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 3 | BLESS/USD | 0.011 | 62.63 | -0.53% | 1.65x | WEAK 41/100 | EXTREME 85/100 | Do nothing |
| 4 | ETH/USD | 1595.73 | 62.11 | -0.33% | 1.10x | WEAK 41/100 | HIGH 68/100 | Watch |
| 5 | LTC/USD | 42.4 | 56.45 | +0.00% | 2.00x | MODERATE 63/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD | 60.41 | 55.33 | -0.25% | 0.67x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XRP/USD | 0.80637 | 54.82 | -0.21% | 0.94x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 8 | UNI/USD | 4.6971 | 52.65 | -0.60% | 0.53x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | BNB/USD | 469.22 | 49.49 | -0.19% | 3.09x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 10 | NIGHT/USD | 0.0391 | 48.84 | +0.20% | 0.52x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 11 | ZEC/USD | 810.48 | 47.94 | -0.63% | 0.25x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TRX/USD | 0.287003 | 45.40 | +0.01% | 1.89x | MODERATE 58/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
