# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T03:45:18.936271+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47474464341
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 590b91a4214cc44c8c2f250680843867a42f9aa0 (atomic ledger/results publication)
**Ledger generation:** 3078 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 284.01 | 77.947 | 62.675 | +1.12% | +2.53% | 1.26x | 0.4 | 2026-12-05T03:45:10.712485+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 2 | USELESS/USD | 0.07127 | 63.337 | 52.595 | +4.13% | +0.42% | 1.86x | 32.4 | 2026-12-05T03:45:10.712485+00:00 | Not calibrated | MODERATE 67/100 | HIGH 67/100 | Watch | WATCH |
| 3 | W/USD | 0.007018 | 61.969 | 45.972 | +2.42% | +0.20% | 9.25x | 10.0 | 2026-12-05T03:45:10.712485+00:00 | Not calibrated | STRONG 76/100 | HIGH 60/100 | Watch | WATCH |
| 4 | ENA/USD | 0.0859 | 60.382 | 56.584 | +1.06% | -0.35% | 1.55x | 11.7 | 2026-12-05T03:45:10.712485+00:00 | Not calibrated | MODERATE 45/100 | HIGH 67/100 | Watch | WATCH |
| 5 | AUD/USD | 0.65799 | 56.799 | 55.922 | +0.27% | +0.18% | 1.00x | 2.0 | 2026-12-05T03:45:10.712485+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XLM/USD | 0.104575 | 56.332 | 58.421 | +0.80% | -0.35% | 0.97x | 4.4 | 2026-12-05T03:45:10.712485+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | PUMP/USD | 0.002256 | 53.646 | 62.964 | +2.45% | -0.04% | 0.09x | 8.9 | 2026-12-05T03:45:10.712485+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | LTC/USD | 34.04 | 52.798 | 61.855 | +1.19% | -0.96% | 0.57x | 2.9 | 2026-12-05T03:45:10.712485+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | UNI/USD | 3.7514 | 45.593 | 56.761 | +0.88% | -0.52% | 0.14x | 8.8 | 2026-12-05T03:45:10.712485+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | CC/USD | 0.06529 | 44.691 | 44.014 | +1.15% | +0.57% | 0.78x | 9.2 | 2026-12-05T03:45:10.712485+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 11 | FIL/USD | 0.3995 | 43.716 | 46.406 | +0.63% | -0.45% | 0.96x | 2.5 | 2026-12-05T03:45:10.712485+00:00 | Not calibrated | WEAK 27/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | EIGEN/USD | 0.0697 | 36.454 | 20.015 | +0.43% | +0.29% | 4.96x | 28.7 | 2026-12-05T03:45:10.712485+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 62.964 | 0.002256 | -0.04% | 0.09x |
| 2 | XMR/USD | 62.675 | 284.01 | +2.53% | 1.26x |
| 3 | LTC/USD | 61.855 | 34.04 | -0.96% | 0.57x |
| 4 | XLM/USD | 58.421 | 0.104575 | -0.35% | 0.97x |
| 5 | UNI/USD | 56.761 | 3.7514 | -0.52% | 0.14x |
| 6 | ENA/USD | 56.584 | 0.0859 | -0.35% | 1.55x |
| 7 | AUD/USD | 55.922 | 0.65799 | +0.18% | 1.00x |
| 8 | USELESS/USD | 52.595 | 0.07127 | +0.42% | 1.86x |
| 9 | FIL/USD | 46.406 | 0.3995 | -0.45% | 0.96x |
| 10 | W/USD | 45.972 | 0.007018 | +0.20% | 9.25x |
| 11 | CC/USD | 44.014 | 0.06529 | +0.57% | 0.78x |
| 12 | EIGEN/USD | 20.015 | 0.0697 | +0.29% | 4.96x |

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

- Persisted scans: 3078; predictions: 27935; observations: 1866726.
- Matured sampled outcomes across 1/6/24/48h: 77319; gap abstentions: 30881. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47474464341 · **Generation:** 3078 · **Legacy run:** 47474464341
**Main quote time:** 2026-12-05T03:45:18.936271+00:00 · **Legacy report time:** 2026-12-05T03:45:47.825561+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 284.01 | 77.95 | +2.53% | 1.26x | STRONG 74/100 | HIGH 55/100 | Watch |
| 2 | USELESS/USD | 0.07127 | 63.34 | +0.42% | 1.86x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 3 | W/USD ⭐ | 0.007018 | 61.97 | +0.20% | 9.25x | STRONG 86/100 | HIGH 60/100 | Watch |
| 4 | ENA/USD | 0.0859 | 60.38 | -0.35% | 1.55x | MODERATE 45/100 | HIGH 67/100 | Watch |
| 5 | AUD/USD | 0.65799 | 56.80 | +0.18% | 1.00x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 6 | XLM/USD | 0.104575 | 56.33 | -0.35% | 0.97x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 7 | PUMP/USD | 0.002256 | 53.65 | -0.04% | 0.09x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | LTC/USD | 34.04 | 52.80 | -0.96% | 0.57x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | UNI/USD | 3.7514 | 45.59 | -0.52% | 0.14x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | CC/USD | 0.06529 | 44.69 | +0.57% | 0.78x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 11 | FIL/USD | 0.3995 | 43.72 | -0.45% | 0.96x | WEAK 27/100 | HIGH 68/100 | Do nothing |
| 12 | EIGEN/USD | 0.0697 | 36.45 | +0.29% | 4.96x | MODERATE 63/100 | VERY_HIGH 79/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.0367 | 91.65 | +1.33% | 1.66x | 17600 | STRONG 86/100 | HIGH 61/100 | Consider small entry |
| 2 | W/USD ⭐ | 0.007051 | 67.86 | +0.20% | 9.25x | 3734 | STRONG 89/100 | HIGH 60/100 | Watch |

**Same-run overlap:** W/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
