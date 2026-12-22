# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T12:03:03.963309+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51051808410
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c1dc65d1e84537c99f63494757e357dfc969b950 (atomic ledger/results publication)
**Ledger generation:** 5014 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 580; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10199 | 102.254 | 90.271 | +5.81% | -0.60% | 2.60x | 10.8 | 2026-12-22T12:02:57.264491+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15463 | 82.539 | 83.406 | +4.71% | +0.17% | 0.83x | 9.1 | 2026-12-22T12:02:57.264491+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 3 | WLD/USD | 0.2476 | 71.961 | 60.147 | +3.56% | -0.64% | 4.90x | 8.1 | 2026-12-22T12:02:57.264491+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.74277 | 68.776 | 67.265 | +5.44% | +0.33% | 0.99x | 29.3 | 2026-12-22T12:02:57.264491+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | CC/USD | 0.08443 | 64.704 | 69.826 | +5.20% | -0.41% | 0.69x | 9.5 | 2026-12-22T12:02:57.264491+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | HYPE/USD | 66.01 | 63.359 | 62.507 | +1.29% | -0.29% | 1.23x | 3.0 | 2026-12-22T12:02:57.264491+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XBT/USD | 45281.8 | 58.893 | 59.407 | +0.63% | -0.38% | 1.14x | 0.0 | 2026-12-22T12:02:57.264491+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ZEC/USD | 616.31 | 54.017 | 61.420 | +1.16% | -0.17% | 0.35x | 3.4 | 2026-12-22T12:02:57.264491+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.278504 | 47.007 | 49.755 | +0.38% | -0.20% | 0.82x | 0.0 | 2026-12-22T12:02:57.264491+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | LTC/USD | 42.01 | 46.574 | 53.743 | +0.84% | -0.17% | 0.37x | 4.8 | 2026-12-22T12:02:57.264491+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | BCH/USD | 177.99 | 35.991 | 40.977 | +0.87% | -0.04% | 0.52x | 3.4 | 2026-12-22T12:02:57.264491+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | FET/USD | 0.0794 | 33.294 | 31.505 | +0.51% | -0.87% | 1.62x | 12.6 | 2026-12-22T12:02:57.264491+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 72/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 90.271 | 0.10199 | -0.60% | 2.60x |
| 2 | ONDO/USD | 83.406 | 0.15463 | +0.17% | 0.83x |
| 3 | CC/USD | 69.826 | 0.08443 | -0.41% | 0.69x |
| 4 | DGAI/USD | 67.265 | 0.74277 | +0.33% | 0.99x |
| 5 | HYPE/USD | 62.507 | 66.01 | -0.29% | 1.23x |
| 6 | ZEC/USD | 61.420 | 616.31 | -0.17% | 0.35x |
| 7 | WLD/USD | 60.147 | 0.2476 | -0.64% | 4.90x |
| 8 | XBT/USD | 59.407 | 45281.8 | -0.38% | 1.14x |
| 9 | LTC/USD | 53.743 | 42.01 | -0.17% | 0.37x |
| 10 | TRX/USD | 49.755 | 0.278504 | -0.20% | 0.82x |
| 11 | BCH/USD | 40.977 | 177.99 | -0.04% | 0.52x |
| 12 | FET/USD | 31.505 | 0.0794 | -0.87% | 1.62x |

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

- Persisted scans: 5014; predictions: 48823; observations: 3029304.
- Matured sampled outcomes across 1/6/24/48h: 142963; gap abstentions: 48863. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51051808410 · **Generation:** 5014 · **Legacy run:** 51051808410
**Main quote time:** 2026-12-22T12:03:03.963309+00:00 · **Legacy report time:** 2026-12-22T12:03:51.039164+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10199 | 102.25 | -0.60% | 2.60x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | ONDO/USD | 0.15463 | 82.54 | +0.17% | 0.83x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 3 | WLD/USD | 0.2476 | 71.96 | -0.64% | 4.90x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | DGAI/USD | 0.74277 | 68.78 | +0.33% | 0.99x | MODERATE 54/100 | VERY_HIGH 74/100 | Watch |
| 5 | CC/USD | 0.08443 | 64.70 | -0.41% | 0.69x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 6 | HYPE/USD | 66.01 | 63.36 | -0.29% | 1.23x | WEAK 42/100 | HIGH 68/100 | Watch |
| 7 | XBT/USD | 45281.8 | 58.89 | -0.38% | 1.14x | WEAK 39/100 | HIGH 68/100 | Watch |
| 8 | ZEC/USD | 616.31 | 54.02 | -0.17% | 0.35x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | TRX/USD | 0.278504 | 47.01 | -0.20% | 0.82x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 10 | LTC/USD | 42.01 | 46.57 | -0.17% | 0.37x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | BCH/USD | 177.99 | 35.99 | -0.04% | 0.52x | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | FET/USD | 0.0794 | 33.29 | -0.87% | 1.62x | WEAK 32/100 | VERY_HIGH 72/100 | Do nothing |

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
