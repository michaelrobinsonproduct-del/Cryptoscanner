# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T19:10:19.430072+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48623786518
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f6cb481bc097172a109c703ff8dd0c31a90df505 (atomic ledger/results publication)
**Ledger generation:** 3710 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 591; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GRASS/USD | 0.3022 | 81.213 | 71.745 | +6.71% | +1.99% | 0.95x | 16.5 | 2026-12-10T19:10:10.971100+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | CAP/USD | 0.099312 | 75.177 | 72.930 | +6.63% | +0.62% | 0.92x | 28.8 | 2026-12-10T19:10:10.971100+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09675 | 62.501 | 61.209 | +2.85% | -0.81% | 1.53x | 10.3 | 2026-12-10T19:10:10.971100+00:00 | Not calibrated | MODERATE 46/100 | HIGH 67/100 | Watch | WATCH |
| 4 | XPL/USD | 0.02568 | 62.195 | 59.906 | +4.52% | +0.63% | 0.92x | 11.7 | 2026-12-10T19:10:10.971100+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | AAVE/USD | 93 | 55.344 | 43.172 | +0.37% | -0.01% | 2.22x | 5.4 | 2026-12-10T19:10:10.971100+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 6 | MORPHO/USD | 1.30875 | 54.338 | 40.850 | +2.04% | -0.30% | 4.29x | 9.8 | 2026-12-10T19:10:10.971100+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | FET/USD | 0.0891 | 50.472 | 54.611 | +2.53% | -0.34% | 0.75x | 11.2 | 2026-12-10T19:10:10.971100+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 8 | STRK/USD | 0.04374 | 47.505 | 48.527 | +1.53% | -1.95% | 1.87x | 9.2 | 2026-12-10T19:10:10.971100+00:00 | Not calibrated | WEAK 44/100 | HIGH 65/100 | Do nothing | WATCH |
| 9 | JTO/USD | 0.15836 | 44.586 | 46.319 | +3.10% | -0.65% | 1.15x | 12.6 | 2026-12-10T19:10:10.971100+00:00 | Not calibrated | WEAK 27/100 | EXTREME 86/100 | Do nothing | WATCH |
| 10 | AKE/USD | 0.00056252 | 39.318 | 36.795 | +3.18% | +1.95% | 0.28x | 33.7 | 2026-12-10T19:10:10.971100+00:00 | Not calibrated | WEAK 40/100 | EXTREME 94/100 | Do nothing | WATCH |
| 11 | DGAI/USD | 0.7689 | 32.580 | 31.847 | +0.57% | +0.37% | 0.89x | 32.7 | 2026-12-10T19:10:10.971100+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 12 | PEARL/USD | 1.4622 | 28.467 | 31.184 | +1.64% | +0.12% | 0.67x | 26.1 | 2026-12-10T19:10:10.971100+00:00 | Not calibrated | WEAK 24/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 72.930 | 0.099312 | +0.62% | 0.92x |
| 2 | GRASS/USD | 71.745 | 0.3022 | +1.99% | 0.95x |
| 3 | ALGO/USD | 61.209 | 0.09675 | -0.81% | 1.53x |
| 4 | XPL/USD | 59.906 | 0.02568 | +0.63% | 0.92x |
| 5 | FET/USD | 54.611 | 0.0891 | -0.34% | 0.75x |
| 6 | STRK/USD | 48.527 | 0.04374 | -1.95% | 1.87x |
| 7 | JTO/USD | 46.319 | 0.15836 | -0.65% | 1.15x |
| 8 | AAVE/USD | 43.172 | 93 | -0.01% | 2.22x |
| 9 | MORPHO/USD | 40.850 | 1.30875 | -0.30% | 4.29x |
| 10 | AKE/USD | 36.795 | 0.00056252 | +1.95% | 0.28x |
| 11 | DGAI/USD | 31.847 | 0.7689 | +0.37% | 0.89x |
| 12 | PEARL/USD | 31.184 | 1.4622 | +0.12% | 0.67x |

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

- Persisted scans: 3710; predictions: 34905; observations: 2246582.
- Matured sampled outcomes across 1/6/24/48h: 98502; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 652 (sampled only; not a success-rate estimate).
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

**Writer:** 48623786518 · **Generation:** 3710 · **Legacy run:** 48623786518
**Main quote time:** 2026-12-10T19:10:19.430072+00:00 · **Legacy report time:** 2026-12-10T19:11:00.492892+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD | 0.3022 | 81.21 | +1.99% | 0.95x | MODERATE 66/100 | VERY_HIGH 73/100 | Watch |
| 2 | CAP/USD | 0.099312 | 75.18 | +0.62% | 0.92x | MODERATE 58/100 | VERY_HIGH 74/100 | Watch |
| 3 | ALGO/USD | 0.09675 | 62.50 | -0.81% | 1.53x | MODERATE 46/100 | HIGH 67/100 | Watch |
| 4 | XPL/USD | 0.02568 | 62.20 | +0.63% | 0.92x | MODERATE 56/100 | VERY_HIGH 73/100 | Watch |
| 5 | AAVE/USD | 93 | 55.34 | -0.01% | 2.22x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 6 | MORPHO/USD | 1.30875 | 54.34 | -0.30% | 4.29x | MODERATE 57/100 | VERY_HIGH 73/100 | Watch |
| 7 | FET/USD | 0.0891 | 50.47 | -0.34% | 0.75x | WEAK 25/100 | VERY_HIGH 74/100 | Do nothing |
| 8 | STRK/USD | 0.04374 | 47.51 | -1.95% | 1.87x | WEAK 44/100 | HIGH 65/100 | Do nothing |
| 9 | JTO/USD | 0.15836 | 44.59 | -0.65% | 1.15x | WEAK 27/100 | EXTREME 86/100 | Do nothing |
| 10 | AKE/USD | 0.00056252 | 39.32 | +1.95% | 0.28x | WEAK 40/100 | EXTREME 94/100 | Do nothing |
| 11 | DGAI/USD | 0.7689 | 32.58 | +0.37% | 0.89x | WEAK 36/100 | VERY_HIGH 74/100 | Watch |
| 12 | PEARL/USD | 1.4622 | 28.47 | +0.12% | 0.67x | WEAK 24/100 | EXTREME 87/100 | Do nothing |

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
