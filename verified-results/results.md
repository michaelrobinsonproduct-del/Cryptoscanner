# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T03:43:20.208219+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50965040778
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ec8d6c34334338bfa620dd2d35ca74c336e22af0 (atomic ledger/results publication)
**Ledger generation:** 4965 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BCH/USD | 183.7 | 80.168 | 64.706 | +4.11% | +0.09% | 12.97x | 3.3 | 2026-12-22T03:43:12.399515+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ETH/USD | 1503.52 | 78.878 | 63.329 | +1.19% | +0.11% | 2.65x | 0.1 | 2026-12-22T03:43:12.399515+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ONDO/USD | 0.15353 | 76.447 | 73.264 | +3.96% | -1.17% | 1.90x | 18.9 | 2026-12-22T03:43:12.399515+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 4 | TAO/USD | 168.3421 | 69.149 | 52.940 | +0.94% | +0.24% | 3.92x | 6.0 | 2026-12-22T03:43:12.399515+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XBT/USD | 45650.3 | 66.973 | 65.139 | +1.45% | +0.28% | 1.05x | 0.0 | 2026-12-22T03:43:12.399515+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 6 | VVV/USD | 30.036 | 66.358 | 73.817 | +3.19% | +0.02% | 0.25x | 7.0 | 2026-12-22T03:43:12.399515+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | LINK/USD | 7.72726 | 60.303 | 44.607 | +0.47% | +0.14% | 3.07x | 2.8 | 2026-12-22T03:43:12.399515+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ZEC/USD | 618.03 | 56.580 | 65.019 | +1.44% | -0.05% | 0.18x | 0.2 | 2026-12-22T03:43:12.399515+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | ALGO/USD | 0.09757 | 52.880 | 58.957 | +1.22% | +0.24% | 0.27x | 9.2 | 2026-12-22T03:43:12.399515+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | LTC/USD | 41.83 | 52.137 | 54.336 | +0.41% | -0.05% | 0.80x | 2.4 | 2026-12-22T03:43:12.399515+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | ADA/USD | 0.126391 | 50.175 | 50.729 | +0.42% | +0.15% | 0.87x | 1.6 | 2026-12-22T03:43:12.399515+00:00 | Not calibrated | MODERATE 45/100 | HIGH 62/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5611 | 49.254 | 55.595 | +0.34% | +0.29% | 0.22x | 3.6 | 2026-12-22T03:43:12.399515+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 73.817 | 30.036 | +0.02% | 0.25x |
| 2 | ONDO/USD | 73.264 | 0.15353 | -1.17% | 1.90x |
| 3 | XBT/USD | 65.139 | 45650.3 | +0.28% | 1.05x |
| 4 | ZEC/USD | 65.019 | 618.03 | -0.05% | 0.18x |
| 5 | BCH/USD | 64.706 | 183.7 | +0.09% | 12.97x |
| 6 | ETH/USD | 63.329 | 1503.52 | +0.11% | 2.65x |
| 7 | ALGO/USD | 58.957 | 0.09757 | +0.24% | 0.27x |
| 8 | SUI/USD | 55.595 | 0.5611 | +0.29% | 0.22x |
| 9 | LTC/USD | 54.336 | 41.83 | -0.05% | 0.80x |
| 10 | TAO/USD | 52.940 | 168.3421 | +0.24% | 3.92x |
| 11 | ADA/USD | 50.729 | 0.126391 | +0.15% | 0.87x |
| 12 | LINK/USD | 44.607 | 7.72726 | +0.14% | 3.07x |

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

- Persisted scans: 4965; predictions: 48295; observations: 2999976.
- Matured sampled outcomes across 1/6/24/48h: 141878; gap abstentions: 48592. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 995 (sampled only; not a success-rate estimate).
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

**Writer:** 50965040778 · **Generation:** 4965 · **Legacy run:** 50965040778
**Main quote time:** 2026-12-22T03:43:20.208219+00:00 · **Legacy report time:** 2026-12-22T03:44:08.836431+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BCH/USD ⭐ | 183.7 | 80.17 | +0.09% | 12.97x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1503.52 | 78.88 | +0.11% | 2.65x | STRONG 94/100 | HIGH 55/100 | Watch |
| 3 | ONDO/USD | 0.15353 | 76.45 | -1.17% | 1.90x | MODERATE 53/100 | VERY_HIGH 71/100 | Watch |
| 4 | TAO/USD | 168.3421 | 69.15 | +0.24% | 3.92x | STRONG 90/100 | HIGH 55/100 | Watch |
| 5 | XBT/USD ⭐ | 45650.3 | 66.97 | +0.28% | 1.05x | STRONG 78/100 | HIGH 62/100 | Watch |
| 6 | VVV/USD | 30.036 | 66.36 | +0.02% | 0.25x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 7 | LINK/USD | 7.72726 | 60.30 | +0.14% | 3.07x | STRONG 75/100 | HIGH 55/100 | Watch |
| 8 | ZEC/USD | 618.03 | 56.58 | -0.05% | 0.18x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | ALGO/USD | 0.09757 | 52.88 | +0.24% | 0.27x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 10 | LTC/USD | 41.83 | 52.14 | -0.05% | 0.80x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 11 | ADA/USD | 0.126391 | 50.17 | +0.15% | 0.87x | MODERATE 45/100 | HIGH 62/100 | Watch |
| 12 | SUI/USD | 0.5611 | 49.25 | +0.29% | 0.22x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BCH/USD ⭐ | 183.82 | 84.75 | +0.09% | 12.97x | 2646 | STRONG 97/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1503.99 | 73.53 | +0.11% | 2.65x | 42613 | STRONG 92/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD ⭐ | 45648.4 | 70.31 | +0.28% | 1.05x | 156557 | STRONG 80/100 | HIGH 62/100 | Watch |
| 4 | FET/USD | 0.0816 | 69.76 | +0.37% | 2.01x | 4243 | STRONG 80/100 | VERY_HIGH 72/100 | Watch |
| 5 | CC/USD | 0.08215 | 62.48 | +0.34% | 3.00x | 4355 | STRONG 86/100 | HIGH 60/100 | Watch |
| 6 | DGAI/USD | 0.72042 | 58.23 | +0.23% | 1.10x | 41691 | MODERATE 54/100 | VERY_HIGH 74/100 | Watch |
| 7 | XRP/USD | 0.75496 | 55.60 | +0.07% | 1.38x | 32721 | MODERATE 63/100 | HIGH 55/100 | Watch |

**Same-run overlap:** BCH/USD, ETH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
