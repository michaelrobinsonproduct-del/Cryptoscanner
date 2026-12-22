# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T05:07:28.368563+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50977604040
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ec889928b33403453f25070f2164e1dacaa12b77 (atomic ledger/results publication)
**Ledger generation:** 4973 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.15217 | 79.269 | 69.712 | +3.04% | -1.09% | 3.18x | 13.1 | 2026-12-22T05:07:21.961128+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | XBT/USD | 45551.3 | 65.751 | 63.599 | +1.23% | -0.19% | 1.31x | 0.0 | 2026-12-22T05:07:21.961128+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 3 | GRASS/USD | 0.3208 | 57.755 | 67.144 | +9.30% | -0.16% | 0.14x | 18.7 | 2026-12-22T05:07:21.961128+00:00 | Not calibrated | WEAK 29/100 | EXTREME 94/100 | Do nothing | WATCH |
| 4 | LTC/USD | 41.84 | 56.285 | 54.209 | +0.43% | -0.33% | 1.37x | 2.4 | 2026-12-22T05:07:21.961128+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 5 | CC/USD | 0.08236 | 49.270 | 50.917 | +2.62% | +0.77% | 0.45x | 6.1 | 2026-12-22T05:07:21.961128+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | TAO/USD | 167.269 | 47.489 | 48.814 | +0.30% | -0.35% | 1.04x | 4.3 | 2026-12-22T05:07:21.961128+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | DCR/USD | 7.419 | 44.373 | 40.389 | +1.63% | -0.50% | 1.65x | 5.4 | 2026-12-22T05:07:21.961128+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |
| 8 | XLM/USD | 0.112076 | 39.488 | 49.284 | +0.61% | -0.13% | 0.09x | 5.9 | 2026-12-22T05:07:21.961128+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XDG/USD | 0.0478359 | 39.331 | 40.785 | +0.30% | -0.50% | 1.10x | 3.6 | 2026-12-22T05:07:21.961128+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | WLD/USD | 0.2405 | 28.562 | 37.550 | +0.59% | -0.33% | 0.27x | 4.2 | 2026-12-22T05:07:21.961128+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 69.712 | 0.15217 | -1.09% | 3.18x |
| 2 | GRASS/USD | 67.144 | 0.3208 | -0.16% | 0.14x |
| 3 | XBT/USD | 63.599 | 45551.3 | -0.19% | 1.31x |
| 4 | LTC/USD | 54.209 | 41.84 | -0.33% | 1.37x |
| 5 | CC/USD | 50.917 | 0.08236 | +0.77% | 0.45x |
| 6 | XLM/USD | 49.284 | 0.112076 | -0.13% | 0.09x |
| 7 | TAO/USD | 48.814 | 167.269 | -0.35% | 1.04x |
| 8 | XDG/USD | 40.785 | 0.0478359 | -0.50% | 1.10x |
| 9 | DCR/USD | 40.389 | 7.419 | -0.50% | 1.65x |
| 10 | WLD/USD | 37.550 | 0.2405 | -0.33% | 0.27x |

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

- Persisted scans: 4973; predictions: 48384; observations: 3004807.
- Matured sampled outcomes across 1/6/24/48h: 142027; gap abstentions: 48620. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 995 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50977604040 · **Generation:** 4973 · **Legacy run:** 50977604040
**Main quote time:** 2026-12-22T05:07:28.368563+00:00 · **Legacy report time:** 2026-12-22T05:08:08.413450+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD | 0.15217 | 79.27 | -1.09% | 3.18x | MODERATE 65/100 | VERY_HIGH 71/100 | Watch |
| 2 | XBT/USD | 45551.3 | 65.75 | -0.19% | 1.31x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 3 | GRASS/USD | 0.3208 | 57.75 | -0.16% | 0.14x | WEAK 29/100 | EXTREME 94/100 | Do nothing |
| 4 | LTC/USD | 41.84 | 56.28 | -0.33% | 1.37x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 5 | CC/USD | 0.08236 | 49.27 | +0.77% | 0.45x | MODERATE 55/100 | VERY_HIGH 75/100 | Watch |
| 6 | TAO/USD | 167.269 | 47.49 | -0.35% | 1.04x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 7 | DCR/USD | 7.419 | 44.37 | -0.50% | 1.65x | WEAK 42/100 | HIGH 66/100 | Watch |
| 8 | XLM/USD | 0.112076 | 39.49 | -0.13% | 0.09x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XDG/USD | 0.0478359 | 39.33 | -0.50% | 1.10x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 10 | WLD/USD | 0.2405 | 28.56 | -0.33% | 0.27x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD | 1.4499 | 53.88 | +0.61% | 1.24x | 4955 | MODERATE 52/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
