# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T15:29:20.865783+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48579930168
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 80feb2b4b3c63bccd414354972191e78bf899fb2 (atomic ledger/results publication)
**Ledger generation:** 3693 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 586; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.666 | 82.518 | 75.307 | +3.26% | -0.01% | 1.73x | 5.1 | 2026-12-10T15:29:15.337671+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ANTS/USD | 0.322 | 80.393 | 68.676 | +5.61% | +0.65% | 1.85x | 3.1 | 2026-12-10T15:29:15.337671+00:00 | Not calibrated | STRONG 85/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | FET/USD | 0.0906 | 73.982 | 67.789 | +4.26% | -1.73% | 2.49x | 11.0 | 2026-12-10T15:29:15.337671+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 4 | CAP/USD | 0.100974 | 66.125 | 72.283 | +8.42% | +0.19% | 0.29x | 37.8 | 2026-12-10T15:29:15.337671+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | AAVE/USD | 93.1 | 52.317 | 46.866 | +0.47% | -0.25% | 1.67x | 7.5 | 2026-12-10T15:29:15.337671+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 6 | WIF/USD | 0.119 | 50.764 | 42.733 | +2.85% | +0.51% | 1.55x | 16.8 | 2026-12-10T15:29:15.337671+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.4507 | 39.273 | 33.221 | +0.84% | +0.10% | 1.55x | 10.4 | 2026-12-10T15:29:15.337671+00:00 | Not calibrated | MODERATE 50/100 | HIGH 66/100 | Watch | WATCH |
| 8 | ICP/USD | 1.59 | 35.874 | 30.921 | +0.32% | +0.25% | 1.37x | 12.6 | 2026-12-10T15:29:15.337671+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 9 | ZBCN/USD | 0.001357 | 29.992 | 31.475 | +2.18% | -0.07% | 0.89x | 29.5 | 2026-12-10T15:29:15.337671+00:00 | Not calibrated | WEAK 10/100 | EXTREME 92/100 | Do nothing | WATCH |
| 10 | LIGHTER/USD | 2.014 | 28.929 | 33.333 | +1.82% | +0.25% | 0.44x | 24.9 | 2026-12-10T15:29:15.337671+00:00 | Not calibrated | WEAK 34/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | MORPHO/USD | 1.28725 | 24.022 | 28.239 | +0.36% | -0.19% | 0.67x | 12.0 | 2026-12-10T15:29:15.337671+00:00 | Not calibrated | WEAK 12/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | TIA/USD | 0.2487 | 23.572 | 29.203 | +0.28% | -0.12% | 0.50x | 8.0 | 2026-12-10T15:29:15.337671+00:00 | Not calibrated | WEAK 17/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 75.307 | 25.666 | -0.01% | 1.73x |
| 2 | CAP/USD | 72.283 | 0.100974 | +0.19% | 0.29x |
| 3 | ANTS/USD | 68.676 | 0.322 | +0.65% | 1.85x |
| 4 | FET/USD | 67.789 | 0.0906 | -1.73% | 2.49x |
| 5 | AAVE/USD | 46.866 | 93.1 | -0.25% | 1.67x |
| 6 | WIF/USD | 42.733 | 0.119 | +0.51% | 1.55x |
| 7 | LIGHTER/USD | 33.333 | 2.014 | +0.25% | 0.44x |
| 8 | PEARL/USD | 33.221 | 1.4507 | +0.10% | 1.55x |
| 9 | ZBCN/USD | 31.475 | 0.001357 | -0.07% | 0.89x |
| 10 | ICP/USD | 30.921 | 1.59 | +0.25% | 1.37x |
| 11 | TIA/USD | 29.203 | 0.2487 | -0.12% | 0.50x |
| 12 | MORPHO/USD | 28.239 | 1.28725 | -0.19% | 0.67x |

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

- Persisted scans: 3693; predictions: 34702; observations: 2236576.
- Matured sampled outcomes across 1/6/24/48h: 97858; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48579930168 · **Generation:** 3693 · **Legacy run:** 48579930168
**Main quote time:** 2026-12-10T15:29:20.865783+00:00 · **Legacy report time:** 2026-12-10T15:29:58.818163+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 25.666 | 82.52 | -0.01% | 1.73x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 2 | ANTS/USD ⭐ | 0.322 | 80.39 | +0.65% | 1.85x | STRONG 95/100 | HIGH 67/100 | Consider small entry |
| 3 | FET/USD | 0.0906 | 73.98 | -1.73% | 2.49x | MODERATE 62/100 | VERY_HIGH 71/100 | Do nothing |
| 4 | CAP/USD | 0.100974 | 66.12 | +0.19% | 0.29x | WEAK 38/100 | VERY_HIGH 82/100 | Watch |
| 5 | AAVE/USD | 93.1 | 52.32 | -0.25% | 1.67x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 6 | WIF/USD ⭐ | 0.119 | 50.76 | +0.51% | 1.55x | STRONG 75/100 | VERY_HIGH 73/100 | Watch |
| 7 | PEARL/USD ⭐ | 1.4507 | 39.27 | +0.10% | 1.55x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 8 | ICP/USD | 1.59 | 35.87 | +0.25% | 1.37x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 9 | ZBCN/USD | 0.001357 | 29.99 | -0.07% | 0.89x | WEAK 10/100 | EXTREME 92/100 | Do nothing |
| 10 | LIGHTER/USD | 2.014 | 28.93 | +0.25% | 0.44x | WEAK 34/100 | EXTREME 87/100 | Do nothing |
| 11 | MORPHO/USD | 1.28725 | 24.02 | -0.19% | 0.67x | WEAK 12/100 | EXTREME 87/100 | Do nothing |
| 12 | TIA/USD | 0.2487 | 23.57 | -0.12% | 0.50x | WEAK 17/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD | 0.05406 | 81.80 | +4.64% | 1.68x | 5759 | STRONG 71/100 | EXTREME 92/100 | Do nothing |
| 2 | ANTS/USD ⭐ | 0.322 | 78.59 | +0.65% | 1.85x | 1906 | STRONG 94/100 | HIGH 67/100 | Consider small entry |
| 3 | WIF/USD ⭐ | 0.1192 | 51.15 | +0.51% | 1.55x | 1251 | STRONG 71/100 | VERY_HIGH 79/100 | Watch |
| 4 | PEARL/USD ⭐ | 1.4507 | 41.47 | +0.10% | 1.55x | 3966 | MODERATE 66/100 | HIGH 60/100 | Watch |

**Same-run overlap:** ANTS/USD, WIF/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
