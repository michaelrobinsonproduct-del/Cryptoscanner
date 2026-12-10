# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T17:24:33.197966+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48602528964
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a56f580672d98d11d56249347f26ed126afd82e6 (atomic ledger/results publication)
**Ledger generation:** 3700 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 588; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.100051 | 80.248 | 86.932 | +7.43% | -0.66% | 0.66x | 5.8 | 2026-12-10T17:24:25.731966+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | JTO/USD | 0.16172 | 60.849 | 63.526 | +5.29% | -2.33% | 1.90x | 8.7 | 2026-12-10T17:24:25.731966+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 3 | ALGO/USD | 0.09442 | 52.523 | 44.473 | +0.37% | -0.53% | 2.07x | 11.7 | 2026-12-10T17:24:25.731966+00:00 | Not calibrated | MODERATE 51/100 | HIGH 67/100 | Watch | WATCH |
| 4 | XDC/USD | 0.02424 | 47.785 | 33.815 | +1.30% | -0.21% | 3.36x | 16.5 | 2026-12-10T17:24:25.731966+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | STRK/USD | 0.04409 | 46.042 | 49.508 | +2.34% | -0.43% | 0.87x | 18.1 | 2026-12-10T17:24:25.731966+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | FET/USD | 0.0889 | 44.459 | 48.022 | +2.30% | +0.11% | 0.59x | 22.5 | 2026-12-10T17:24:25.731966+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 7 | GRASS/USD | 0.2907 | 42.470 | 40.575 | +2.65% | -2.62% | 2.97x | 24.1 | 2026-12-10T17:24:25.731966+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | AZTEC/USD | 0.008986 | 42.367 | 44.486 | +3.00% | -0.50% | 1.04x | 14.5 | 2026-12-10T17:24:25.731966+00:00 | Not calibrated | WEAK 26/100 | EXTREME 86/100 | Do nothing | WATCH |
| 9 | APE/USD | 0.05276 | 34.262 | 58.024 | +8.47% | -3.47% | 0.36x | 39.7 | 2026-12-10T17:24:25.731966+00:00 | Not calibrated | WEAK 7/100 | EXTREME 97/100 | Do nothing | WATCH |
| 10 | PEARL/USD | 1.4614 | 32.048 | 35.598 | +1.58% | -0.04% | 0.67x | 16.4 | 2026-12-10T17:24:25.731966+00:00 | Not calibrated | WEAK 16/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | WIF/USD | 0.1176 | 28.103 | 34.173 | +1.64% | -0.59% | 0.69x | 17.0 | 2026-12-10T17:24:25.731966+00:00 | Not calibrated | WEAK 14/100 | EXTREME 94/100 | Do nothing | WATCH |
| 12 | PIEVERSE/USD | 4.3751 | 27.588 | 32.541 | +0.97% | +0.21% | 0.40x | 13.5 | 2026-12-10T17:24:25.731966+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 86.932 | 0.100051 | -0.66% | 0.66x |
| 2 | JTO/USD | 63.526 | 0.16172 | -2.33% | 1.90x |
| 3 | APE/USD | 58.024 | 0.05276 | -3.47% | 0.36x |
| 4 | STRK/USD | 49.508 | 0.04409 | -0.43% | 0.87x |
| 5 | FET/USD | 48.022 | 0.0889 | +0.11% | 0.59x |
| 6 | AZTEC/USD | 44.486 | 0.008986 | -0.50% | 1.04x |
| 7 | ALGO/USD | 44.473 | 0.09442 | -0.53% | 2.07x |
| 8 | GRASS/USD | 40.575 | 0.2907 | -2.62% | 2.97x |
| 9 | PEARL/USD | 35.598 | 1.4614 | -0.04% | 0.67x |
| 10 | WIF/USD | 34.173 | 0.1176 | -0.59% | 0.69x |
| 11 | XDC/USD | 33.815 | 0.02424 | -0.21% | 3.36x |
| 12 | PIEVERSE/USD | 32.541 | 4.3751 | +0.21% | 0.40x |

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

- Persisted scans: 3700; predictions: 34785; observations: 2240690.
- Matured sampled outcomes across 1/6/24/48h: 98150; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48602528964 · **Generation:** 3700 · **Legacy run:** 48602528964
**Main quote time:** 2026-12-10T17:24:33.197966+00:00 · **Legacy report time:** 2026-12-10T17:25:17.277675+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD | 0.100051 | 80.25 | -0.66% | 0.66x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 2 | JTO/USD | 0.16172 | 60.85 | -2.33% | 1.90x | MODERATE 50/100 | VERY_HIGH 77/100 | Do nothing |
| 3 | ALGO/USD | 0.09442 | 52.52 | -0.53% | 2.07x | MODERATE 51/100 | HIGH 67/100 | Watch |
| 4 | XDC/USD ⭐ | 0.02424 | 47.79 | -0.21% | 3.36x | MODERATE 59/100 | VERY_HIGH 72/100 | Watch |
| 5 | STRK/USD | 0.04409 | 46.04 | -0.43% | 0.87x | WEAK 23/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | FET/USD | 0.0889 | 44.46 | +0.11% | 0.59x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |
| 7 | GRASS/USD | 0.2907 | 42.47 | -2.62% | 2.97x | WEAK 41/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | AZTEC/USD | 0.008986 | 42.37 | -0.50% | 1.04x | WEAK 26/100 | EXTREME 86/100 | Do nothing |
| 9 | APE/USD | 0.05276 | 34.26 | -3.47% | 0.36x | WEAK 7/100 | EXTREME 97/100 | Do nothing |
| 10 | PEARL/USD | 1.4614 | 32.05 | -0.04% | 0.67x | WEAK 16/100 | EXTREME 87/100 | Do nothing |
| 11 | WIF/USD | 0.1176 | 28.10 | -0.59% | 0.69x | WEAK 14/100 | EXTREME 94/100 | Do nothing |
| 12 | PIEVERSE/USD | 4.3751 | 27.59 | +0.21% | 0.40x | WEAK 39/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD ⭐ | 0.02424 | 45.69 | +0.08% | 2.53x | 3928 | STRONG 73/100 | HIGH 66/100 | Watch |

**Same-run overlap:** XDC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
