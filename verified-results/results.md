# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T13:17:16.026145+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50808683226
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 19aaa3059b6a5fe69a3ebccefe13d95979223c5b (atomic ledger/results publication)
**Ledger generation:** 4885 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENSO/USD | 0.3467 | 60.710 | 58.576 | +11.16% | -0.63% | 1.53x | 34.7 | 2026-12-21T13:17:13.106220+00:00 | Not calibrated | WEAK 40/100 | EXTREME 85/100 | Do nothing | WATCH |
| 2 | AUD/USD | 0.6481 | 53.208 | 38.560 | +0.27% | -0.04% | 2.48x | 1.1 | 2026-12-21T13:17:13.106220+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PROS/USD | 0.6802 | 42.396 | 30.814 | +1.92% | -0.68% | 3.00x | 29.5 | 2026-12-21T13:17:13.106220+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 3.8239 | 28.452 | 35.990 | +1.49% | +0.02% | 0.24x | 15.5 | 2026-12-21T13:17:13.106220+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 5 | DRIFT/USD | 0.005972 | 28.079 | 33.627 | +1.20% | +0.02% | 0.44x | 11.7 | 2026-12-21T13:17:13.106220+00:00 | Not calibrated | WEAK 29/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENSO/USD | 58.576 | 0.3467 | -0.63% | 1.53x |
| 2 | AUD/USD | 38.560 | 0.6481 | -0.04% | 2.48x |
| 3 | PIEVERSE/USD | 35.990 | 3.8239 | +0.02% | 0.24x |
| 4 | DRIFT/USD | 33.627 | 0.005972 | +0.02% | 0.44x |
| 5 | PROS/USD | 30.814 | 0.6802 | -0.68% | 3.00x |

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

- Persisted scans: 4885; predictions: 47827; observations: 2951660.
- Matured sampled outcomes across 1/6/24/48h: 141006; gap abstentions: 47431. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50808683226 · **Generation:** 4885 · **Legacy run:** 50808683226
**Main quote time:** 2026-12-21T13:17:16.026145+00:00 · **Legacy report time:** 2026-12-21T13:17:49.713524+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENSO/USD | 0.3467 | 60.71 | -0.63% | 1.53x | WEAK 40/100 | EXTREME 85/100 | Do nothing |
| 2 | AUD/USD | 0.6481 | 53.21 | -0.04% | 2.48x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 3 | PROS/USD | 0.6802 | 42.40 | -0.68% | 3.00x | WEAK 41/100 | VERY_HIGH 78/100 | Watch |
| 4 | PIEVERSE/USD | 3.8239 | 28.45 | +0.02% | 0.24x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |
| 5 | DRIFT/USD | 0.005972 | 28.08 | +0.02% | 0.44x | WEAK 29/100 | EXTREME 88/100 | Do nothing |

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
