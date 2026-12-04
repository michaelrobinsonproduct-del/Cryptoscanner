# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T03:44:21.187993+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47260817228
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** ed1d8b25754612e213f7ee96edc588d9cf325263 (atomic ledger/results publication)
**Ledger generation:** 2946 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09594 | 76.757 | 62.891 | +2.10% | +0.70% | 2.03x | 13.6 | 2026-12-04T03:44:13.146390+00:00 | Not calibrated | STRONG 88/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | SUI/USD | 0.6519 | 71.742 | 55.514 | +0.29% | +0.25% | 2.61x | 3.1 | 2026-12-04T03:44:13.146390+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ADA/USD | 0.141006 | 70.865 | 55.112 | +0.27% | +0.15% | 5.49x | 3.6 | 2026-12-04T03:44:13.146390+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XRP/USD | 0.85625 | 54.913 | 59.928 | +0.78% | +0.23% | 0.38x | 1.1 | 2026-12-04T03:44:13.146390+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | POL/USD | 0.06861 | 53.824 | 35.889 | +0.54% | +0.59% | 3.49x | 5.8 | 2026-12-04T03:44:13.146390+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.5717 | 50.097 | 54.525 | +1.00% | +0.43% | 0.34x | 1.9 | 2026-12-04T03:44:13.146390+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | WIF/USD | 0.1367 | 44.041 | 37.461 | +1.26% | +0.37% | 1.47x | 7.3 | 2026-12-04T03:44:13.146390+00:00 | Not calibrated | MODERATE 67/100 | HIGH 60/100 | Watch | WATCH |
| 8 | CT/USD | 0.1446 | 43.973 | 35.458 | +1.97% | -1.30% | 2.67x | 20.7 | 2026-12-04T03:44:13.146390+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | TRUMP/USD | 0.8234 | 40.324 | 41.625 | +0.60% | -0.27% | 1.00x | 8.5 | 2026-12-04T03:44:13.146390+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | BILL/USD | 0.004422 | 33.819 | 33.231 | +0.48% | +0.84% | 0.64x | 11.4 | 2026-12-04T03:44:13.146390+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | PIEVERSE/USD | 2.5822 | 30.669 | 32.249 | +0.71% | +0.60% | 0.54x | 10.9 | 2026-12-04T03:44:13.146390+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | AIOZ/USD | 0.06245 | 28.100 | 29.959 | +0.37% | +0.14% | 0.74x | 9.6 | 2026-12-04T03:44:13.146390+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 62.891 | 0.09594 | +0.70% | 2.03x |
| 2 | XRP/USD | 59.928 | 0.85625 | +0.23% | 0.38x |
| 3 | SUI/USD | 55.514 | 0.6519 | +0.25% | 2.61x |
| 4 | ADA/USD | 55.112 | 0.141006 | +0.15% | 5.49x |
| 5 | PEARL/USD | 54.525 | 1.5717 | +0.43% | 0.34x |
| 6 | TRUMP/USD | 41.625 | 0.8234 | -0.27% | 1.00x |
| 7 | WIF/USD | 37.461 | 0.1367 | +0.37% | 1.47x |
| 8 | POL/USD | 35.889 | 0.06861 | +0.59% | 3.49x |
| 9 | CT/USD | 35.458 | 0.1446 | -1.30% | 2.67x |
| 10 | BILL/USD | 33.231 | 0.004422 | +0.84% | 0.64x |
| 11 | PIEVERSE/USD | 32.249 | 2.5822 | +0.60% | 0.54x |
| 12 | AIOZ/USD | 29.959 | 0.06245 | +0.14% | 0.74x |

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

- Persisted scans: 2946; predictions: 26989; observations: 1787075.
- Matured sampled outcomes across 1/6/24/48h: 74249; gap abstentions: 29150. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47260817228 · **Generation:** 2946 · **Legacy run:** 47260817228
**Main quote time:** 2026-12-04T03:44:21.187993+00:00 · **Legacy report time:** 2026-12-04T03:45:15.126959+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09594 | 76.76 | +0.70% | 2.03x | STRONG 88/100 | HIGH 61/100 | Consider small entry |
| 2 | SUI/USD | 0.6519 | 71.74 | +0.25% | 2.61x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 3 | ADA/USD | 0.141006 | 70.87 | +0.15% | 5.49x | STRONG 80/100 | HIGH 55/100 | Watch |
| 4 | XRP/USD | 0.85625 | 54.91 | +0.23% | 0.38x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 5 | POL/USD | 0.06861 | 53.82 | +0.59% | 3.49x | STRONG 82/100 | HIGH 60/100 | Watch |
| 6 | PEARL/USD | 1.5717 | 50.10 | +0.43% | 0.34x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 7 | WIF/USD | 0.1367 | 44.04 | +0.37% | 1.47x | MODERATE 67/100 | HIGH 60/100 | Watch |
| 8 | CT/USD | 0.1446 | 43.97 | -1.30% | 2.67x | WEAK 42/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | TRUMP/USD | 0.8234 | 40.32 | -0.27% | 1.00x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 10 | BILL/USD | 0.004422 | 33.82 | +0.84% | 0.64x | WEAK 42/100 | VERY_HIGH 81/100 | Watch |
| 11 | PIEVERSE/USD | 2.5822 | 30.67 | +0.60% | 0.54x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |
| 12 | AIOZ/USD | 0.06245 | 28.10 | +0.14% | 0.74x | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DCR/USD | 9.821 | 40.99 | +0.16% | 1.62x | 3213 | MODERATE 55/100 | HIGH 67/100 | Watch |
| 2 | TRIA/USD | 0.002539 | 39.64 | +0.75% | 1.15x | 2782 | MODERATE 45/100 | EXTREME 86/100 | Do nothing |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
