# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T22:45:29.618273+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51679889834
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 28192370430f755965b4929f9db1ada525c35c46 (atomic ledger/results publication)
**Ledger generation:** 5318 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003114 | 99.751 | 84.590 | +11.53% | +0.03% | 6.92x | 9.7 | 2026-12-24T22:45:23.332554+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ZEC/USD | 785.9 | 93.931 | 92.809 | +10.42% | -2.71% | 2.47x | 14.4 | 2026-12-24T22:45:23.332554+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 3 | XRP/USD | 0.80846 | 93.744 | 85.849 | +4.42% | -0.26% | 1.92x | 0.1 | 2026-12-24T22:45:23.332554+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 48905.1 | 87.417 | 83.292 | +4.04% | -0.94% | 1.88x | 0.0 | 2026-12-24T22:45:23.332554+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | HYPE/USD | 70.05 | 83.782 | 74.013 | +2.82% | -1.05% | 6.67x | 1.4 | 2026-12-24T22:45:23.332554+00:00 | Not calibrated | STRONG 72/100 | HIGH 65/100 | Watch | WATCH |
| 6 | SOL/USD | 60.84 | 76.470 | 74.056 | +2.84% | -0.72% | 1.60x | 1.6 | 2026-12-24T22:45:23.332554+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 7 | MON/USD | 0.00898 | 75.830 | 74.336 | +7.42% | +0.00% | 1.15x | 11.2 | 2026-12-24T22:45:23.332554+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5812 | 75.350 | 63.172 | +1.41% | -0.56% | 5.53x | 3.4 | 2026-12-24T22:45:23.332554+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XLM/USD | 0.11865 | 75.331 | 69.338 | +2.98% | -0.45% | 1.83x | 2.3 | 2026-12-24T22:45:23.332554+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ENA/USD | 0.1305 | 73.052 | 72.320 | +3.57% | -0.76% | 1.45x | 15.4 | 2026-12-24T22:45:23.332554+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |
| 11 | LIGHTER/USD | 2.481 | 71.742 | 76.229 | +7.54% | -1.55% | 1.33x | 8.1 | 2026-12-24T22:45:23.332554+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 12 | ADA/USD | 0.129856 | 68.923 | 58.281 | +1.90% | -0.87% | 6.25x | 4.3 | 2026-12-24T22:45:23.332554+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 92.809 | 785.9 | -2.71% | 2.47x |
| 2 | XRP/USD | 85.849 | 0.80846 | -0.26% | 1.92x |
| 3 | PUMP/USD | 84.590 | 0.003114 | +0.03% | 6.92x |
| 4 | XBT/USD | 83.292 | 48905.1 | -0.94% | 1.88x |
| 5 | LIGHTER/USD | 76.229 | 2.481 | -1.55% | 1.33x |
| 6 | MON/USD | 74.336 | 0.00898 | +0.00% | 1.15x |
| 7 | SOL/USD | 74.056 | 60.84 | -0.72% | 1.60x |
| 8 | HYPE/USD | 74.013 | 70.05 | -1.05% | 6.67x |
| 9 | ENA/USD | 72.320 | 0.1305 | -0.76% | 1.45x |
| 10 | XLM/USD | 69.338 | 0.11865 | -0.45% | 1.83x |
| 11 | SUI/USD | 63.172 | 0.5812 | -0.56% | 5.53x |
| 12 | ADA/USD | 58.281 | 0.129856 | -0.87% | 6.25x |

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

- Persisted scans: 5318; predictions: 51558; observations: 3211566.
- Matured sampled outcomes across 1/6/24/48h: 153004; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51679889834 · **Generation:** 5318 · **Legacy run:** 51679889834
**Main quote time:** 2026-12-24T22:45:29.618273+00:00 · **Legacy report time:** 2026-12-24T22:45:53.974541+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.003114 | 99.75 | +0.03% | 6.92x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD | 785.9 | 93.93 | -2.71% | 2.47x | STRONG 72/100 | VERY_HIGH 71/100 | Do nothing |
| 3 | XRP/USD | 0.80846 | 93.74 | -0.26% | 1.92x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD | 48905.1 | 87.42 | -0.94% | 1.88x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | HYPE/USD | 70.05 | 83.78 | -1.05% | 6.67x | STRONG 72/100 | HIGH 65/100 | Watch |
| 6 | SOL/USD | 60.84 | 76.47 | -0.72% | 1.60x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 7 | MON/USD | 0.00898 | 75.83 | +0.00% | 1.15x | MODERATE 58/100 | VERY_HIGH 73/100 | Watch |
| 8 | SUI/USD | 0.5812 | 75.35 | -0.56% | 5.53x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 9 | XLM/USD | 0.11865 | 75.33 | -0.45% | 1.83x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 10 | ENA/USD | 0.1305 | 73.05 | -0.76% | 1.45x | MODERATE 52/100 | HIGH 67/100 | Watch |
| 11 | LIGHTER/USD | 2.481 | 71.74 | -1.55% | 1.33x | MODERATE 56/100 | VERY_HIGH 70/100 | Do nothing |
| 12 | ADA/USD | 0.129856 | 68.92 | -0.87% | 6.25x | MODERATE 64/100 | HIGH 61/100 | Watch |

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
