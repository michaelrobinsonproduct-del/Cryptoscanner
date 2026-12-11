# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T01:55:30.405112+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48693262543
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2aaca98b4bdb9d7b885532422980302e74c81ef3 (atomic ledger/results publication)
**Ledger generation:** 3744 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09894 | 67.313 | 64.145 | +2.46% | -0.55% | 1.59x | 16.2 | 2026-12-11T01:55:24.058303+00:00 | Not calibrated | MODERATE 49/100 | HIGH 67/100 | Watch | WATCH |
| 2 | SOL/USD | 58.37 | 60.456 | 59.217 | +0.72% | -0.21% | 1.23x | 1.7 | 2026-12-11T01:55:24.058303+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 3 | STRK/USD | 0.04361 | 59.760 | 59.873 | +3.49% | +0.18% | 0.90x | 11.5 | 2026-12-11T01:55:24.058303+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XBT/USD | 47194.1 | 55.684 | 59.725 | +0.68% | -0.16% | 0.68x | 0.0 | 2026-12-11T01:55:24.058303+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | LTC/USD | 36.46 | 54.951 | 60.610 | +1.19% | -0.22% | 0.54x | 5.5 | 2026-12-11T01:55:24.058303+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | NEAR/USD | 2.6289 | 52.556 | 55.661 | +0.39% | -0.46% | 0.92x | 4.2 | 2026-12-11T01:55:24.058303+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | ETH/USD | 1454.59 | 52.018 | 58.035 | +0.44% | -0.13% | 0.47x | 0.1 | 2026-12-11T01:55:24.058303+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | XMR/USD | 348.12 | 50.478 | 51.528 | +1.35% | -0.25% | 1.02x | 15.5 | 2026-12-11T01:55:24.058303+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 9 | LINK/USD | 7.23455 | 49.685 | 51.797 | +0.85% | -0.28% | 0.93x | 5.5 | 2026-12-11T01:55:24.058303+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | XDG/USD | 0.04734 | 44.798 | 49.497 | +0.95% | -0.20% | 0.63x | 0.4 | 2026-12-11T01:55:24.058303+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | SUI/USD | 0.5754 | 43.044 | 54.556 | +0.91% | -0.43% | 0.07x | 1.7 | 2026-12-11T01:55:24.058303+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ADA/USD | 0.124719 | 42.228 | 39.518 | +0.35% | -0.25% | 1.40x | 7.8 | 2026-12-11T01:55:24.058303+00:00 | Not calibrated | WEAK 41/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 64.145 | 0.09894 | -0.55% | 1.59x |
| 2 | LTC/USD | 60.610 | 36.46 | -0.22% | 0.54x |
| 3 | STRK/USD | 59.873 | 0.04361 | +0.18% | 0.90x |
| 4 | XBT/USD | 59.725 | 47194.1 | -0.16% | 0.68x |
| 5 | SOL/USD | 59.217 | 58.37 | -0.21% | 1.23x |
| 6 | ETH/USD | 58.035 | 1454.59 | -0.13% | 0.47x |
| 7 | NEAR/USD | 55.661 | 2.6289 | -0.46% | 0.92x |
| 8 | SUI/USD | 54.556 | 0.5754 | -0.43% | 0.07x |
| 9 | LINK/USD | 51.797 | 7.23455 | -0.28% | 0.93x |
| 10 | XMR/USD | 51.528 | 348.12 | -0.25% | 1.02x |
| 11 | XDG/USD | 49.497 | 0.04734 | -0.20% | 0.63x |
| 12 | ADA/USD | 39.518 | 0.124719 | -0.25% | 1.40x |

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

- Persisted scans: 3744; predictions: 35190; observations: 2266790.
- Matured sampled outcomes across 1/6/24/48h: 100086; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 657 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48693262543 · **Generation:** 3744 · **Legacy run:** 48693262543
**Main quote time:** 2026-12-11T01:55:30.405112+00:00 · **Legacy report time:** 2026-12-11T01:56:18.006706+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09894 | 67.31 | -0.55% | 1.59x | MODERATE 49/100 | HIGH 67/100 | Watch |
| 2 | SOL/USD | 58.37 | 60.46 | -0.21% | 1.23x | WEAK 40/100 | HIGH 68/100 | Watch |
| 3 | STRK/USD | 0.04361 | 59.76 | +0.18% | 0.90x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 4 | XBT/USD | 47194.1 | 55.68 | -0.16% | 0.68x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | LTC/USD | 36.46 | 54.95 | -0.22% | 0.54x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | NEAR/USD | 2.6289 | 52.56 | -0.46% | 0.92x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 7 | ETH/USD | 1454.59 | 52.02 | -0.13% | 0.47x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | XMR/USD | 348.12 | 50.48 | -0.25% | 1.02x | WEAK 30/100 | VERY_HIGH 74/100 | Do nothing |
| 9 | LINK/USD | 7.23455 | 49.68 | -0.28% | 0.93x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 10 | XDG/USD | 0.04734 | 44.80 | -0.20% | 0.63x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | SUI/USD | 0.5754 | 43.04 | -0.43% | 0.07x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ADA/USD | 0.124719 | 42.23 | -0.25% | 1.40x | WEAK 41/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD | 0.05241 | 64.58 | +1.69% | 1.50x | 6690 | STRONG 72/100 | HIGH 66/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
