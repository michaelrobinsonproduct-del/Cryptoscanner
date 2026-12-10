# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T04:44:27.004758+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48473602696
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b1ad99f12329dae08918aa347934416f8796aee1 (atomic ledger/results publication)
**Ledger generation:** 3632 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 152.1987 | 75.897 | 62.309 | +1.38% | -0.28% | 3.00x | 4.7 | 2026-12-10T04:44:18.146217+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TRUST/USD | 0.0815 | 70.129 | 69.262 | +5.98% | +1.85% | 0.16x | 30.9 | 2026-12-10T04:44:18.146217+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1008 | 62.716 | 49.231 | +0.60% | +0.50% | 2.10x | 19.9 | 2026-12-10T04:44:18.146217+00:00 | Not calibrated | STRONG 81/100 | HIGH 61/100 | Watch | WATCH |
| 4 | VVV/USD | 25.593 | 56.299 | 66.717 | +2.97% | -0.73% | 0.32x | 10.2 | 2026-12-10T04:44:18.146217+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | FET/USD | 0.0883 | 55.749 | 46.371 | +1.61% | +0.11% | 1.88x | 22.7 | 2026-12-10T04:44:18.146217+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |
| 6 | ZEC/USD | 800.19 | 49.871 | 58.015 | +0.69% | -0.99% | 0.68x | 3.6 | 2026-12-10T04:44:18.146217+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | DOT/USD | 0.5465 | 49.864 | 54.425 | +1.49% | +0.22% | 0.43x | 1.8 | 2026-12-10T04:44:18.146217+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XMR/USD | 358.45 | 43.848 | 49.699 | +0.34% | -0.03% | 0.43x | 15.3 | 2026-12-10T04:44:18.146217+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | HBAR/USD | 0.04898 | 37.669 | 40.108 | +0.31% | -0.04% | 0.78x | 4.1 | 2026-12-10T04:44:18.146217+00:00 | Not calibrated | WEAK 24/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | SHIB/USD | 3.314e-06 | 36.650 | 27.695 | +0.27% | -0.15% | 1.97x | 12.1 | 2026-12-10T04:44:18.146217+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 11 | XPL/USD | 0.02483 | 35.366 | 36.958 | +1.06% | +0.32% | 0.68x | 12.1 | 2026-12-10T04:44:18.146217+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | TIA/USD | 0.2505 | 33.101 | 34.497 | +1.01% | -0.04% | 0.88x | 8.0 | 2026-12-10T04:44:18.146217+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 69.262 | 0.0815 | +1.85% | 0.16x |
| 2 | VVV/USD | 66.717 | 25.593 | -0.73% | 0.32x |
| 3 | TAO/USD | 62.309 | 152.1987 | -0.28% | 3.00x |
| 4 | ZEC/USD | 58.015 | 800.19 | -0.99% | 0.68x |
| 5 | DOT/USD | 54.425 | 0.5465 | +0.22% | 0.43x |
| 6 | XMR/USD | 49.699 | 358.45 | -0.03% | 0.43x |
| 7 | ENA/USD | 49.231 | 0.1008 | +0.50% | 2.10x |
| 8 | FET/USD | 46.371 | 0.0883 | +0.11% | 1.88x |
| 9 | HBAR/USD | 40.108 | 0.04898 | -0.04% | 0.78x |
| 10 | XPL/USD | 36.958 | 0.02483 | +0.32% | 0.68x |
| 11 | TIA/USD | 34.497 | 0.2505 | -0.04% | 0.88x |
| 12 | SHIB/USD | 27.695 | 3.314e-06 | -0.15% | 1.97x |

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

- Persisted scans: 3632; predictions: 34151; observations: 2200502.
- Matured sampled outcomes across 1/6/24/48h: 96166; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 643 (sampled only; not a success-rate estimate).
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

**Writer:** 48473602696 · **Generation:** 3632 · **Legacy run:** 48473602696
**Main quote time:** 2026-12-10T04:44:27.004758+00:00 · **Legacy report time:** 2026-12-10T04:45:09.328497+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 152.1987 | 75.90 | -0.28% | 3.00x | STRONG 78/100 | HIGH 61/100 | Watch |
| 2 | TRUST/USD | 0.0815 | 70.13 | +1.85% | 0.16x | MODERATE 55/100 | VERY_HIGH 82/100 | Watch |
| 3 | ENA/USD | 0.1008 | 62.72 | +0.50% | 2.10x | STRONG 81/100 | HIGH 61/100 | Watch |
| 4 | VVV/USD | 25.593 | 56.30 | -0.73% | 0.32x | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | FET/USD | 0.0883 | 55.75 | +0.11% | 1.88x | MODERATE 53/100 | HIGH 67/100 | Watch |
| 6 | ZEC/USD | 800.19 | 49.87 | -0.99% | 0.68x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | DOT/USD | 0.5465 | 49.86 | +0.22% | 0.43x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 8 | XMR/USD | 358.45 | 43.85 | -0.03% | 0.43x | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | HBAR/USD | 0.04898 | 37.67 | -0.04% | 0.78x | WEAK 24/100 | HIGH 68/100 | Do nothing |
| 10 | SHIB/USD | 3.314e-06 | 36.65 | -0.15% | 1.97x | WEAK 33/100 | VERY_HIGH 72/100 | Do nothing |
| 11 | XPL/USD | 0.02483 | 35.37 | +0.32% | 0.68x | WEAK 43/100 | VERY_HIGH 81/100 | Watch |
| 12 | TIA/USD | 0.2505 | 33.10 | -0.04% | 0.88x | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 152.1987 | 57.62 | +0.30% | 1.79x | 9869 | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 2 | GRASS/USD | 0.2889 | 55.91 | +1.65% | 8.86x | 1978 | MODERATE 68/100 | VERY_HIGH 82/100 | Watch |
| 3 | XRP/USD | 0.81583 | 53.69 | +0.52% | 1.52x | 37157 | STRONG 72/100 | HIGH 55/100 | Watch |

**Same-run overlap:** TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
