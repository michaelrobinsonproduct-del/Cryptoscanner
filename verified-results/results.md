# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T09:19:21.284398+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49761643234
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 52a15ebfb2442323feddc96b1d77a232deb00d44 (atomic ledger/results publication)
**Ledger generation:** 4363 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 63.4 | 81.786 | 68.095 | +2.21% | +0.41% | 2.17x | 4.7 | 2026-12-16T09:19:13.091281+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 149.9685 | 71.442 | 76.495 | +3.85% | +0.14% | 0.42x | 10.9 | 2026-12-16T09:19:13.091281+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.8134 | 71.398 | 68.951 | +7.31% | +0.83% | 0.83x | 19.7 | 2026-12-16T09:19:13.091281+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | VVV/USD | 23.899 | 65.138 | 68.186 | +3.83% | +0.71% | 0.34x | 15.5 | 2026-12-16T09:19:13.091281+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | LTC/USD | 41.33 | 63.656 | 64.991 | +1.77% | +0.12% | 0.81x | 4.8 | 2026-12-16T09:19:13.091281+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ZBCN/USD | 0.001485 | 61.218 | 65.544 | +6.53% | +0.26% | 0.43x | 27.0 | 2026-12-16T09:19:13.091281+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | DOT/USD | 0.5382 | 51.693 | 37.704 | +0.86% | -0.20% | 2.76x | 7.4 | 2026-12-16T09:19:13.091281+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 8 | TRX/USD | 0.281629 | 48.893 | 46.193 | +1.04% | -0.21% | 1.37x | 3.6 | 2026-12-16T09:19:13.091281+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XMR/USD | 352.44 | 47.501 | 50.791 | +0.90% | +0.33% | 0.51x | 21.0 | 2026-12-16T09:19:13.091281+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | BCH/USD | 178.93 | 45.485 | 31.454 | +0.32% | -0.19% | 25.66x | 9.5 | 2026-12-16T09:19:13.091281+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |
| 11 | PEARL/USD | 1.6211 | 43.373 | 44.088 | +1.02% | -0.09% | 0.97x | 0.6 | 2026-12-16T09:19:13.091281+00:00 | Not calibrated | WEAK 27/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | CC/USD | 0.07379 | 37.039 | 44.511 | +1.25% | -1.56% | 1.03x | 5.4 | 2026-12-16T09:19:13.091281+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 72/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 76.495 | 149.9685 | +0.14% | 0.42x |
| 2 | TRUMP/USD | 68.951 | 0.8134 | +0.83% | 0.83x |
| 3 | VVV/USD | 68.186 | 23.899 | +0.71% | 0.34x |
| 4 | HYPE/USD | 68.095 | 63.4 | +0.41% | 2.17x |
| 5 | ZBCN/USD | 65.544 | 0.001485 | +0.26% | 0.43x |
| 6 | LTC/USD | 64.991 | 41.33 | +0.12% | 0.81x |
| 7 | XMR/USD | 50.791 | 352.44 | +0.33% | 0.51x |
| 8 | TRX/USD | 46.193 | 0.281629 | -0.21% | 1.37x |
| 9 | CC/USD | 44.511 | 0.07379 | -1.56% | 1.03x |
| 10 | PEARL/USD | 44.088 | 1.6211 | -0.09% | 0.97x |
| 11 | DOT/USD | 37.704 | 0.5382 | -0.20% | 2.76x |
| 12 | BCH/USD | 31.454 | 178.93 | -0.19% | 25.66x |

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

- Persisted scans: 4363; predictions: 42250; observations: 2637829.
- Matured sampled outcomes across 1/6/24/48h: 124181; gap abstentions: 39596. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49761643234 · **Generation:** 4363 · **Legacy run:** 49761643234
**Main quote time:** 2026-12-16T09:19:21.284398+00:00 · **Legacy report time:** 2026-12-16T09:19:52.610860+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63.4 | 81.79 | +0.41% | 2.17x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD | 149.9685 | 71.44 | +0.14% | 0.42x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 3 | TRUMP/USD | 0.8134 | 71.40 | +0.83% | 0.83x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |
| 4 | VVV/USD | 23.899 | 65.14 | +0.71% | 0.34x | MODERATE 58/100 | VERY_HIGH 76/100 | Watch |
| 5 | LTC/USD | 41.33 | 63.66 | +0.12% | 0.81x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 6 | ZBCN/USD | 0.001485 | 61.22 | +0.26% | 0.43x | MODERATE 51/100 | EXTREME 87/100 | Do nothing |
| 7 | DOT/USD | 0.5382 | 51.69 | -0.20% | 2.76x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 8 | TRX/USD | 0.281629 | 48.89 | -0.21% | 1.37x | WEAK 44/100 | HIGH 61/100 | Watch |
| 9 | XMR/USD | 352.44 | 47.50 | +0.33% | 0.51x | WEAK 44/100 | VERY_HIGH 82/100 | Watch |
| 10 | BCH/USD | 178.93 | 45.49 | -0.19% | 25.66x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 11 | PEARL/USD | 1.6211 | 43.37 | -0.09% | 0.97x | WEAK 27/100 | HIGH 68/100 | Do nothing |
| 12 | CC/USD | 0.07379 | 37.04 | -1.56% | 1.03x | WEAK 29/100 | VERY_HIGH 72/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63.41 | 75.12 | +0.41% | 2.17x | 16462 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
