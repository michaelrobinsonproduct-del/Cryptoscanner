# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T09:34:22.788673+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47307001295
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** f256b91b44789984963f92a6510aff3c95315c16 (atomic ledger/results publication)
**Ledger generation:** 2980 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10023 | 90.594 | 94.008 | +6.66% | +0.42% | 0.45x | 12.0 | 2026-12-04T09:34:18.421229+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | STABLE/USD | 0.02298 | 58.261 | 57.580 | +6.14% | +0.30% | 0.92x | 34.8 | 2026-12-04T09:34:18.421229+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | XPL/USD | 0.04615 | 56.703 | 39.965 | +0.96% | +0.35% | 4.36x | 2.2 | 2026-12-04T09:34:18.421229+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Watch | WATCH |
| 4 | TRIA/USD | 0.002607 | 54.930 | 44.620 | +3.91% | +1.39% | 1.33x | 26.9 | 2026-12-04T09:34:18.421229+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | RARE/USD | 0.01133 | 45.155 | 49.222 | +4.52% | -1.20% | 1.19x | 26.5 | 2026-12-04T09:34:18.421229+00:00 | Not calibrated | WEAK 23/100 | EXTREME 96/100 | Do nothing | WATCH |
| 6 | BILL/USD | 0.004494 | 42.678 | 43.209 | +2.11% | +1.25% | 0.32x | 11.1 | 2026-12-04T09:34:18.421229+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | TRUMP/USD | 0.8268 | 36.154 | 41.319 | +1.01% | +0.32% | 0.32x | 16.9 | 2026-12-04T09:34:18.421229+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | CAP/USD | 0.091091 | 30.841 | 35.206 | +1.16% | +0.20% | 0.46x | 11.2 | 2026-12-04T09:34:18.421229+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | WIF/USD | 0.1363 | 22.998 | 31.766 | +0.96% | -0.22% | 0.23x | 14.7 | 2026-12-04T09:34:18.421229+00:00 | Not calibrated | WEAK 11/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.008 | 0.10023 | +0.42% | 0.45x |
| 2 | STABLE/USD | 57.580 | 0.02298 | +0.30% | 0.92x |
| 3 | RARE/USD | 49.222 | 0.01133 | -1.20% | 1.19x |
| 4 | TRIA/USD | 44.620 | 0.002607 | +1.39% | 1.33x |
| 5 | BILL/USD | 43.209 | 0.004494 | +1.25% | 0.32x |
| 6 | TRUMP/USD | 41.319 | 0.8268 | +0.32% | 0.32x |
| 7 | XPL/USD | 39.965 | 0.04615 | +0.35% | 4.36x |
| 8 | CAP/USD | 35.206 | 0.091091 | +0.20% | 0.46x |
| 9 | WIF/USD | 31.766 | 0.1363 | -0.22% | 0.23x |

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

- Persisted scans: 2980; predictions: 27199; observations: 1807781.
- Matured sampled outcomes across 1/6/24/48h: 74921; gap abstentions: 29725. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47307001295 · **Generation:** 2980 · **Legacy run:** 47307001295
**Main quote time:** 2026-12-04T09:34:22.788673+00:00 · **Legacy report time:** 2026-12-04T09:35:16.280791+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10023 | 90.59 | +0.42% | 0.45x | STRONG 70/100 | VERY_HIGH 76/100 | Watch |
| 2 | STABLE/USD | 0.02298 | 58.26 | +0.30% | 0.92x | MODERATE 49/100 | VERY_HIGH 79/100 | Watch |
| 3 | XPL/USD ⭐ | 0.04615 | 56.70 | +0.35% | 4.36x | STRONG 93/100 | HIGH 60/100 | Consider small entry |
| 4 | TRIA/USD ⭐ | 0.002607 | 54.93 | +1.39% | 1.33x | STRONG 72/100 | VERY_HIGH 79/100 | Watch |
| 5 | RARE/USD | 0.01133 | 45.15 | -1.20% | 1.19x | WEAK 23/100 | EXTREME 96/100 | Do nothing |
| 6 | BILL/USD | 0.004494 | 42.68 | +1.25% | 0.32x | MODERATE 46/100 | VERY_HIGH 81/100 | Watch |
| 7 | TRUMP/USD ⭐ | 0.8268 | 36.15 | +0.32% | 0.32x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 8 | CAP/USD | 0.091091 | 30.84 | +0.20% | 0.46x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |
| 9 | WIF/USD | 0.1363 | 23.00 | -0.22% | 0.23x | WEAK 11/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRIA/USD ⭐ | 0.00261 | 75.61 | +0.69% | 1.77x | 2846 | STRONG 78/100 | VERY_HIGH 79/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.828 | 49.40 | +0.89% | 1.07x | 8209 | STRONG 70/100 | HIGH 62/100 | Watch |
| 3 | XPL/USD ⭐ | 0.04618 | 48.55 | +0.54% | 7.20x | 7426 | STRONG 89/100 | HIGH 60/100 | Consider small entry |
| 4 | DCR/USD | 9.814 | 39.91 | +0.08% | 1.63x | 3243 | MODERATE 55/100 | HIGH 67/100 | Watch |

**Same-run overlap:** XPL/USD, TRIA/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
