# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T06:06:40.205979+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52065945384
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ebb2f471d50d23852cd6adc9e2144153446fec45 (atomic ledger/results publication)
**Ledger generation:** 5545 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06331 | 64.425 | 56.340 | +3.77% | -1.38% | 7.53x | 12.7 | 2026-12-27T06:06:36.724516+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 2 | ZEC/USD | 807 | 51.633 | 56.688 | +0.42% | -0.31% | 0.65x | 2.5 | 2026-12-27T06:06:36.724516+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | PIEVERSE/USD | 4.5496 | 50.452 | 51.440 | +3.77% | -0.02% | 0.91x | 15.4 | 2026-12-27T06:06:36.724516+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 4 | NIGHT/USD | 0.0389 | 45.674 | 47.827 | +1.46% | -0.64% | 1.10x | 2.6 | 2026-12-27T06:06:36.724516+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | ALGO/USD | 0.10727 | 40.502 | 44.086 | +1.05% | -0.07% | 0.67x | 7.5 | 2026-12-27T06:06:36.724516+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | RIVER/USD | 1.2422 | 39.321 | 46.004 | +2.66% | -0.05% | 0.36x | 9.7 | 2026-12-27T06:06:36.724516+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 56.688 | 807 | -0.31% | 0.65x |
| 2 | STRK/USD | 56.340 | 0.06331 | -1.38% | 7.53x |
| 3 | PIEVERSE/USD | 51.440 | 4.5496 | -0.02% | 0.91x |
| 4 | NIGHT/USD | 47.827 | 0.0389 | -0.64% | 1.10x |
| 5 | RIVER/USD | 46.004 | 1.2422 | -0.05% | 0.36x |
| 6 | ALGO/USD | 44.086 | 0.10727 | -0.07% | 0.67x |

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

- Persisted scans: 5545; predictions: 53426; observations: 3348476.
- Matured sampled outcomes across 1/6/24/48h: 162054; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52065945384 · **Generation:** 5545 · **Legacy run:** 52065945384
**Main quote time:** 2026-12-27T06:06:40.205979+00:00 · **Legacy report time:** 2026-12-27T06:07:08.337273+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.06331 | 64.43 | -1.38% | 7.53x | MODERATE 57/100 | VERY_HIGH 76/100 | Do nothing |
| 2 | ZEC/USD | 807 | 51.63 | -0.31% | 0.65x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | PIEVERSE/USD | 4.5496 | 50.45 | -0.02% | 0.91x | WEAK 25/100 | VERY_HIGH 79/100 | Do nothing |
| 4 | NIGHT/USD | 0.0389 | 45.67 | -0.64% | 1.10x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 5 | ALGO/USD | 0.10727 | 40.50 | -0.07% | 0.67x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | RIVER/USD | 1.2422 | 39.32 | -0.05% | 0.36x | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing |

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
