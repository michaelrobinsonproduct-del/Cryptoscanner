# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T02:09:06.141118+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47248746015
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 515e371042c8aab2093b37cfae10941507178d23 (atomic ledger/results publication)
**Ledger generation:** 2937 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09875 | 78.656 | 83.514 | +5.09% | +0.77% | 0.13x | 14.2 | 2026-12-04T02:08:57.900513+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002636 | 73.862 | 59.807 | +1.54% | -0.19% | 2.90x | 11.4 | 2026-12-04T02:08:57.900513+00:00 | Not calibrated | MODERATE 62/100 | HIGH 67/100 | Watch | WATCH |
| 3 | ZEC/USD | 948.01 | 65.944 | 56.226 | +0.50% | -1.06% | 3.73x | 4.5 | 2026-12-04T02:08:57.900513+00:00 | Not calibrated | MODERATE 63/100 | HIGH 65/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0568779 | 62.555 | 61.481 | +0.96% | -0.13% | 1.17x | 0.4 | 2026-12-04T02:08:57.900513+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XRP/USD | 0.85531 | 57.365 | 59.563 | +0.67% | -0.17% | 0.86x | 0.2 | 2026-12-04T02:08:57.900513+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | SUI/USD | 0.6584 | 57.279 | 63.288 | +1.29% | +0.00% | 0.40x | 1.5 | 2026-12-04T02:08:57.900513+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ADA/USD | 0.141852 | 56.947 | 57.852 | +0.88% | -0.12% | 0.97x | 6.6 | 2026-12-04T02:08:57.900513+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | DASH/USD | 32.357 | 55.742 | 57.741 | +0.68% | -0.38% | 0.99x | 4.0 | 2026-12-04T02:08:57.900513+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | LINK/USD | 8.65032 | 54.011 | 58.547 | +0.75% | -0.10% | 0.60x | 3.4 | 2026-12-04T02:08:57.900513+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TRUMP/USD | 0.8305 | 52.914 | 51.400 | +1.47% | +0.46% | 0.92x | 1.2 | 2026-12-04T02:08:57.900513+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 11 | HBAR/USD | 0.0504 | 48.824 | 55.059 | +0.82% | -0.18% | 0.47x | 4.0 | 2026-12-04T02:08:57.900513+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | SHIB/USD | 3.51e-06 | 29.977 | 35.973 | +0.54% | +0.11% | 0.34x | 5.7 | 2026-12-04T02:08:57.900513+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 83.514 | 0.09875 | +0.77% | 0.13x |
| 2 | SUI/USD | 63.288 | 0.6584 | +0.00% | 0.40x |
| 3 | XDG/USD | 61.481 | 0.0568779 | -0.13% | 1.17x |
| 4 | PUMP/USD | 59.807 | 0.002636 | -0.19% | 2.90x |
| 5 | XRP/USD | 59.563 | 0.85531 | -0.17% | 0.86x |
| 6 | LINK/USD | 58.547 | 8.65032 | -0.10% | 0.60x |
| 7 | ADA/USD | 57.852 | 0.141852 | -0.12% | 0.97x |
| 8 | DASH/USD | 57.741 | 32.357 | -0.38% | 0.99x |
| 9 | ZEC/USD | 56.226 | 948.01 | -1.06% | 3.73x |
| 10 | HBAR/USD | 55.059 | 0.0504 | -0.18% | 0.47x |
| 11 | TRUMP/USD | 51.400 | 0.8305 | +0.46% | 0.92x |
| 12 | SHIB/USD | 35.973 | 3.51e-06 | +0.11% | 0.34x |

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

- Persisted scans: 2937; predictions: 26921; observations: 1781594.
- Matured sampled outcomes across 1/6/24/48h: 74062; gap abstentions: 28972. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47248746015 · **Generation:** 2937 · **Legacy run:** 47248746015
**Main quote time:** 2026-12-04T02:09:06.141118+00:00 · **Legacy report time:** 2026-12-04T02:09:45.977297+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09875 | 78.66 | +0.77% | 0.13x | MODERATE 64/100 | VERY_HIGH 76/100 | Watch |
| 2 | PUMP/USD | 0.002636 | 73.86 | -0.19% | 2.90x | MODERATE 62/100 | HIGH 67/100 | Watch |
| 3 | ZEC/USD | 948.01 | 65.94 | -1.06% | 3.73x | MODERATE 63/100 | HIGH 65/100 | Watch |
| 4 | XDG/USD | 0.0568779 | 62.56 | -0.13% | 1.17x | WEAK 41/100 | HIGH 68/100 | Watch |
| 5 | XRP/USD | 0.85531 | 57.37 | -0.17% | 0.86x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 6 | SUI/USD | 0.6584 | 57.28 | +0.00% | 0.40x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 7 | ADA/USD | 0.141852 | 56.95 | -0.12% | 0.97x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 8 | DASH/USD | 32.357 | 55.74 | -0.38% | 0.99x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 9 | LINK/USD | 8.65032 | 54.01 | -0.10% | 0.60x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TRUMP/USD | 0.8305 | 52.91 | +0.46% | 0.92x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 11 | HBAR/USD | 0.0504 | 48.82 | -0.18% | 0.47x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | SHIB/USD | 3.51e-06 | 29.98 | +0.11% | 0.34x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |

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
