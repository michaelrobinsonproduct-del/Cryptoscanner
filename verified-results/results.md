# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T05:48:40.575515+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48481845828
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 54508c866083d05e14ebd1650bdfb2ff9def60f5 (atomic ledger/results publication)
**Ledger generation:** 3638 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.349 | 71.917 | 60.785 | +1.99% | -0.77% | 2.60x | 8.3 | 2026-12-10T05:48:32.920489+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XMR/USD | 360.49 | 67.373 | 57.760 | +0.91% | -0.16% | 2.04x | 7.2 | 2026-12-10T05:48:32.920489+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 3 | DOT/USD | 0.5427 | 60.554 | 47.846 | +0.78% | -0.46% | 8.15x | 5.5 | 2026-12-10T05:48:32.920489+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 4 | FET/USD | 0.0879 | 51.986 | 42.645 | +1.15% | -0.34% | 2.10x | 22.8 | 2026-12-10T05:48:32.920489+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | TAO/USD | 151.5587 | 51.693 | 60.725 | +0.96% | -0.38% | 0.29x | 1.9 | 2026-12-10T05:48:32.920489+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | XPL/USD | 0.02474 | 46.341 | 36.432 | +0.69% | -0.56% | 2.27x | 8.1 | 2026-12-10T05:48:32.920489+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |
| 7 | TRUST/USD | 0.07983 | 45.047 | 59.203 | +3.81% | -1.36% | 0.26x | 20.0 | 2026-12-10T05:48:32.920489+00:00 | Not calibrated | WEAK 18/100 | EXTREME 92/100 | Do nothing | WATCH |
| 8 | AKE/USD | 0.00056486 | 39.433 | 45.744 | +3.61% | -0.02% | 0.38x | 22.9 | 2026-12-10T05:48:32.920489+00:00 | Not calibrated | WEAK 15/100 | EXTREME 93/100 | Do nothing | WATCH |
| 9 | SUSHI/USD | 0.1297 | 37.549 | 38.469 | +3.26% | +0.54% | 0.64x | 30.9 | 2026-12-10T05:48:32.920489+00:00 | Not calibrated | WEAK 39/100 | EXTREME 94/100 | Do nothing | WATCH |
| 10 | ZAMA/USD | 0.04167 | 34.356 | 38.724 | +2.51% | -0.19% | 0.66x | 19.2 | 2026-12-10T05:48:32.920489+00:00 | Not calibrated | WEAK 17/100 | EXTREME 94/100 | Do nothing | WATCH |
| 11 | WIF/USD | 0.1173 | 32.722 | 36.476 | +1.38% | -0.68% | 0.96x | 8.5 | 2026-12-10T05:48:32.920489+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 60.785 | 25.349 | -0.77% | 2.60x |
| 2 | TAO/USD | 60.725 | 151.5587 | -0.38% | 0.29x |
| 3 | TRUST/USD | 59.203 | 0.07983 | -1.36% | 0.26x |
| 4 | XMR/USD | 57.760 | 360.49 | -0.16% | 2.04x |
| 5 | DOT/USD | 47.846 | 0.5427 | -0.46% | 8.15x |
| 6 | AKE/USD | 45.744 | 0.00056486 | -0.02% | 0.38x |
| 7 | FET/USD | 42.645 | 0.0879 | -0.34% | 2.10x |
| 8 | ZAMA/USD | 38.724 | 0.04167 | -0.19% | 0.66x |
| 9 | SUSHI/USD | 38.469 | 0.1297 | +0.54% | 0.64x |
| 10 | WIF/USD | 36.476 | 0.1173 | -0.68% | 0.96x |
| 11 | XPL/USD | 36.432 | 0.02474 | -0.56% | 2.27x |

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

- Persisted scans: 3638; predictions: 34216; observations: 2204090.
- Matured sampled outcomes across 1/6/24/48h: 96333; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48481845828 · **Generation:** 3638 · **Legacy run:** 48481845828
**Main quote time:** 2026-12-10T05:48:40.575515+00:00 · **Legacy report time:** 2026-12-10T05:49:08.118253+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 25.349 | 71.92 | -0.77% | 2.60x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | XMR/USD | 360.49 | 67.37 | -0.16% | 2.04x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 3 | DOT/USD | 0.5427 | 60.55 | -0.46% | 8.15x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 4 | FET/USD | 0.0879 | 51.99 | -0.34% | 2.10x | MODERATE 46/100 | VERY_HIGH 73/100 | Watch |
| 5 | TAO/USD | 151.5587 | 51.69 | -0.38% | 0.29x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | XPL/USD | 0.02474 | 46.34 | -0.56% | 2.27x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 7 | TRUST/USD | 0.07983 | 45.05 | -1.36% | 0.26x | WEAK 18/100 | EXTREME 92/100 | Do nothing |
| 8 | AKE/USD | 0.00056486 | 39.43 | -0.02% | 0.38x | WEAK 15/100 | EXTREME 93/100 | Do nothing |
| 9 | SUSHI/USD | 0.1297 | 37.55 | +0.54% | 0.64x | WEAK 39/100 | EXTREME 94/100 | Do nothing |
| 10 | ZAMA/USD | 0.04167 | 34.36 | -0.19% | 0.66x | WEAK 17/100 | EXTREME 94/100 | Do nothing |
| 11 | WIF/USD | 0.1173 | 32.72 | -0.68% | 0.96x | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing |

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
