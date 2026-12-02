# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T06:03:05.846992+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46821172103
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** ecc77b9a06b34c334459ff64d8058f91bd85477b (atomic ledger/results publication)
**Ledger generation:** 2691 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 400.79 | 73.044 | 71.754 | +3.25% | -0.24% | 1.25x | 12.0 | 2026-12-02T06:02:59.395822+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | QNT/USD | 146.12 | 61.397 | 44.984 | +1.90% | +0.28% | 4.14x | 8.9 | 2026-12-02T06:02:59.395822+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 3 | XDG/USD | 0.059276 | 55.461 | 58.736 | +1.01% | -0.20% | 0.77x | 0.0 | 2026-12-02T06:02:59.395822+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | XBT/USD | 59833.6 | 50.932 | 57.307 | +0.33% | -0.22% | 0.47x | 0.0 | 2026-12-02T06:02:59.395822+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | ETH/USD | 1667.49 | 50.386 | 57.430 | +0.35% | -0.18% | 0.39x | 0.1 | 2026-12-02T06:02:59.395822+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | ALGO/USD | 0.08084 | 50.246 | 37.830 | +0.76% | -0.52% | 2.81x | 7.4 | 2026-12-02T06:02:59.395822+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 7 | TRX/USD | 0.290088 | 47.835 | 46.505 | +0.63% | -0.06% | 1.16x | 1.2 | 2026-12-02T06:02:59.395822+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | LTC/USD | 43.05 | 42.484 | 52.325 | +0.54% | -0.21% | 0.12x | 2.3 | 2026-12-02T06:02:59.395822+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | OP/USD | 0.07257 | 40.259 | 36.571 | +0.76% | -0.32% | 1.53x | 4.1 | 2026-12-02T06:02:59.395822+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 10 | TON/USD | 0.974 | 37.021 | 32.034 | +0.41% | -0.20% | 1.60x | 10.3 | 2026-12-02T06:02:59.395822+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 11 | BILL/USD | 0.004275 | 24.169 | 22.300 | +0.26% | -0.14% | 1.26x | 21.0 | 2026-12-02T06:02:59.395822+00:00 | Not calibrated | WEAK 12/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 71.754 | 400.79 | -0.24% | 1.25x |
| 2 | XDG/USD | 58.736 | 0.059276 | -0.20% | 0.77x |
| 3 | ETH/USD | 57.430 | 1667.49 | -0.18% | 0.39x |
| 4 | XBT/USD | 57.307 | 59833.6 | -0.22% | 0.47x |
| 5 | LTC/USD | 52.325 | 43.05 | -0.21% | 0.12x |
| 6 | TRX/USD | 46.505 | 0.290088 | -0.06% | 1.16x |
| 7 | QNT/USD | 44.984 | 146.12 | +0.28% | 4.14x |
| 8 | ALGO/USD | 37.830 | 0.08084 | -0.52% | 2.81x |
| 9 | OP/USD | 36.571 | 0.07257 | -0.32% | 1.53x |
| 10 | TON/USD | 32.034 | 0.974 | -0.20% | 1.60x |
| 11 | BILL/USD | 22.300 | 0.004275 | -0.14% | 1.26x |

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

- Persisted scans: 2691; predictions: 24394; observations: 1631537.
- Matured sampled outcomes across 1/6/24/48h: 66173; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 283 (sampled only; not a success-rate estimate).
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

**Writer:** 46821172103 · **Generation:** 2691 · **Legacy run:** 46821172103
**Main quote time:** 2026-12-02T06:03:05.846992+00:00 · **Legacy report time:** 2026-12-02T06:04:17.807644+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 400.79 | 73.04 | -0.24% | 1.25x | WEAK 42/100 | VERY_HIGH 74/100 | Watch |
| 2 | QNT/USD ⭐ | 146.12 | 61.40 | +0.28% | 4.14x | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 3 | XDG/USD | 0.059276 | 55.46 | -0.20% | 0.77x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 4 | XBT/USD | 59833.6 | 50.93 | -0.22% | 0.47x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | ETH/USD | 1667.49 | 50.39 | -0.18% | 0.39x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | ALGO/USD | 0.08084 | 50.25 | -0.52% | 2.81x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 7 | TRX/USD | 0.290088 | 47.84 | -0.06% | 1.16x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 8 | LTC/USD | 43.05 | 42.48 | -0.21% | 0.12x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | OP/USD | 0.07257 | 40.26 | -0.32% | 1.53x | WEAK 40/100 | HIGH 66/100 | Watch |
| 10 | TON/USD | 0.974 | 37.02 | -0.20% | 1.60x | WEAK 34/100 | VERY_HIGH 72/100 | Do nothing |
| 11 | BILL/USD | 0.004275 | 24.17 | -0.14% | 1.26x | WEAK 12/100 | EXTREME 85/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 146.25 | 61.10 | +0.28% | 4.14x | 4524 | STRONG 96/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** QNT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
