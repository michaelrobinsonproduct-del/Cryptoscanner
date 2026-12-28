# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T04:11:13.510907+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52221424551
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 115372df211f47f504a9c90343ff42fe0288d8b9 (atomic ledger/results publication)
**Ledger generation:** 5635 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10303 | 68.913 | 51.518 | +0.80% | +0.48% | 31.18x | 7.7 | 2026-12-28T04:11:08.370762+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 2 | VVV/USD | 32.786 | 68.579 | 54.051 | +1.86% | -0.09% | 17.63x | 8.2 | 2026-12-28T04:11:08.370762+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.71519 | 40.246 | 41.537 | +0.32% | -0.25% | 1.00x | 7.6 | 2026-12-28T04:11:08.370762+00:00 | Not calibrated | WEAK 25/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | ICNT/USD | 0.229 | 35.423 | 23.598 | +1.33% | +0.57% | 1.90x | 34.9 | 2026-12-28T04:11:08.370762+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | RIVER/USD | 1.335 | 24.912 | 29.815 | +0.30% | -0.43% | 0.73x | 9.8 | 2026-12-28T04:11:08.370762+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 54.051 | 32.786 | -0.09% | 17.63x |
| 2 | ALGO/USD | 51.518 | 0.10303 | +0.48% | 31.18x |
| 3 | DGAI/USD | 41.537 | 0.71519 | -0.25% | 1.00x |
| 4 | RIVER/USD | 29.815 | 1.335 | -0.43% | 0.73x |
| 5 | ICNT/USD | 23.598 | 0.229 | +0.57% | 1.90x |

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

- Persisted scans: 5635; predictions: 54327; observations: 3402835.
- Matured sampled outcomes across 1/6/24/48h: 165290; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52221424551 · **Generation:** 5635 · **Legacy run:** 52221424551
**Main quote time:** 2026-12-28T04:11:13.510907+00:00 · **Legacy report time:** 2026-12-28T04:11:42.369778+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10303 | 68.91 | +0.48% | 31.18x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD | 32.786 | 68.58 | -0.09% | 17.63x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 3 | DGAI/USD | 0.71519 | 40.25 | -0.25% | 1.00x | WEAK 25/100 | HIGH 68/100 | Do nothing |
| 4 | ICNT/USD ⭐ | 0.229 | 35.42 | +0.57% | 1.90x | MODERATE 63/100 | VERY_HIGH 72/100 | Watch |
| 5 | RIVER/USD | 1.335 | 24.91 | -0.43% | 0.73x | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10347 | 58.15 | +0.48% | 31.18x | 6609 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 2 | ICNT/USD ⭐ | 0.229 | 44.28 | +0.57% | 1.90x | 3414 | MODERATE 67/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** ALGO/USD, ICNT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
