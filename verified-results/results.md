# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T07:19:02.665748+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47287619847
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** aeddd33138b412a6fd9532fa55ec1c5e941cd62a (atomic ledger/results publication)
**Ledger generation:** 2967 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09725 | 67.661 | 73.256 | +3.49% | -1.97% | 1.43x | 12.4 | 2026-12-04T07:18:55.213580+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 2 | STABLE/USD | 0.0232 | 52.795 | 59.636 | +7.16% | -3.55% | 2.09x | 34.5 | 2026-12-04T07:18:55.213580+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 3 | TRUMP/USD | 0.8284 | 41.013 | 47.796 | +1.21% | -0.59% | 0.62x | 6.0 | 2026-12-04T07:18:55.213580+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | WIF/USD | 0.1381 | 36.946 | 41.100 | +2.30% | -0.72% | 0.94x | 14.5 | 2026-12-04T07:18:55.213580+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 5 | TRIA/USD | 0.002552 | 32.406 | 21.118 | +1.71% | -0.74% | 5.20x | 43.2 | 2026-12-04T07:18:55.213580+00:00 | Not calibrated | WEAK 31/100 | EXTREME 95/100 | Do nothing | WATCH |
| 6 | SPX/USD | 0.2672 | 26.462 | 28.665 | +0.45% | -0.41% | 0.99x | 18.7 | 2026-12-04T07:18:55.213580+00:00 | Not calibrated | WEAK 13/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 7 | SPACE/USD | 0.006135 | 17.360 | 24.139 | +0.33% | -1.15% | 0.90x | 19.5 | 2026-12-04T07:18:55.213580+00:00 | Not calibrated | WEAK 9/100 | EXTREME 90/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 73.256 | 0.09725 | -1.97% | 1.43x |
| 2 | STABLE/USD | 59.636 | 0.0232 | -3.55% | 2.09x |
| 3 | TRUMP/USD | 47.796 | 0.8284 | -0.59% | 0.62x |
| 4 | WIF/USD | 41.100 | 0.1381 | -0.72% | 0.94x |
| 5 | SPX/USD | 28.665 | 0.2672 | -0.41% | 0.99x |
| 6 | SPACE/USD | 24.139 | 0.006135 | -1.15% | 0.90x |
| 7 | TRIA/USD | 21.118 | 0.002552 | -0.74% | 5.20x |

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

- Persisted scans: 2967; predictions: 27113; observations: 1799864.
- Matured sampled outcomes across 1/6/24/48h: 74632; gap abstentions: 29574. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47287619847 · **Generation:** 2967 · **Legacy run:** 47287619847
**Main quote time:** 2026-12-04T07:19:02.665748+00:00 · **Legacy report time:** 2026-12-04T07:19:43.454751+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09725 | 67.66 | -1.97% | 1.43x | MODERATE 49/100 | VERY_HIGH 71/100 | Do nothing |
| 2 | STABLE/USD | 0.0232 | 52.79 | -3.55% | 2.09x | MODERATE 46/100 | VERY_HIGH 82/100 | Do nothing |
| 3 | TRUMP/USD | 0.8284 | 41.01 | -0.59% | 0.62x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | WIF/USD | 0.1381 | 36.95 | -0.72% | 0.94x | WEAK 18/100 | VERY_HIGH 79/100 | Do nothing |
| 5 | TRIA/USD | 0.002552 | 32.41 | -0.74% | 5.20x | WEAK 31/100 | EXTREME 95/100 | Do nothing |
| 6 | SPX/USD | 0.2672 | 26.46 | -0.41% | 0.99x | WEAK 13/100 | VERY_HIGH 79/100 | Do nothing |
| 7 | SPACE/USD | 0.006135 | 17.36 | -1.15% | 0.90x | WEAK 9/100 | EXTREME 90/100 | Do nothing |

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
