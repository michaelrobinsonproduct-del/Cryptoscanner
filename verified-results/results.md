# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T14:02:33.948376+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51076051341
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cb32626133515ddb8c99bc45a72064734526d002 (atomic ledger/results publication)
**Ledger generation:** 5026 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 588; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10297 | 85.867 | 93.683 | +6.83% | -0.55% | 0.50x | 12.6 | 2026-12-22T14:02:24.834683+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15231 | 63.470 | 72.348 | +3.14% | -0.67% | 0.45x | 9.2 | 2026-12-22T14:02:24.834683+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.73135 | 59.161 | 57.077 | +3.81% | +0.12% | 1.15x | 26.1 | 2026-12-22T14:02:24.834683+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | LTC/USD | 42.22 | 57.629 | 56.226 | +1.34% | +0.17% | 1.06x | 4.7 | 2026-12-22T14:02:24.834683+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XBT/USD | 45260 | 56.418 | 59.068 | +0.58% | -0.09% | 0.78x | 0.0 | 2026-12-22T14:02:24.834683+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | ZEC/USD | 611.68 | 51.829 | 55.351 | +0.40% | -0.08% | 0.69x | 4.9 | 2026-12-22T14:02:24.834683+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | HYPE/USD | 65.34 | 50.994 | 55.297 | +0.26% | +0.34% | 0.40x | 3.1 | 2026-12-22T14:02:24.834683+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | WLD/USD | 0.2456 | 45.651 | 52.458 | +2.72% | -0.73% | 0.69x | 12.2 | 2026-12-22T14:02:24.834683+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | CC/USD | 0.08178 | 45.349 | 48.783 | +1.89% | +0.21% | 0.55x | 6.1 | 2026-12-22T14:02:24.834683+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRX/USD | 0.278267 | 43.944 | 47.699 | +0.30% | -0.04% | 0.64x | 1.7 | 2026-12-22T14:02:24.834683+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | DCR/USD | 7.439 | 33.908 | 40.909 | +1.90% | -0.15% | 0.37x | 6.7 | 2026-12-22T14:02:24.834683+00:00 | Not calibrated | WEAK 22/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | BNB/USD | 442.93 | 32.258 | 37.699 | +0.44% | -0.09% | 0.50x | 5.4 | 2026-12-22T14:02:24.834683+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.683 | 0.10297 | -0.55% | 0.50x |
| 2 | ONDO/USD | 72.348 | 0.15231 | -0.67% | 0.45x |
| 3 | XBT/USD | 59.068 | 45260 | -0.09% | 0.78x |
| 4 | DGAI/USD | 57.077 | 0.73135 | +0.12% | 1.15x |
| 5 | LTC/USD | 56.226 | 42.22 | +0.17% | 1.06x |
| 6 | ZEC/USD | 55.351 | 611.68 | -0.08% | 0.69x |
| 7 | HYPE/USD | 55.297 | 65.34 | +0.34% | 0.40x |
| 8 | WLD/USD | 52.458 | 0.2456 | -0.73% | 0.69x |
| 9 | CC/USD | 48.783 | 0.08178 | +0.21% | 0.55x |
| 10 | TRX/USD | 47.699 | 0.278267 | -0.04% | 0.64x |
| 11 | DCR/USD | 40.909 | 7.439 | -0.15% | 0.37x |
| 12 | BNB/USD | 37.699 | 442.93 | -0.09% | 0.50x |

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

- Persisted scans: 5026; predictions: 48957; observations: 3036318.
- Matured sampled outcomes across 1/6/24/48h: 143273; gap abstentions: 48938. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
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

**Writer:** 51076051341 · **Generation:** 5026 · **Legacy run:** 51076051341
**Main quote time:** 2026-12-22T14:02:33.948376+00:00 · **Legacy report time:** 2026-12-22T14:03:10.231524+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10297 | 85.87 | -0.55% | 0.50x | WEAK 43/100 | VERY_HIGH 82/100 | Watch |
| 2 | ONDO/USD | 0.15231 | 63.47 | -0.67% | 0.45x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.73135 | 59.16 | +0.12% | 1.15x | MODERATE 55/100 | VERY_HIGH 74/100 | Watch |
| 4 | LTC/USD ⭐ | 42.22 | 57.63 | +0.17% | 1.06x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 5 | XBT/USD | 45260 | 56.42 | -0.09% | 0.78x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 6 | ZEC/USD | 611.68 | 51.83 | -0.08% | 0.69x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | HYPE/USD | 65.34 | 50.99 | +0.34% | 0.40x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 8 | WLD/USD | 0.2456 | 45.65 | -0.73% | 0.69x | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | CC/USD | 0.08178 | 45.35 | +0.21% | 0.55x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRX/USD | 0.278267 | 43.94 | -0.04% | 0.64x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | DCR/USD | 7.439 | 33.91 | -0.15% | 0.37x | WEAK 22/100 | EXTREME 88/100 | Do nothing |
| 12 | BNB/USD | 442.93 | 32.26 | -0.09% | 0.50x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.73215 | 78.15 | +0.12% | 1.15x | 41893 | MODERATE 64/100 | VERY_HIGH 74/100 | Watch |
| 2 | LTC/USD ⭐ | 42.23 | 51.45 | +0.17% | 1.06x | 12050 | MODERATE 61/100 | HIGH 62/100 | Watch |

**Same-run overlap:** DGAI/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
