# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T15:00:10.781647+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51802931473
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e48a7767335c2f8dab7b44ed9489916561d4fff6 (atomic ledger/results publication)
**Ledger generation:** 5387 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.70748 | 82.997 | 81.555 | +7.48% | +0.52% | 0.88x | 13.9 | 2026-12-25T15:00:04.461650+00:00 | Not calibrated | MODERATE 66/100 | HIGH 68/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03801 | 71.895 | 70.466 | +4.68% | -0.47% | 1.38x | 2.6 | 2026-12-25T15:00:04.461650+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SUI/USD | 0.5857 | 68.812 | 56.172 | +0.41% | -0.22% | 2.37x | 3.4 | 2026-12-25T15:00:04.461650+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ETH/USD | 1575.14 | 63.194 | 61.227 | +0.94% | -0.31% | 1.35x | 0.8 | 2026-12-25T15:00:04.461650+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 49450 | 59.532 | 58.790 | +0.54% | -0.14% | 1.15x | 0.0 | 2026-12-25T15:00:04.461650+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XRP/USD | 0.81445 | 57.910 | 58.279 | +0.49% | -0.26% | 1.09x | 0.4 | 2026-12-25T15:00:04.461650+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.929e-06 | 56.633 | 44.669 | +0.49% | -0.61% | 5.18x | 2.5 | 2026-12-25T15:00:04.461650+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 8 | AAVE/USD | 94.67 | 52.929 | 39.403 | +0.36% | -0.29% | 9.04x | 4.2 | 2026-12-25T15:00:04.461650+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 9 | BNB/USD | 465.34 | 51.752 | 37.481 | +0.42% | -0.15% | 6.83x | 3.0 | 2026-12-25T15:00:04.461650+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 10 | CC/USD | 0.08473 | 49.461 | 55.414 | +2.70% | +0.07% | 0.37x | 4.7 | 2026-12-25T15:00:04.461650+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | CAP/USD | 0.099587 | 45.054 | 52.720 | +3.90% | +0.14% | 0.16x | 20.3 | 2026-12-25T15:00:04.461650+00:00 | Not calibrated | WEAK 33/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | CRV/USD | 0.13853 | 43.356 | 48.054 | +3.00% | -0.87% | 0.97x | 12.3 | 2026-12-25T15:00:04.461650+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 81.555 | 0.70748 | +0.52% | 0.88x |
| 2 | NIGHT/USD | 70.466 | 0.03801 | -0.47% | 1.38x |
| 3 | ETH/USD | 61.227 | 1575.14 | -0.31% | 1.35x |
| 4 | XBT/USD | 58.790 | 49450 | -0.14% | 1.15x |
| 5 | XRP/USD | 58.279 | 0.81445 | -0.26% | 1.09x |
| 6 | SUI/USD | 56.172 | 0.5857 | -0.22% | 2.37x |
| 7 | CC/USD | 55.414 | 0.08473 | +0.07% | 0.37x |
| 8 | CAP/USD | 52.720 | 0.099587 | +0.14% | 0.16x |
| 9 | CRV/USD | 48.054 | 0.13853 | -0.87% | 0.97x |
| 10 | PEPE/USD | 44.669 | 3.929e-06 | -0.61% | 5.18x |
| 11 | AAVE/USD | 39.403 | 94.67 | -0.29% | 9.04x |
| 12 | BNB/USD | 37.481 | 465.34 | -0.15% | 6.83x |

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

- Persisted scans: 5387; predictions: 52342; observations: 3253171.
- Matured sampled outcomes across 1/6/24/48h: 155857; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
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

**Writer:** 51802931473 · **Generation:** 5387 · **Legacy run:** 51802931473
**Main quote time:** 2026-12-25T15:00:10.781647+00:00 · **Legacy report time:** 2026-12-25T15:00:30.375809+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.70748 | 83.00 | +0.52% | 0.88x | MODERATE 66/100 | HIGH 68/100 | Watch |
| 2 | NIGHT/USD | 0.03801 | 71.89 | -0.47% | 1.38x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 3 | SUI/USD | 0.5857 | 68.81 | -0.22% | 2.37x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD | 1575.14 | 63.19 | -0.31% | 1.35x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 49450 | 59.53 | -0.14% | 1.15x | WEAK 40/100 | HIGH 68/100 | Watch |
| 6 | XRP/USD | 0.81445 | 57.91 | -0.26% | 1.09x | WEAK 39/100 | HIGH 68/100 | Watch |
| 7 | PEPE/USD | 3.929e-06 | 56.63 | -0.61% | 5.18x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 8 | AAVE/USD | 94.67 | 52.93 | -0.29% | 9.04x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 9 | BNB/USD | 465.34 | 51.75 | -0.15% | 6.83x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 10 | CC/USD | 0.08473 | 49.46 | +0.07% | 0.37x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 11 | CAP/USD | 0.099587 | 45.05 | +0.14% | 0.16x | WEAK 33/100 | EXTREME 87/100 | Do nothing |
| 12 | CRV/USD | 0.13853 | 43.36 | -0.87% | 0.97x | WEAK 22/100 | VERY_HIGH 79/100 | Do nothing |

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
