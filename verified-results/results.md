# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T06:39:50.754162+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52695735125
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c4ee3c3975fe1f513d1215b267f89633ba09f72d (atomic ledger/results publication)
**Ledger generation:** 5907 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09732 | 96.595 | 97.053 | +8.64% | -0.17% | 1.04x | 4.1 | 2026-12-30T06:39:44.035575+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 2 | PENGU/USD | 0.003584 | 94.298 | 87.543 | +9.37% | +0.48% | 1.44x | 8.4 | 2026-12-30T06:39:44.035575+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZEC/USD | 931.4 | 90.288 | 96.619 | +7.70% | +0.09% | 0.32x | 6.8 | 2026-12-30T06:39:44.035575+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | STRK/USD | 0.06415 | 82.004 | 83.497 | +9.32% | -0.05% | 0.87x | 20.3 | 2026-12-30T06:39:44.035575+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.04303 | 80.290 | 84.435 | +5.44% | +0.12% | 0.53x | 2.3 | 2026-12-30T06:39:44.035575+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.3313 | 76.924 | 66.833 | +2.27% | -0.98% | 7.13x | 8.1 | 2026-12-30T06:39:44.035575+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 59.95 | 75.261 | 61.839 | +1.10% | -0.32% | 3.61x | 1.7 | 2026-12-30T06:39:44.035575+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SAGA/USD | 0.01165 | 67.912 | 67.142 | +8.78% | +0.26% | 0.95x | 17.1 | 2026-12-30T06:39:44.035575+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5548 | 66.466 | 55.130 | +1.17% | -0.73% | 3.96x | 1.8 | 2026-12-30T06:39:44.035575+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 10 | DASH/USD | 30.833 | 64.616 | 66.079 | +5.58% | -0.07% | 0.89x | 17.8 | 2026-12-30T06:39:44.035575+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 11 | UNI/USD | 4.6172 | 63.334 | 64.285 | +2.31% | -0.05% | 0.93x | 6.5 | 2026-12-30T06:39:44.035575+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 12 | ETH/USD | 1568.73 | 63.036 | 69.126 | +2.12% | -0.31% | 0.55x | 1.4 | 2026-12-30T06:39:44.035575+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 97.053 | 0.09732 | -0.17% | 1.04x |
| 2 | ZEC/USD | 96.619 | 931.4 | +0.09% | 0.32x |
| 3 | PENGU/USD | 87.543 | 0.003584 | +0.48% | 1.44x |
| 4 | NIGHT/USD | 84.435 | 0.04303 | +0.12% | 0.53x |
| 5 | STRK/USD | 83.497 | 0.06415 | -0.05% | 0.87x |
| 6 | ETH/USD | 69.126 | 1568.73 | -0.31% | 0.55x |
| 7 | SAGA/USD | 67.142 | 0.01165 | +0.26% | 0.95x |
| 8 | NEAR/USD | 66.833 | 2.3313 | -0.98% | 7.13x |
| 9 | DASH/USD | 66.079 | 30.833 | -0.07% | 0.89x |
| 10 | UNI/USD | 64.285 | 4.6172 | -0.05% | 0.93x |
| 11 | SOL/USD | 61.839 | 59.95 | -0.32% | 3.61x |
| 12 | SUI/USD | 55.130 | 0.5548 | -0.73% | 3.96x |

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

- Persisted scans: 5907; predictions: 56914; observations: 3567304.
- Matured sampled outcomes across 1/6/24/48h: 173465; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1163 (sampled only; not a success-rate estimate).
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

**Writer:** 52695735125 · **Generation:** 5907 · **Legacy run:** 52695735125
**Main quote time:** 2026-12-30T06:39:50.754162+00:00 · **Legacy report time:** 2026-12-30T06:40:34.363818+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09732 | 96.59 | -0.17% | 1.04x | MODERATE 68/100 | HIGH 68/100 | Watch |
| 2 | PENGU/USD ⭐ | 0.003584 | 94.30 | +0.48% | 1.44x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD | 931.4 | 90.29 | +0.09% | 0.32x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 4 | STRK/USD | 0.06415 | 82.00 | -0.05% | 0.87x | WEAK 36/100 | VERY_HIGH 80/100 | Watch |
| 5 | NIGHT/USD | 0.04303 | 80.29 | +0.12% | 0.53x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 6 | NEAR/USD | 2.3313 | 76.92 | -0.98% | 7.13x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 59.95 | 75.26 | -0.32% | 3.61x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 8 | SAGA/USD | 0.01165 | 67.91 | +0.26% | 0.95x | MODERATE 59/100 | VERY_HIGH 80/100 | Watch |
| 9 | SUI/USD | 0.5548 | 66.47 | -0.73% | 3.96x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 10 | DASH/USD ⭐ | 30.833 | 64.62 | -0.07% | 0.89x | WEAK 42/100 | VERY_HIGH 79/100 | Watch |
| 11 | UNI/USD | 4.6172 | 63.33 | -0.05% | 0.93x | WEAK 37/100 | HIGH 68/100 | Watch |
| 12 | ETH/USD | 1568.73 | 63.04 | -0.31% | 0.55x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.0972 | 100.00 | +0.79% | 1.22x | 17825 | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | PENGU/USD ⭐ | 0.003583 | 84.90 | +0.48% | 1.85x | 10070 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 3 | DASH/USD ⭐ | 30.799 | 76.84 | +0.22% | 2.28x | 2021 | STRONG 100/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** CC/USD, PENGU/USD, DASH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
