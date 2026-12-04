# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T10:08:01.419733+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47311666816
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** dae4cb170ebe8d9c817a8916c9e69d7796f7794b (atomic ledger/results publication)
**Ledger generation:** 2984 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10172 | 94.146 | 96.067 | +8.25% | +0.12% | 0.75x | 7.9 | 2026-12-04T10:07:58.139218+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | STABLE/USD | 0.02293 | 48.456 | 60.317 | +5.91% | -2.37% | 1.00x | 26.2 | 2026-12-04T10:07:58.139218+00:00 | Not calibrated | WEAK 19/100 | EXTREME 89/100 | Do nothing | WATCH |
| 3 | BASED/USD | 0.04283 | 48.421 | 55.718 | +4.57% | -0.60% | 0.57x | 14.0 | 2026-12-04T10:07:58.139218+00:00 | Not calibrated | WEAK 24/100 | EXTREME 94/100 | Do nothing | WATCH |
| 4 | BILL/USD | 0.004473 | 45.283 | 35.317 | +1.64% | -0.76% | 2.37x | 20.0 | 2026-12-04T10:07:58.139218+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | CAP/USD | 0.091285 | 33.351 | 39.178 | +1.38% | -0.76% | 0.80x | 6.0 | 2026-12-04T10:07:58.139218+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 6 | RARE/USD | 0.01129 | 33.156 | 42.296 | +4.15% | -0.53% | 0.35x | 35.1 | 2026-12-04T10:07:58.139218+00:00 | Not calibrated | WEAK 7/100 | EXTREME 100/100 | Do nothing | WATCH |
| 7 | WIF/USD | 0.1359 | 31.712 | 33.114 | +0.67% | -0.15% | 0.93x | 7.4 | 2026-12-04T10:07:58.139218+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 8 | XPL/USD | 0.04598 | 24.040 | 33.453 | +0.59% | -0.11% | 0.11x | 8.7 | 2026-12-04T10:07:58.139218+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 96.067 | 0.10172 | +0.12% | 0.75x |
| 2 | STABLE/USD | 60.317 | 0.02293 | -2.37% | 1.00x |
| 3 | BASED/USD | 55.718 | 0.04283 | -0.60% | 0.57x |
| 4 | RARE/USD | 42.296 | 0.01129 | -0.53% | 0.35x |
| 5 | CAP/USD | 39.178 | 0.091285 | -0.76% | 0.80x |
| 6 | BILL/USD | 35.317 | 0.004473 | -0.76% | 2.37x |
| 7 | XPL/USD | 33.453 | 0.04598 | -0.11% | 0.11x |
| 8 | WIF/USD | 33.114 | 0.1359 | -0.15% | 0.93x |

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

- Persisted scans: 2984; predictions: 27229; observations: 1810217.
- Matured sampled outcomes across 1/6/24/48h: 74956; gap abstentions: 29737. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47311666816 · **Generation:** 2984 · **Legacy run:** 47311666816
**Main quote time:** 2026-12-04T10:08:01.419733+00:00 · **Legacy report time:** 2026-12-04T10:09:02.511027+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10172 | 94.15 | +0.12% | 0.75x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 2 | STABLE/USD | 0.02293 | 48.46 | -2.37% | 1.00x | WEAK 19/100 | EXTREME 89/100 | Do nothing |
| 3 | BASED/USD | 0.04283 | 48.42 | -0.60% | 0.57x | WEAK 24/100 | EXTREME 94/100 | Do nothing |
| 4 | BILL/USD | 0.004473 | 45.28 | -0.76% | 2.37x | MODERATE 48/100 | VERY_HIGH 72/100 | Watch |
| 5 | CAP/USD | 0.091285 | 33.35 | -0.76% | 0.80x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |
| 6 | RARE/USD | 0.01129 | 33.16 | -0.53% | 0.35x | WEAK 7/100 | EXTREME 100/100 | Do nothing |
| 7 | WIF/USD | 0.1359 | 31.71 | -0.15% | 0.93x | WEAK 21/100 | VERY_HIGH 73/100 | Do nothing |
| 8 | XPL/USD | 0.04598 | 24.04 | -0.11% | 0.11x | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD | 2.6924 | 73.04 | +1.88% | 1.51x | 1870 | STRONG 72/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
