# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T11:20:28.229888+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47808101555
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 35b27d1a08831de0e40a966dc03bcb0b452ecf7d (atomic ledger/results publication)
**Ledger generation:** 3381 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 314.28 | 96.915 | 87.417 | +5.38% | -0.63% | 2.26x | 10.5 | 2026-12-07T11:20:20.381855+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.692e-06 | 84.319 | 88.792 | +5.22% | +0.74% | 0.18x | 5.4 | 2026-12-07T11:20:20.381855+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XRP/USD | 0.79941 | 73.811 | 82.242 | +3.93% | -0.11% | 0.21x | 0.5 | 2026-12-07T11:20:20.381855+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ETH/USD | 1478.67 | 73.336 | 78.436 | +3.35% | -0.23% | 0.61x | 0.1 | 2026-12-07T11:20:20.381855+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XBT/USD | 47616 | 71.743 | 73.554 | +2.65% | +0.04% | 0.80x | 0.0 | 2026-12-07T11:20:20.381855+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XLM/USD | 0.122951 | 71.483 | 70.261 | +2.75% | -0.50% | 1.37x | 6.4 | 2026-12-07T11:20:20.381855+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0500655 | 64.825 | 69.996 | +2.18% | -0.30% | 0.63x | 0.5 | 2026-12-07T11:20:20.381855+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | BCH/USD | 186.85 | 63.727 | 63.418 | +3.58% | +0.33% | 0.86x | 5.9 | 2026-12-07T11:20:20.381855+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 9 | VVV/USD | 24.135 | 63.405 | 65.772 | +2.85% | -1.12% | 1.32x | 7.0 | 2026-12-07T11:20:20.381855+00:00 | Not calibrated | MODERATE 52/100 | HIGH 65/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5939 | 58.184 | 62.025 | +1.24% | -0.12% | 0.67x | 3.4 | 2026-12-07T11:20:20.381855+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | SOL/USD | 61.87 | 55.905 | 62.434 | +1.18% | -0.47% | 0.58x | 1.6 | 2026-12-07T11:20:20.381855+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.266312 | 53.671 | 60.775 | +0.95% | +0.00% | 0.29x | 1.7 | 2026-12-07T11:20:20.381855+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 88.792 | 3.692e-06 | +0.74% | 0.18x |
| 2 | XMR/USD | 87.417 | 314.28 | -0.63% | 2.26x |
| 3 | XRP/USD | 82.242 | 0.79941 | -0.11% | 0.21x |
| 4 | ETH/USD | 78.436 | 1478.67 | -0.23% | 0.61x |
| 5 | XBT/USD | 73.554 | 47616 | +0.04% | 0.80x |
| 6 | XLM/USD | 70.261 | 0.122951 | -0.50% | 1.37x |
| 7 | XDG/USD | 69.996 | 0.0500655 | -0.30% | 0.63x |
| 8 | VVV/USD | 65.772 | 24.135 | -1.12% | 1.32x |
| 9 | BCH/USD | 63.418 | 186.85 | +0.33% | 0.86x |
| 10 | SOL/USD | 62.434 | 61.87 | -0.47% | 0.58x |
| 11 | SUI/USD | 62.025 | 0.5939 | -0.12% | 0.67x |
| 12 | TRX/USD | 60.775 | 0.266312 | +0.00% | 0.29x |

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

- Persisted scans: 3381; predictions: 31496; observations: 2050712.
- Matured sampled outcomes across 1/6/24/48h: 89441; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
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

**Writer:** 47808101555 · **Generation:** 3381 · **Legacy run:** 47808101555
**Main quote time:** 2026-12-07T11:20:28.229888+00:00 · **Legacy report time:** 2026-12-07T11:21:11.139834+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 314.28 | 96.91 | -0.63% | 2.26x | STRONG 73/100 | HIGH 67/100 | Watch |
| 2 | PEPE/USD | 3.692e-06 | 84.32 | +0.74% | 0.18x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 3 | XRP/USD | 0.79941 | 73.81 | -0.11% | 0.21x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 4 | ETH/USD | 1478.67 | 73.34 | -0.23% | 0.61x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 5 | XBT/USD | 47616 | 71.74 | +0.04% | 0.80x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 6 | XLM/USD | 0.122951 | 71.48 | -0.50% | 1.37x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 7 | XDG/USD | 0.0500655 | 64.82 | -0.30% | 0.63x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 8 | BCH/USD | 186.85 | 63.73 | +0.33% | 0.86x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 9 | VVV/USD | 24.135 | 63.41 | -1.12% | 1.32x | MODERATE 52/100 | HIGH 65/100 | Watch |
| 10 | SUI/USD | 0.5939 | 58.18 | -0.12% | 0.67x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | SOL/USD | 61.87 | 55.90 | -0.47% | 0.58x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TRX/USD | 0.266312 | 53.67 | +0.00% | 0.29x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |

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
