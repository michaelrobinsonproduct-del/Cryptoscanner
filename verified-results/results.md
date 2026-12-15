# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T13:38:43.604577+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49552368254
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 25eff8911fdb7f133bb1430de0bdd42acc081be0 (atomic ledger/results publication)
**Ledger generation:** 4250 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 590; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09835 | 90.049 | 94.377 | +8.08% | -0.93% | 1.03x | 9.1 | 2026-12-15T13:38:37.086729+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03602 | 85.943 | 81.062 | +4.68% | +0.31% | 1.33x | 2.8 | 2026-12-15T13:38:37.086729+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1429 | 80.542 | 72.428 | +6.56% | +1.34% | 1.14x | 7.0 | 2026-12-15T13:38:37.086729+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.3355 | 76.456 | 66.953 | +1.74% | -0.00% | 1.95x | 0.4 | 2026-12-15T13:38:37.086729+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ADA/USD | 0.121979 | 75.374 | 69.637 | +3.63% | +0.48% | 1.33x | 6.0 | 2026-12-15T13:38:37.086729+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 56.18 | 72.713 | 58.246 | +0.59% | -0.11% | 2.59x | 1.8 | 2026-12-15T13:38:37.086729+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 7 | CC/USD | 0.07349 | 72.270 | 71.353 | +5.06% | +0.90% | 0.64x | 4.1 | 2026-12-15T13:38:37.086729+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | TAO/USD | 147.8926 | 71.819 | 70.694 | +2.47% | -0.73% | 1.48x | 3.1 | 2026-12-15T13:38:37.086729+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.5422 | 70.942 | 71.139 | +6.04% | +0.90% | 0.53x | 14.3 | 2026-12-15T13:38:37.086729+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | INJ/USD | 4.827 | 70.368 | 69.204 | +4.41% | -0.17% | 1.20x | 8.3 | 2026-12-15T13:38:37.086729+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 11 | MON/USD | 0.00772 | 66.720 | 71.238 | +6.19% | -1.16% | 1.13x | 25.9 | 2026-12-15T13:38:37.086729+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 12 | XRP/USD | 0.75348 | 65.366 | 62.541 | +1.09% | +0.01% | 1.28x | 0.1 | 2026-12-15T13:38:37.086729+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.377 | 0.09835 | -0.93% | 1.03x |
| 2 | NIGHT/USD | 81.062 | 0.03602 | +0.31% | 1.33x |
| 3 | PONS/USD | 72.428 | 0.1429 | +1.34% | 1.14x |
| 4 | CC/USD | 71.353 | 0.07349 | +0.90% | 0.64x |
| 5 | MON/USD | 71.238 | 0.00772 | -1.16% | 1.13x |
| 6 | PEARL/USD | 71.139 | 1.5422 | +0.90% | 0.53x |
| 7 | TAO/USD | 70.694 | 147.8926 | -0.73% | 1.48x |
| 8 | ADA/USD | 69.637 | 0.121979 | +0.48% | 1.33x |
| 9 | INJ/USD | 69.204 | 4.827 | -0.17% | 1.20x |
| 10 | NEAR/USD | 66.953 | 2.3355 | -0.00% | 1.95x |
| 11 | XRP/USD | 62.541 | 0.75348 | +0.01% | 1.28x |
| 12 | SOL/USD | 58.246 | 56.18 | -0.11% | 2.59x |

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

- Persisted scans: 4250; predictions: 40912; observations: 2570548.
- Matured sampled outcomes across 1/6/24/48h: 121685; gap abstentions: 37417. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49552368254 · **Generation:** 4250 · **Legacy run:** 49552368254
**Main quote time:** 2026-12-15T13:38:43.604577+00:00 · **Legacy report time:** 2026-12-15T13:39:12.078533+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09835 | 90.05 | -0.93% | 1.03x | MODERATE 55/100 | HIGH 68/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.03602 | 85.94 | +0.31% | 1.33x | STRONG 98/100 | HIGH 55/100 | Watch |
| 3 | PONS/USD ⭐ | 0.1429 | 80.54 | +1.34% | 1.14x | STRONG 85/100 | VERY_HIGH 74/100 | Watch |
| 4 | NEAR/USD | 2.3355 | 76.46 | -0.00% | 1.95x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 5 | ADA/USD ⭐ | 0.121979 | 75.37 | +0.48% | 1.33x | STRONG 93/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD | 56.18 | 72.71 | -0.11% | 2.59x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 7 | CC/USD | 0.07349 | 72.27 | +0.90% | 0.64x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 8 | TAO/USD | 147.8926 | 71.82 | -0.73% | 1.48x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 9 | PEARL/USD | 1.5422 | 70.94 | +0.90% | 0.53x | MODERATE 60/100 | VERY_HIGH 81/100 | Watch |
| 10 | INJ/USD | 4.827 | 70.37 | -0.17% | 1.20x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 11 | MON/USD | 0.00772 | 66.72 | -1.16% | 1.13x | WEAK 33/100 | VERY_HIGH 84/100 | Do nothing |
| 12 | XRP/USD | 0.75348 | 65.37 | +0.01% | 1.28x | MODERATE 58/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03595 | 87.92 | +0.31% | 1.33x | 22595 | STRONG 99/100 | HIGH 55/100 | Watch |
| 2 | CRV/USD | 0.12176 | 82.54 | +0.57% | 4.29x | 4713 | STRONG 91/100 | HIGH 66/100 | Consider small entry |
| 3 | ADA/USD ⭐ | 0.121979 | 79.59 | +0.48% | 1.33x | 7641 | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | TIA/USD | 0.2346 | 77.76 | +0.60% | 1.55x | 2227 | STRONG 84/100 | HIGH 67/100 | Consider small entry |
| 5 | PONS/USD ⭐ | 0.1436 | 76.23 | +1.34% | 1.14x | 2727 | STRONG 83/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** NIGHT/USD, PONS/USD, ADA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
