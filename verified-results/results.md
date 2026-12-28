# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T16:07:22.003860+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52331681695
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 315a171efcfbefe118627357fd2f3d25c66b25dd (atomic ledger/results publication)
**Ledger generation:** 5686 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 33.737 | 77.571 | 84.933 | +4.82% | -0.14% | 0.33x | 4.4 | 2026-12-28T16:07:18.518515+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | RIVER/USD | 1.4585 | 62.109 | 64.733 | +9.58% | -0.52% | 1.00x | 26.1 | 2026-12-28T16:07:18.518515+00:00 | Not calibrated | WEAK 26/100 | EXTREME 85/100 | Do nothing | WATCH |
| 3 | ALGO/USD | 0.10362 | 44.528 | 45.920 | +1.38% | +0.08% | 0.82x | 11.6 | 2026-12-28T16:07:18.518515+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 4 | MON/USD | 0.009 | 36.163 | 41.622 | +2.51% | -0.33% | 0.62x | 22.2 | 2026-12-28T16:07:18.518515+00:00 | Not calibrated | WEAK 13/100 | EXTREME 93/100 | Do nothing | WATCH |
| 5 | DGAI/USD | 0.71581 | 35.472 | 36.625 | +0.41% | -0.05% | 0.91x | 18.9 | 2026-12-28T16:07:18.518515+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | JTO/USD | 0.16478 | 27.403 | 32.339 | +1.87% | -0.46% | 0.74x | 23.0 | 2026-12-28T16:07:18.518515+00:00 | Not calibrated | WEAK 9/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 84.933 | 33.737 | -0.14% | 0.33x |
| 2 | RIVER/USD | 64.733 | 1.4585 | -0.52% | 1.00x |
| 3 | ALGO/USD | 45.920 | 0.10362 | +0.08% | 0.82x |
| 4 | MON/USD | 41.622 | 0.009 | -0.33% | 0.62x |
| 5 | DGAI/USD | 36.625 | 0.71581 | -0.05% | 0.91x |
| 6 | JTO/USD | 32.339 | 0.16478 | -0.46% | 0.74x |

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

- Persisted scans: 5686; predictions: 54554; observations: 3433665.
- Matured sampled outcomes across 1/6/24/48h: 166454; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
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

**Writer:** 52331681695 · **Generation:** 5686 · **Legacy run:** 52331681695
**Main quote time:** 2026-12-28T16:07:22.003860+00:00 · **Legacy report time:** 2026-12-28T16:07:45.828585+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 33.737 | 77.57 | -0.14% | 0.33x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 2 | RIVER/USD | 1.4585 | 62.11 | -0.52% | 1.00x | WEAK 26/100 | EXTREME 85/100 | Do nothing |
| 3 | ALGO/USD | 0.10362 | 44.53 | +0.08% | 0.82x | WEAK 37/100 | HIGH 68/100 | Watch |
| 4 | MON/USD | 0.009 | 36.16 | -0.33% | 0.62x | WEAK 13/100 | EXTREME 93/100 | Do nothing |
| 5 | DGAI/USD | 0.71581 | 35.47 | -0.05% | 0.91x | WEAK 18/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | JTO/USD | 0.16478 | 27.40 | -0.46% | 0.74x | WEAK 9/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GWEI/USD | 0.016606 | 30.71 | +2.35% | 6.61x | 992 | MODERATE 55/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
