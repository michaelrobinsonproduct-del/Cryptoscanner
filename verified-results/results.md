# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T00:39:18.406439+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46329712628
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** e5240e07e3605fdb3177797ae688e71e4f7539d4 (atomic ledger/results publication)
**Ledger generation:** 2374 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 411.17 | 60.053 | 55.175 | +0.84% | -0.04% | 1.51x | 11.4 | 2026-11-30T00:39:13.430142+00:00 | Not calibrated | MODERATE 45/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ZEC/USD | 755.4 | 56.968 | 56.531 | +0.66% | -0.27% | 1.18x | 6.2 | 2026-11-30T00:39:13.430142+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 3 | SENT/USD | 0.024566 | 55.253 | 49.200 | +2.98% | +0.95% | 1.13x | 5.7 | 2026-11-30T00:39:13.430142+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | FUN/USD | 0.0115 | 52.277 | 36.836 | +1.86% | +0.09% | 2.53x | 17.4 | 2026-11-30T00:39:13.430142+00:00 | Not calibrated | MODERATE 66/100 | HIGH 66/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.481e-06 | 42.885 | 46.260 | +0.29% | -0.46% | 0.89x | 5.8 | 2026-11-30T00:39:13.430142+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | XCN/USD | 0.00297 | 38.358 | 25.035 | +1.02% | -0.34% | 3.41x | 33.7 | 2026-11-30T00:39:13.430142+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 7 | QNT/USD | 136.56 | 36.387 | 35.651 | +0.38% | -0.04% | 1.09x | 8.8 | 2026-11-30T00:39:13.430142+00:00 | Not calibrated | WEAK 28/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 56.531 | 755.4 | -0.27% | 1.18x |
| 2 | XMR/USD | 55.175 | 411.17 | -0.04% | 1.51x |
| 3 | SENT/USD | 49.200 | 0.024566 | +0.95% | 1.13x |
| 4 | PEPE/USD | 46.260 | 3.481e-06 | -0.46% | 0.89x |
| 5 | FUN/USD | 36.836 | 0.0115 | +0.09% | 2.53x |
| 6 | QNT/USD | 35.651 | 136.56 | -0.04% | 1.09x |
| 7 | XCN/USD | 25.035 | 0.00297 | -0.34% | 3.41x |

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

- Persisted scans: 2374; predictions: 20851; observations: 1438180.
- Matured sampled outcomes across 1/6/24/48h: 53410; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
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

**Writer:** 46329712628 · **Generation:** 2374 · **Legacy run:** 46329712628
**Main quote time:** 2026-11-30T00:39:18.406439+00:00 · **Legacy report time:** 2026-11-30T00:40:21.607645+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 411.17 | 60.05 | -0.04% | 1.51x | MODERATE 55/100 | HIGH 67/100 | Watch |
| 2 | ZEC/USD | 755.4 | 56.97 | -0.27% | 1.18x | WEAK 38/100 | HIGH 68/100 | Watch |
| 3 | SENT/USD | 0.024566 | 55.25 | +0.95% | 1.13x | MODERATE 63/100 | VERY_HIGH 74/100 | Watch |
| 4 | FUN/USD ⭐ | 0.0115 | 52.28 | +0.09% | 2.53x | STRONG 76/100 | HIGH 66/100 | Watch |
| 5 | PEPE/USD | 3.481e-06 | 42.88 | -0.46% | 0.89x | WEAK 26/100 | HIGH 68/100 | Do nothing |
| 6 | XCN/USD | 0.00297 | 38.36 | -0.34% | 3.41x | WEAK 39/100 | VERY_HIGH 78/100 | Watch |
| 7 | QNT/USD | 136.56 | 36.39 | -0.04% | 1.09x | WEAK 28/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 410.8 | 49.83 | +0.31% | 1.73x | 11116 | STRONG 80/100 | HIGH 55/100 | Consider small entry |
| 2 | FUN/USD ⭐ | 0.01148 | 49.45 | +1.14% | 1.58x | 5090 | STRONG 75/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** XMR/USD, FUN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
