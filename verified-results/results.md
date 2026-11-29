# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T04:38:02.224376+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46225407809
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** bcda83b08a98b92c874a8982a948e522a61b8344 (atomic ledger/results publication)
**Ledger generation:** 2252 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05705 | 109.481 | 93.865 | +8.34% | +0.12% | 5.24x | 12.3 | 2026-11-29T04:37:57.850265+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Watch | WATCH |
| 2 | FUN/USD | 0.0105 | 70.764 | 53.372 | +3.86% | +0.48% | 2.54x | 9.5 | 2026-11-29T04:37:57.850265+00:00 | Not calibrated | STRONG 90/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 721.1 | 66.833 | 55.503 | +0.26% | -0.20% | 2.23x | 2.6 | 2026-11-29T04:37:57.850265+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LINK/USD | 9.1314 | 54.070 | 47.762 | +1.01% | +0.24% | 1.51x | 2.6 | 2026-11-29T04:37:57.850265+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TIA/USD | 0.3332 | 38.490 | 44.141 | +2.24% | +0.24% | 0.31x | 6.0 | 2026-11-29T04:37:57.850265+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | DRV/USD | 0.34767 | 34.617 | 34.409 | +0.52% | +0.15% | 0.95x | 4.6 | 2026-11-29T04:37:57.850265+00:00 | Not calibrated | WEAK 37/100 | HIGH 67/100 | Watch | WATCH |
| 7 | TEL/USD | 0.002316 | 34.519 | 21.236 | +0.74% | +0.22% | 2.22x | 30.3 | 2026-11-29T04:37:57.850265+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.002551 | 30.705 | 33.289 | +0.47% | -0.20% | 0.84x | 3.9 | 2026-11-29T04:37:57.850265+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 93.865 | 0.05705 | +0.12% | 5.24x |
| 2 | ZEC/USD | 55.503 | 721.1 | -0.20% | 2.23x |
| 3 | FUN/USD | 53.372 | 0.0105 | +0.48% | 2.54x |
| 4 | LINK/USD | 47.762 | 9.1314 | +0.24% | 1.51x |
| 5 | TIA/USD | 44.141 | 0.3332 | +0.24% | 0.31x |
| 6 | DRV/USD | 34.409 | 0.34767 | +0.15% | 0.95x |
| 7 | PUMP/USD | 33.289 | 0.002551 | -0.20% | 0.84x |
| 8 | TEL/USD | 21.236 | 0.002316 | +0.22% | 2.22x |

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

- Persisted scans: 2252; predictions: 19795; observations: 1363884.
- Matured sampled outcomes across 1/6/24/48h: 49262; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46225407809 · **Generation:** 2252 · **Legacy run:** 46225407809
**Main quote time:** 2026-11-29T04:38:02.224376+00:00 · **Legacy report time:** 2026-11-29T04:38:50.737648+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05705 | 109.48 | +0.12% | 5.24x | STRONG 100/100 | HIGH 61/100 | Watch |
| 2 | FUN/USD ⭐ | 0.0105 | 70.76 | +0.48% | 2.54x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | ZEC/USD | 721.1 | 66.83 | -0.20% | 2.23x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 4 | LINK/USD ⭐ | 9.1314 | 54.07 | +0.24% | 1.51x | STRONG 82/100 | HIGH 55/100 | Consider small entry |
| 5 | TIA/USD | 0.3332 | 38.49 | +0.24% | 0.31x | MODERATE 49/100 | VERY_HIGH 82/100 | Watch |
| 6 | DRV/USD | 0.34767 | 34.62 | +0.15% | 0.95x | WEAK 37/100 | HIGH 67/100 | Watch |
| 7 | TEL/USD ⭐ | 0.002316 | 34.52 | +0.22% | 2.22x | STRONG 72/100 | VERY_HIGH 79/100 | Watch |
| 8 | PUMP/USD | 0.002551 | 30.70 | -0.20% | 0.84x | WEAK 20/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05721 | 93.37 | +0.12% | 5.24x | 21155 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | FUN/USD ⭐ | 0.0105 | 76.56 | +0.48% | 2.54x | 3505 | STRONG 98/100 | VERY_HIGH 73/100 | Watch |
| 3 | LINK/USD ⭐ | 9.13721 | 52.13 | +0.24% | 1.51x | 4297 | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 4 | TEL/USD ⭐ | 0.002316 | 36.92 | +0.22% | 2.22x | 2614 | STRONG 73/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** NIGHT/USD, FUN/USD, LINK/USD, TEL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
