# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T13:58:44.972795+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46269933660
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 40231339bb434d6c94c250046fa27acccb7c1590 (atomic ledger/results publication)
**Ledger generation:** 2309 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.476e-06 | 70.683 | 61.564 | +2.96% | +0.06% | 1.88x | 8.6 | 2026-11-29T13:58:37.408198+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05378 | 65.412 | 68.958 | +2.13% | -0.33% | 0.81x | 1.9 | 2026-11-29T13:58:37.408198+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ZEC/USD | 726.7 | 65.223 | 61.032 | +1.04% | -0.08% | 1.46x | 2.5 | 2026-11-29T13:58:37.408198+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 4 | FUN/USD | 0.01061 | 63.766 | 61.179 | +4.95% | +0.09% | 1.21x | 9.4 | 2026-11-29T13:58:37.408198+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | TAO/USD | 182.4795 | 59.496 | 50.940 | +0.37% | +0.01% | 1.85x | 5.4 | 2026-11-29T13:58:37.408198+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 71.56 | 59.118 | 65.028 | +1.53% | +0.18% | 0.32x | 1.4 | 2026-11-29T13:58:37.408198+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | HYPE/USD | 63.54 | 58.717 | 63.365 | +1.31% | +0.09% | 0.49x | 1.6 | 2026-11-29T13:58:37.408198+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LINK/USD | 9.26337 | 58.395 | 61.046 | +2.47% | -0.01% | 0.74x | 4.9 | 2026-11-29T13:58:37.408198+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XBT/USD | 59613.2 | 55.390 | 58.413 | +0.49% | +0.06% | 0.67x | 0.0 | 2026-11-29T13:58:37.408198+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ALGO/USD | 0.07853 | 53.482 | 41.273 | +1.26% | -0.56% | 5.73x | 2.5 | 2026-11-29T13:58:37.408198+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.9742 | 51.811 | 54.246 | +0.25% | +0.24% | 0.64x | 5.0 | 2026-11-29T13:58:37.408198+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ETH/USD | 1652.01 | 50.425 | 57.500 | +0.36% | +0.05% | 0.27x | 0.1 | 2026-11-29T13:58:37.408198+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 68.958 | 0.05378 | -0.33% | 0.81x |
| 2 | SOL/USD | 65.028 | 71.56 | +0.18% | 0.32x |
| 3 | HYPE/USD | 63.365 | 63.54 | +0.09% | 0.49x |
| 4 | PEPE/USD | 61.564 | 3.476e-06 | +0.06% | 1.88x |
| 5 | FUN/USD | 61.179 | 0.01061 | +0.09% | 1.21x |
| 6 | LINK/USD | 61.046 | 9.26337 | -0.01% | 0.74x |
| 7 | ZEC/USD | 61.032 | 726.7 | -0.08% | 1.46x |
| 8 | XBT/USD | 58.413 | 59613.2 | +0.06% | 0.67x |
| 9 | ETH/USD | 57.500 | 1652.01 | +0.05% | 0.27x |
| 10 | NEAR/USD | 54.246 | 2.9742 | +0.24% | 0.64x |
| 11 | TAO/USD | 50.940 | 182.4795 | +0.01% | 1.85x |
| 12 | ALGO/USD | 41.273 | 0.07853 | -0.56% | 5.73x |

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

- Persisted scans: 2309; predictions: 20121; observations: 1398595.
- Matured sampled outcomes across 1/6/24/48h: 51020; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46269933660 · **Generation:** 2309 · **Legacy run:** 46269933660
**Main quote time:** 2026-11-29T13:58:44.972795+00:00 · **Legacy report time:** 2026-11-29T13:59:39.435253+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.476e-06 | 70.68 | +0.06% | 1.88x | STRONG 80/100 | HIGH 55/100 | Watch |
| 2 | NIGHT/USD | 0.05378 | 65.41 | -0.33% | 0.81x | WEAK 38/100 | HIGH 68/100 | Watch |
| 3 | ZEC/USD | 726.7 | 65.22 | -0.08% | 1.46x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 4 | FUN/USD ⭐ | 0.01061 | 63.77 | +0.09% | 1.21x | MODERATE 67/100 | VERY_HIGH 74/100 | Watch |
| 5 | TAO/USD | 182.4795 | 59.50 | +0.01% | 1.85x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD | 71.56 | 59.12 | +0.18% | 0.32x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 7 | HYPE/USD | 63.54 | 58.72 | +0.09% | 0.49x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 8 | LINK/USD | 9.26337 | 58.40 | -0.01% | 0.74x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XBT/USD | 59613.2 | 55.39 | +0.06% | 0.67x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 10 | ALGO/USD | 0.07853 | 53.48 | -0.56% | 5.73x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 11 | NEAR/USD | 2.9742 | 51.81 | +0.24% | 0.64x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 12 | ETH/USD | 1652.01 | 50.42 | +0.05% | 0.27x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.476e-06 | 73.81 | +0.06% | 1.88x | 5795 | STRONG 82/100 | HIGH 55/100 | Watch |
| 2 | FUN/USD ⭐ | 0.01059 | 71.90 | +0.09% | 1.21x | 3702 | STRONG 71/100 | VERY_HIGH 74/100 | Watch |
| 3 | W/USD | 0.00904 | 56.79 | +0.11% | 1.21x | 849 | WEAK 43/100 | EXTREME 86/100 | Do nothing |

**Same-run overlap:** PEPE/USD, FUN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
