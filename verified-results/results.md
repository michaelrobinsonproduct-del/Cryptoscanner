# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T19:10:08.921496+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51414212014
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 230326f664378e39ac6a13ab0ed9fe768be270f3 (atomic ledger/results publication)
**Ledger generation:** 5184 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 30.749 | 74.932 | 76.552 | +4.02% | -0.32% | 1.00x | 8.8 | 2026-12-23T19:10:00.167436+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1282 | 68.267 | 82.668 | +5.43% | -1.91% | 0.51x | 7.8 | 2026-12-23T19:10:00.167436+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 3 | ONDO/USD | 0.1617 | 62.555 | 59.317 | +3.11% | -0.51% | 1.58x | 9.3 | 2026-12-23T19:10:00.167436+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LTC/USD | 42.72 | 52.280 | 56.282 | +0.52% | -0.21% | 0.70x | 4.7 | 2026-12-23T19:10:00.167436+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | MON/USD | 0.00827 | 50.160 | 59.437 | +3.50% | -0.48% | 0.31x | 12.1 | 2026-12-23T19:10:00.167436+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | UNI/USD | 4.4108 | 45.392 | 42.965 | +0.87% | -0.47% | 1.48x | 6.3 | 2026-12-23T19:10:00.167436+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.002687 | 45.018 | 50.264 | +2.28% | +0.41% | 0.27x | 11.2 | 2026-12-23T19:10:00.167436+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | HYPE/USD | 68.72 | 43.699 | 55.578 | +0.39% | -0.88% | 0.25x | 4.4 | 2026-12-23T19:10:00.167436+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | WLD/USD | 0.2545 | 40.155 | 46.148 | +2.17% | -0.27% | 0.54x | 11.8 | 2026-12-23T19:10:00.167436+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | KAS/USD | 0.02266 | 37.997 | 40.158 | +1.66% | +0.27% | 0.65x | 13.3 | 2026-12-23T19:10:00.167436+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | PENGU/USD | 0.003246 | 32.581 | 34.051 | +0.46% | +0.03% | 0.84x | 3.1 | 2026-12-23T19:10:00.167436+00:00 | Not calibrated | WEAK 36/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENA/USD | 82.668 | 0.1282 | -1.91% | 0.51x |
| 2 | VVV/USD | 76.552 | 30.749 | -0.32% | 1.00x |
| 3 | MON/USD | 59.437 | 0.00827 | -0.48% | 0.31x |
| 4 | ONDO/USD | 59.317 | 0.1617 | -0.51% | 1.58x |
| 5 | LTC/USD | 56.282 | 42.72 | -0.21% | 0.70x |
| 6 | HYPE/USD | 55.578 | 68.72 | -0.88% | 0.25x |
| 7 | PUMP/USD | 50.264 | 0.002687 | +0.41% | 0.27x |
| 8 | WLD/USD | 46.148 | 0.2545 | -0.27% | 0.54x |
| 9 | UNI/USD | 42.965 | 4.4108 | -0.47% | 1.48x |
| 10 | KAS/USD | 40.158 | 0.02266 | +0.27% | 0.65x |
| 11 | PENGU/USD | 34.051 | 0.003246 | +0.03% | 0.84x |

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

- Persisted scans: 5184; predictions: 50082; observations: 3130836.
- Matured sampled outcomes across 1/6/24/48h: 147697; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1068 (sampled only; not a success-rate estimate).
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

**Writer:** 51414212014 · **Generation:** 5184 · **Legacy run:** 51414212014
**Main quote time:** 2026-12-23T19:10:08.921496+00:00 · **Legacy report time:** 2026-12-23T19:11:09.104024+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 30.749 | 74.93 | -0.32% | 1.00x | WEAK 42/100 | HIGH 68/100 | Watch |
| 2 | ENA/USD | 0.1282 | 68.27 | -1.91% | 0.51x | WEAK 39/100 | VERY_HIGH 80/100 | Do nothing |
| 3 | ONDO/USD | 0.1617 | 62.55 | -0.51% | 1.58x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 4 | LTC/USD | 42.72 | 52.28 | -0.21% | 0.70x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | MON/USD | 0.00827 | 50.16 | -0.48% | 0.31x | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | UNI/USD | 4.4108 | 45.39 | -0.47% | 1.48x | WEAK 43/100 | HIGH 61/100 | Watch |
| 7 | PUMP/USD | 0.002687 | 45.02 | +0.41% | 0.27x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 8 | HYPE/USD | 68.72 | 43.70 | -0.88% | 0.25x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | WLD/USD | 0.2545 | 40.15 | -0.27% | 0.54x | WEAK 20/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | KAS/USD | 0.02266 | 38.00 | +0.27% | 0.65x | WEAK 44/100 | VERY_HIGH 81/100 | Watch |
| 11 | PENGU/USD | 0.003246 | 32.58 | +0.03% | 0.84x | WEAK 36/100 | HIGH 67/100 | Watch |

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
