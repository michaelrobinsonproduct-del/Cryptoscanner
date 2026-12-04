# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T08:59:20.428183+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47301643102
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 756165ba5dcaf68b04d2db9e6645d9b45c3d30ef (atomic ledger/results publication)
**Ledger generation:** 2977 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09719 | 84.716 | 75.383 | +3.43% | -0.64% | 2.25x | 7.2 | 2026-12-04T08:59:17.259105+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 2 | STABLE/USD | 0.02321 | 73.565 | 57.567 | +7.21% | +2.46% | 1.37x | 38.8 | 2026-12-04T08:59:17.259105+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | WIF/USD | 0.1358 | 38.690 | 25.528 | +0.59% | -0.37% | 5.82x | 22.0 | 2026-12-04T08:59:17.259105+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 4 | CAP/USD | 0.091095 | 31.375 | 37.903 | +1.17% | -0.25% | 0.47x | 5.9 | 2026-12-04T08:59:17.259105+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 5 | PIEVERSE/USD | 2.5939 | 30.597 | 37.841 | +1.16% | -0.27% | 0.41x | 6.5 | 2026-12-04T08:59:17.259105+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 6 | TRIA/USD | 0.00256 | 29.503 | 33.218 | +2.03% | -1.16% | 1.21x | 23.4 | 2026-12-04T08:59:17.259105+00:00 | Not calibrated | WEAK 15/100 | EXTREME 96/100 | Do nothing | WATCH |
| 7 | XPL/USD | 0.04583 | 18.139 | 29.446 | +0.26% | -0.79% | 0.26x | 13.1 | 2026-12-04T08:59:17.259105+00:00 | Not calibrated | WEAK 9/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 75.383 | 0.09719 | -0.64% | 2.25x |
| 2 | STABLE/USD | 57.567 | 0.02321 | +2.46% | 1.37x |
| 3 | CAP/USD | 37.903 | 0.091095 | -0.25% | 0.47x |
| 4 | PIEVERSE/USD | 37.841 | 2.5939 | -0.27% | 0.41x |
| 5 | TRIA/USD | 33.218 | 0.00256 | -1.16% | 1.21x |
| 6 | XPL/USD | 29.446 | 0.04583 | -0.79% | 0.26x |
| 7 | WIF/USD | 25.528 | 0.1358 | -0.37% | 5.82x |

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

- Persisted scans: 2977; predictions: 27173; observations: 1805954.
- Matured sampled outcomes across 1/6/24/48h: 74858; gap abstentions: 29689. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47301643102 · **Generation:** 2977 · **Legacy run:** 47301643102
**Main quote time:** 2026-12-04T08:59:20.428183+00:00 · **Legacy report time:** 2026-12-04T09:00:07.225947+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09719 | 84.72 | -0.64% | 2.25x | STRONG 82/100 | HIGH 61/100 | Watch |
| 2 | STABLE/USD ⭐ | 0.02321 | 73.56 | +2.46% | 1.37x | STRONG 77/100 | VERY_HIGH 72/100 | Watch |
| 3 | WIF/USD | 0.1358 | 38.69 | -0.37% | 5.82x | WEAK 39/100 | VERY_HIGH 78/100 | Watch |
| 4 | CAP/USD | 0.091095 | 31.38 | -0.25% | 0.47x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 5 | PIEVERSE/USD | 2.5939 | 30.60 | -0.27% | 0.41x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |
| 6 | TRIA/USD | 0.00256 | 29.50 | -1.16% | 1.21x | WEAK 15/100 | EXTREME 96/100 | Do nothing |
| 7 | XPL/USD | 0.04583 | 18.14 | -0.79% | 0.26x | WEAK 9/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09747 | 88.21 | +0.11% | 2.54x | 51214 | STRONG 94/100 | HIGH 61/100 | Watch |
| 2 | STABLE/USD ⭐ | 0.02305 | 76.64 | +0.52% | 1.97x | 3226 | STRONG 83/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** ALGO/USD, STABLE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
