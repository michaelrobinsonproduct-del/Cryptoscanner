# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T02:28:21.942036+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46215651508
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 139b2be8b7ba0c919ba2036db2d78a2d297c345f (atomic ledger/results publication)
**Ledger generation:** 2239 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 726.31 | 77.699 | 60.031 | +0.98% | +0.53% | 18.27x | 3.7 | 2026-11-29T02:28:14.152065+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.05476 | 75.593 | 80.175 | +3.99% | +0.22% | 0.43x | 5.5 | 2026-11-29T02:28:14.152065+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | BCH/USD | 212.78 | 54.534 | 41.590 | +0.64% | -0.30% | 2.44x | 2.8 | 2026-11-29T02:28:14.152065+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ASTER/USD | 0.49678 | 50.981 | 39.604 | +1.29% | +0.25% | 2.01x | 3.8 | 2026-11-29T02:28:14.152065+00:00 | Not calibrated | STRONG 80/100 | HIGH 60/100 | Watch | WATCH |
| 5 | SKY/USD | 0.04741 | 38.932 | 36.465 | +0.98% | -0.55% | 1.52x | 8.4 | 2026-11-29T02:28:14.152065+00:00 | Not calibrated | WEAK 39/100 | HIGH 66/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.385e-06 | 34.466 | 40.286 | +0.27% | -0.47% | 0.65x | 5.9 | 2026-11-29T02:28:14.152065+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | TRUMP/USD | 0.761 | 34.380 | 39.974 | +0.79% | -0.52% | 0.70x | 13.1 | 2026-11-29T02:28:14.152065+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | ONDO/USD | 0.28901 | 32.876 | 38.190 | +0.96% | +0.43% | 0.25x | 9.0 | 2026-11-29T02:28:14.152065+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | SYRUP/USD | 0.06662 | 29.007 | 36.315 | +1.82% | -0.24% | 0.39x | 15.0 | 2026-11-29T02:28:14.152065+00:00 | Not calibrated | WEAK 15/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 80.175 | 0.05476 | +0.22% | 0.43x |
| 2 | ZEC/USD | 60.031 | 726.31 | +0.53% | 18.27x |
| 3 | BCH/USD | 41.590 | 212.78 | -0.30% | 2.44x |
| 4 | PEPE/USD | 40.286 | 3.385e-06 | -0.47% | 0.65x |
| 5 | TRUMP/USD | 39.974 | 0.761 | -0.52% | 0.70x |
| 6 | ASTER/USD | 39.604 | 0.49678 | +0.25% | 2.01x |
| 7 | ONDO/USD | 38.190 | 0.28901 | +0.43% | 0.25x |
| 8 | SKY/USD | 36.465 | 0.04741 | -0.55% | 1.52x |
| 9 | SYRUP/USD | 36.315 | 0.06662 | -0.24% | 0.39x |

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

- Persisted scans: 2239; predictions: 19681; observations: 1355980.
- Matured sampled outcomes across 1/6/24/48h: 48746; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46215651508 · **Generation:** 2239 · **Legacy run:** 46215651508
**Main quote time:** 2026-11-29T02:28:21.942036+00:00 · **Legacy report time:** 2026-11-29T02:29:16.111904+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 726.31 | 77.70 | +0.53% | 18.27x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD | 0.05476 | 75.59 | +0.22% | 0.43x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 3 | BCH/USD | 212.78 | 54.53 | -0.30% | 2.44x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 4 | ASTER/USD ⭐ | 0.49678 | 50.98 | +0.25% | 2.01x | STRONG 90/100 | HIGH 60/100 | Consider small entry |
| 5 | SKY/USD | 0.04741 | 38.93 | -0.55% | 1.52x | WEAK 39/100 | HIGH 66/100 | Watch |
| 6 | PEPE/USD | 3.385e-06 | 34.47 | -0.47% | 0.65x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | TRUMP/USD | 0.761 | 34.38 | -0.52% | 0.70x | WEAK 17/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | ONDO/USD | 0.28901 | 32.88 | +0.43% | 0.25x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |
| 9 | SYRUP/USD | 0.06662 | 29.01 | -0.24% | 0.39x | WEAK 15/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 726.6 | 64.54 | +0.53% | 18.27x | 14991 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 2 | ASTER/USD ⭐ | 0.49678 | 47.30 | +0.25% | 2.01x | 2375 | STRONG 89/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, ASTER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
