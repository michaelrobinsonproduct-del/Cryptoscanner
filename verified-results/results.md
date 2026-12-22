# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T17:13:31.491390+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51119049794
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 025ba04c1de0fbcd8def4e9a50445d6e1315437a (atomic ledger/results publication)
**Ledger generation:** 5045 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 592; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.08545 | 95.947 | 86.073 | +6.47% | +0.70% | 1.64x | 2.3 | 2026-12-22T17:13:25.156742+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.10384 | 89.427 | 94.227 | +7.73% | -0.40% | 0.72x | 11.5 | 2026-12-22T17:13:25.156742+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.72633 | 58.201 | 61.363 | +3.10% | -0.28% | 0.82x | 7.3 | 2026-12-22T17:13:25.156742+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | XBT/USD | 45123.2 | 52.717 | 56.940 | +0.28% | -0.48% | 0.82x | 0.0 | 2026-12-22T17:13:25.156742+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | TRX/USD | 0.278247 | 45.495 | 49.336 | +0.29% | +0.12% | 0.56x | 0.0 | 2026-12-22T17:13:25.156742+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | CAP/USD | 0.097604 | 44.960 | 45.482 | +2.19% | -0.10% | 1.00x | 6.2 | 2026-12-22T17:13:25.156742+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 7 | PEARL/USD | 1.4504 | 41.419 | 51.022 | +2.21% | -0.48% | 0.28x | 0.7 | 2026-12-22T17:13:25.156742+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 8 | ATOM/USD | 0.9075 | 39.807 | 33.212 | +0.87% | -0.19% | 1.75x | 8.8 | 2026-12-22T17:13:25.156742+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | DCR/USD | 7.477 | 39.772 | 43.226 | +2.42% | -0.12% | 0.71x | 9.4 | 2026-12-22T17:13:25.156742+00:00 | Not calibrated | WEAK 25/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | W/USD | 0.006174 | 37.804 | 27.247 | +0.85% | -0.68% | 2.39x | 19.5 | 2026-12-22T17:13:25.156742+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 11 | STRK/USD | 0.04916 | 31.728 | 37.137 | +0.97% | -1.09% | 1.00x | 14.2 | 2026-12-22T17:13:25.156742+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 78/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.227 | 0.10384 | -0.40% | 0.72x |
| 2 | CC/USD | 86.073 | 0.08545 | +0.70% | 1.64x |
| 3 | DGAI/USD | 61.363 | 0.72633 | -0.28% | 0.82x |
| 4 | XBT/USD | 56.940 | 45123.2 | -0.48% | 0.82x |
| 5 | PEARL/USD | 51.022 | 1.4504 | -0.48% | 0.28x |
| 6 | TRX/USD | 49.336 | 0.278247 | +0.12% | 0.56x |
| 7 | CAP/USD | 45.482 | 0.097604 | -0.10% | 1.00x |
| 8 | DCR/USD | 43.226 | 7.477 | -0.12% | 0.71x |
| 9 | STRK/USD | 37.137 | 0.04916 | -1.09% | 1.00x |
| 10 | ATOM/USD | 33.212 | 0.9075 | -0.19% | 1.75x |
| 11 | W/USD | 27.247 | 0.006174 | -0.68% | 2.39x |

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

- Persisted scans: 5045; predictions: 49182; observations: 3047534.
- Matured sampled outcomes across 1/6/24/48h: 143773; gap abstentions: 49078. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1002 (sampled only; not a success-rate estimate).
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

**Writer:** 51119049794 · **Generation:** 5045 · **Legacy run:** 51119049794
**Main quote time:** 2026-12-22T17:13:31.491390+00:00 · **Legacy report time:** 2026-12-22T17:14:09.421762+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08545 | 95.95 | +0.70% | 1.64x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD | 0.10384 | 89.43 | -0.40% | 0.72x | MODERATE 45/100 | VERY_HIGH 82/100 | Watch |
| 3 | DGAI/USD | 0.72633 | 58.20 | -0.28% | 0.82x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 4 | XBT/USD | 45123.2 | 52.72 | -0.48% | 0.82x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 5 | TRX/USD | 0.278247 | 45.50 | +0.12% | 0.56x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 6 | CAP/USD | 0.097604 | 44.96 | -0.10% | 1.00x | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing |
| 7 | PEARL/USD | 1.4504 | 41.42 | -0.48% | 0.28x | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing |
| 8 | ATOM/USD | 0.9075 | 39.81 | -0.19% | 1.75x | WEAK 40/100 | VERY_HIGH 73/100 | Watch |
| 9 | DCR/USD | 7.477 | 39.77 | -0.12% | 0.71x | WEAK 25/100 | EXTREME 88/100 | Do nothing |
| 10 | W/USD | 0.006174 | 37.80 | -0.68% | 2.39x | WEAK 44/100 | VERY_HIGH 79/100 | Watch |
| 11 | STRK/USD | 0.04916 | 31.73 | -1.09% | 1.00x | WEAK 21/100 | VERY_HIGH 78/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08553 | 90.00 | +0.70% | 1.64x | 8352 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
