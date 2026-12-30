# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T08:44:40.604822+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52713670336
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ffdbb2bbd082f49cf5d8563b261ab18278119fe2 (atomic ledger/results publication)
**Ledger generation:** 5919 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.0455 | 104.202 | 95.351 | +11.49% | +1.08% | 1.35x | 6.6 | 2026-12-30T08:44:32.238932+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | CC/USD | 0.09919 | 102.133 | 99.496 | +10.73% | +0.03% | 1.25x | 1.0 | 2026-12-30T08:44:32.238932+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 3 | STRK/USD | 0.06441 | 96.402 | 88.822 | +9.76% | -1.35% | 2.43x | 12.4 | 2026-12-30T08:44:32.238932+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 4 | ZEC/USD | 949.8 | 92.084 | 97.947 | +9.82% | -0.25% | 0.54x | 4.1 | 2026-12-30T08:44:32.238932+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003654 | 88.707 | 93.861 | +11.50% | +0.00% | 0.48x | 5.5 | 2026-12-30T08:44:32.238932+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.11985 | 86.052 | 91.168 | +5.46% | +0.24% | 0.37x | 4.2 | 2026-12-30T08:44:32.238932+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1228 | 86.049 | 68.598 | +5.14% | +0.49% | 5.67x | 8.2 | 2026-12-30T08:44:32.238932+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | SOL/USD | 60.52 | 75.210 | 68.575 | +2.06% | +0.63% | 1.35x | 1.7 | 2026-12-30T08:44:32.238932+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.3737 | 75.050 | 81.397 | +4.13% | -0.09% | 0.41x | 5.1 | 2026-12-30T08:44:32.238932+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | ETH/USD | 1575.05 | 70.521 | 72.676 | +2.53% | +0.04% | 0.76x | 0.1 | 2026-12-30T08:44:32.238932+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XRP/USD | 0.75722 | 65.469 | 61.635 | +1.01% | +0.14% | 1.31x | 0.9 | 2026-12-30T08:44:32.238932+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XBT/USD | 48683.5 | 62.744 | 64.617 | +1.38% | +0.13% | 0.75x | 0.0 | 2026-12-30T08:44:32.238932+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 99.496 | 0.09919 | +0.03% | 1.25x |
| 2 | ZEC/USD | 97.947 | 949.8 | -0.25% | 0.54x |
| 3 | NIGHT/USD | 95.351 | 0.0455 | +1.08% | 1.35x |
| 4 | PENGU/USD | 93.861 | 0.003654 | +0.00% | 0.48x |
| 5 | ALGO/USD | 91.168 | 0.11985 | +0.24% | 0.37x |
| 6 | STRK/USD | 88.822 | 0.06441 | -1.35% | 2.43x |
| 7 | NEAR/USD | 81.397 | 2.3737 | -0.09% | 0.41x |
| 8 | ETH/USD | 72.676 | 1575.05 | +0.04% | 0.76x |
| 9 | ENA/USD | 68.598 | 0.1228 | +0.49% | 5.67x |
| 10 | SOL/USD | 68.575 | 60.52 | +0.63% | 1.35x |
| 11 | XBT/USD | 64.617 | 48683.5 | +0.13% | 0.75x |
| 12 | XRP/USD | 61.635 | 0.75722 | +0.14% | 1.31x |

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

- Persisted scans: 5919; predictions: 57058; observations: 3574554.
- Matured sampled outcomes across 1/6/24/48h: 173903; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1170 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52713670336 · **Generation:** 5919 · **Legacy run:** 52713670336
**Main quote time:** 2026-12-30T08:44:40.604822+00:00 · **Legacy report time:** 2026-12-30T08:45:23.332298+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.0455 | 104.20 | +1.08% | 1.35x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | CC/USD | 0.09919 | 102.13 | +0.03% | 1.25x | STRONG 75/100 | HIGH 62/100 | Watch |
| 3 | STRK/USD | 0.06441 | 96.40 | -1.35% | 2.43x | STRONG 73/100 | VERY_HIGH 71/100 | Do nothing |
| 4 | ZEC/USD | 949.8 | 92.08 | -0.25% | 0.54x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 5 | PENGU/USD | 0.003654 | 88.71 | +0.00% | 0.48x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 6 | ALGO/USD | 0.11985 | 86.05 | +0.24% | 0.37x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 7 | ENA/USD ⭐ | 0.1228 | 86.05 | +0.49% | 5.67x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | SOL/USD ⭐ | 60.52 | 75.21 | +0.63% | 1.35x | STRONG 93/100 | HIGH 55/100 | Watch |
| 9 | NEAR/USD | 2.3737 | 75.05 | -0.09% | 0.41x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 10 | ETH/USD | 1575.05 | 70.52 | +0.04% | 0.76x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 11 | XRP/USD | 0.75722 | 65.47 | +0.14% | 1.31x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 12 | XBT/USD | 48683.5 | 62.74 | +0.13% | 0.75x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04547 | 100.00 | +2.09% | 2.29x | 30169 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DASH/USD | 33.238 | 85.81 | +1.90% | 1.34x | 3725 | STRONG 83/100 | HIGH 61/100 | Watch |
| 3 | ENA/USD ⭐ | 0.1228 | 82.76 | +0.24% | 5.67x | 3285 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 60.49 | 75.15 | +0.47% | 1.25x | 28315 | STRONG 83/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NIGHT/USD, ENA/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
