# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T21:58:18.918440+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46314672145
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** e7464f44f780c0abbdddb47599ef9a221cc3f6d3 (atomic ledger/results publication)
**Ledger generation:** 2358 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.0545 | 91.982 | 77.625 | +3.49% | -0.13% | 3.39x | 3.7 | 2026-11-29T21:58:10.554612+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZRO/USD | 1.118 | 85.592 | 70.592 | +5.47% | +0.00% | 7.55x | 8.9 | 2026-11-29T21:58:10.554612+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 3 | DRV/USD | 0.36755 | 77.229 | 76.356 | +6.27% | -0.04% | 1.11x | 2.2 | 2026-11-29T21:58:10.554612+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | HYPE/USD | 63.66 | 75.954 | 63.920 | +1.50% | -0.59% | 6.94x | 3.1 | 2026-11-29T21:58:10.554612+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1149 | 67.186 | 72.117 | +7.99% | -0.95% | 0.98x | 8.7 | 2026-11-29T21:58:10.554612+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | ZEC/USD | 728.58 | 58.962 | 61.560 | +1.30% | -0.20% | 0.84x | 5.1 | 2026-11-29T21:58:10.554612+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | VELO/USD | 0.002459 | 55.956 | 43.587 | +2.42% | -0.53% | 3.71x | 8.1 | 2026-11-29T21:58:10.554612+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | TRUST/USD | 0.04952 | 55.086 | 62.294 | +5.79% | -0.62% | 0.59x | 18.2 | 2026-11-29T21:58:10.554612+00:00 | Not calibrated | WEAK 28/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | TAO/USD | 182.8886 | 53.785 | 56.515 | +0.60% | +0.18% | 0.64x | 5.3 | 2026-11-29T21:58:10.554612+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.413e-06 | 52.350 | 49.346 | +1.10% | +0.35% | 1.12x | 5.9 | 2026-11-29T21:58:10.554612+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 11 | DCR/USD | 10.386 | 44.583 | 37.687 | +1.12% | -0.32% | 1.85x | 1.9 | 2026-11-29T21:58:10.554612+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | PUMP/USD | 0.002605 | 44.478 | 52.299 | +2.60% | -0.12% | 0.28x | 3.8 | 2026-11-29T21:58:10.554612+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 77.625 | 0.0545 | -0.13% | 3.39x |
| 2 | DRV/USD | 76.356 | 0.36755 | -0.04% | 1.11x |
| 3 | PONS/USD | 72.117 | 0.1149 | -0.95% | 0.98x |
| 4 | ZRO/USD | 70.592 | 1.118 | +0.00% | 7.55x |
| 5 | HYPE/USD | 63.920 | 63.66 | -0.59% | 6.94x |
| 6 | TRUST/USD | 62.294 | 0.04952 | -0.62% | 0.59x |
| 7 | ZEC/USD | 61.560 | 728.58 | -0.20% | 0.84x |
| 8 | TAO/USD | 56.515 | 182.8886 | +0.18% | 0.64x |
| 9 | PUMP/USD | 52.299 | 0.002605 | -0.12% | 0.28x |
| 10 | PEPE/USD | 49.346 | 3.413e-06 | +0.35% | 1.12x |
| 11 | VELO/USD | 43.587 | 0.002459 | -0.53% | 3.71x |
| 12 | DCR/USD | 37.687 | 10.386 | -0.32% | 1.85x |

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

- Persisted scans: 2358; predictions: 20709; observations: 1428436.
- Matured sampled outcomes across 1/6/24/48h: 52741; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 172 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46314672145 · **Generation:** 2358 · **Legacy run:** 46314672145
**Main quote time:** 2026-11-29T21:58:18.918440+00:00 · **Legacy report time:** 2026-11-29T21:59:11.481291+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.0545 | 91.98 | -0.13% | 3.39x | STRONG 76/100 | HIGH 61/100 | Watch |
| 2 | ZRO/USD | 1.118 | 85.59 | +0.00% | 7.55x | STRONG 88/100 | HIGH 55/100 | Watch |
| 3 | DRV/USD | 0.36755 | 77.23 | -0.04% | 1.11x | MODERATE 49/100 | VERY_HIGH 73/100 | Watch |
| 4 | HYPE/USD | 63.66 | 75.95 | -0.59% | 6.94x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 5 | PONS/USD | 0.1149 | 67.19 | -0.95% | 0.98x | WEAK 39/100 | VERY_HIGH 80/100 | Watch |
| 6 | ZEC/USD | 728.58 | 58.96 | -0.20% | 0.84x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 7 | VELO/USD | 0.002459 | 55.96 | -0.53% | 3.71x | MODERATE 58/100 | VERY_HIGH 73/100 | Watch |
| 8 | TRUST/USD | 0.04952 | 55.09 | -0.62% | 0.59x | WEAK 28/100 | EXTREME 94/100 | Do nothing |
| 9 | TAO/USD | 182.8886 | 53.78 | +0.18% | 0.64x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | PEPE/USD ⭐ | 3.413e-06 | 52.35 | +0.35% | 1.12x | STRONG 71/100 | HIGH 62/100 | Watch |
| 11 | DCR/USD | 10.386 | 44.58 | -0.32% | 1.85x | WEAK 42/100 | VERY_HIGH 73/100 | Watch |
| 12 | PUMP/USD | 0.002605 | 44.48 | -0.12% | 0.28x | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD | 0.01159 | 75.78 | +0.79% | 1.45x | 6009 | STRONG 83/100 | HIGH 60/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.416e-06 | 55.69 | +0.35% | 1.12x | 7293 | STRONG 73/100 | HIGH 62/100 | Watch |

**Same-run overlap:** PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
