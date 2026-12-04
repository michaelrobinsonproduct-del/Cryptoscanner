# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T14:00:00.524641+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47348410641
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 621f0c35215fa5c4ebdee81983a59941390305d7 (atomic ledger/results publication)
**Ledger generation:** 3006 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 595; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10033 | 82.285 | 94.514 | +6.77% | -1.87% | 0.71x | 11.0 | 2026-12-04T13:59:53.727190+00:00 | Not calibrated | WEAK 41/100 | EXTREME 86/100 | Do nothing | WATCH |
| 2 | STRK/USD | 0.03522 | 67.762 | 63.515 | +3.04% | +2.04% | 0.40x | 25.6 | 2026-12-04T13:59:53.727190+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | PIEVERSE/USD | 2.6907 | 64.497 | 48.941 | +4.94% | +0.11% | 13.73x | 37.9 | 2026-12-04T13:59:53.727190+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | TRX/USD | 0.284376 | 59.285 | 49.985 | +0.72% | +0.07% | 1.90x | 2.6 | 2026-12-04T13:59:53.727190+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.002612 | 54.594 | 41.302 | +0.62% | -0.34% | 2.99x | 15.3 | 2026-12-04T13:59:53.727190+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |
| 6 | DCR/USD | 9.861 | 38.623 | 35.037 | +0.60% | -0.02% | 1.37x | 1.0 | 2026-12-04T13:59:53.727190+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | MEGA/USD | 0.0378 | 33.854 | 37.494 | +2.63% | -0.50% | 0.88x | 24.0 | 2026-12-04T13:59:53.727190+00:00 | Not calibrated | WEAK 12/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.514 | 0.10033 | -1.87% | 0.71x |
| 2 | STRK/USD | 63.515 | 0.03522 | +2.04% | 0.40x |
| 3 | TRX/USD | 49.985 | 0.284376 | +0.07% | 1.90x |
| 4 | PIEVERSE/USD | 48.941 | 2.6907 | +0.11% | 13.73x |
| 5 | PUMP/USD | 41.302 | 0.002612 | -0.34% | 2.99x |
| 6 | MEGA/USD | 37.494 | 0.0378 | -0.50% | 0.88x |
| 7 | DCR/USD | 35.037 | 9.861 | -0.02% | 1.37x |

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

- Persisted scans: 3006; predictions: 27402; observations: 1823402.
- Matured sampled outcomes across 1/6/24/48h: 75344; gap abstentions: 29994. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47348410641 · **Generation:** 3006 · **Legacy run:** 47348410641
**Main quote time:** 2026-12-04T14:00:00.524641+00:00 · **Legacy report time:** 2026-12-04T14:00:32.861010+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10033 | 82.29 | -1.87% | 0.71x | WEAK 41/100 | EXTREME 86/100 | Do nothing |
| 2 | STRK/USD | 0.03522 | 67.76 | +2.04% | 0.40x | MODERATE 54/100 | VERY_HIGH 82/100 | Watch |
| 3 | PIEVERSE/USD | 2.6907 | 64.50 | +0.11% | 13.73x | MODERATE 62/100 | VERY_HIGH 72/100 | Watch |
| 4 | TRX/USD | 0.284376 | 59.29 | +0.07% | 1.90x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 5 | PUMP/USD | 0.002612 | 54.59 | -0.34% | 2.99x | MODERATE 52/100 | HIGH 67/100 | Watch |
| 6 | DCR/USD | 9.861 | 38.62 | -0.02% | 1.37x | WEAK 39/100 | VERY_HIGH 73/100 | Watch |
| 7 | MEGA/USD | 0.0378 | 33.85 | -0.50% | 0.88x | WEAK 12/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BLESS/USD | 0.01375 | 59.51 | +0.80% | 1.36x | 1796 | MODERATE 60/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
