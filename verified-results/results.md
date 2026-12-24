# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T18:56:10.610430+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51647138449
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6db72f739da1fc6751624e2ca99c4eb2c96b6fa1 (atomic ledger/results publication)
**Ledger generation:** 5302 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 756.08 | 90.622 | 94.522 | +6.23% | -0.10% | 0.66x | 8.2 | 2026-12-24T18:56:03.263110+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.00301 | 86.807 | 88.579 | +7.81% | +0.67% | 0.49x | 6.7 | 2026-12-24T18:56:03.263110+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XRP/USD | 0.8011 | 79.657 | 78.133 | +3.47% | -0.47% | 1.39x | 2.2 | 2026-12-24T18:56:03.263110+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 48562.8 | 72.382 | 78.195 | +3.31% | -0.12% | 0.48x | 0.0 | 2026-12-24T18:56:03.263110+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | GBP/USD | 1.27945 | 72.333 | 57.392 | +0.36% | -0.01% | 4.59x | 0.3 | 2026-12-24T18:56:03.263110+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SOL/USD | 60.05 | 61.151 | 64.698 | +1.50% | -0.38% | 0.84x | 1.7 | 2026-12-24T18:56:03.263110+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.11154 | 60.587 | 62.888 | +2.48% | +0.37% | 0.59x | 10.8 | 2026-12-24T18:56:03.263110+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ETH/USD | 1543.81 | 59.329 | 63.811 | +1.26% | -0.19% | 0.65x | 0.1 | 2026-12-24T18:56:03.263110+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | VVV/USD | 33.211 | 59.023 | 68.000 | +2.50% | -0.10% | 0.15x | 9.0 | 2026-12-24T18:56:03.263110+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XLM/USD | 0.11779 | 58.606 | 61.852 | +2.24% | -0.37% | 0.86x | 3.2 | 2026-12-24T18:56:03.263110+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | CC/USD | 0.08182 | 58.204 | 59.256 | +3.57% | -0.29% | 1.04x | 1.2 | 2026-12-24T18:56:03.263110+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | VIRTUAL/USD | 0.3276 | 57.081 | 68.372 | +5.68% | -0.70% | 0.22x | 12.2 | 2026-12-24T18:56:03.263110+00:00 | Not calibrated | WEAK 29/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 94.522 | 756.08 | -0.10% | 0.66x |
| 2 | PUMP/USD | 88.579 | 0.00301 | +0.67% | 0.49x |
| 3 | XBT/USD | 78.195 | 48562.8 | -0.12% | 0.48x |
| 4 | XRP/USD | 78.133 | 0.8011 | -0.47% | 1.39x |
| 5 | VIRTUAL/USD | 68.372 | 0.3276 | -0.70% | 0.22x |
| 6 | VVV/USD | 68.000 | 33.211 | -0.10% | 0.15x |
| 7 | SOL/USD | 64.698 | 60.05 | -0.38% | 0.84x |
| 8 | ETH/USD | 63.811 | 1543.81 | -0.19% | 0.65x |
| 9 | ALGO/USD | 62.888 | 0.11154 | +0.37% | 0.59x |
| 10 | XLM/USD | 61.852 | 0.11779 | -0.37% | 0.86x |
| 11 | CC/USD | 59.256 | 0.08182 | -0.29% | 1.04x |
| 12 | GBP/USD | 57.392 | 1.27945 | -0.01% | 4.59x |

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

- Persisted scans: 5302; predictions: 51366; observations: 3201918.
- Matured sampled outcomes across 1/6/24/48h: 152105; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1122 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51647138449 · **Generation:** 5302 · **Legacy run:** 51647138449
**Main quote time:** 2026-12-24T18:56:10.610430+00:00 · **Legacy report time:** 2026-12-24T18:56:40.376595+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 756.08 | 90.62 | -0.10% | 0.66x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 2 | PUMP/USD | 0.00301 | 86.81 | +0.67% | 0.49x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 3 | XRP/USD | 0.8011 | 79.66 | -0.47% | 1.39x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD | 48562.8 | 72.38 | -0.12% | 0.48x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 5 | GBP/USD | 1.27945 | 72.33 | -0.01% | 4.59x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 6 | SOL/USD | 60.05 | 61.15 | -0.38% | 0.84x | WEAK 36/100 | HIGH 68/100 | Watch |
| 7 | ALGO/USD | 0.11154 | 60.59 | +0.37% | 0.59x | MODERATE 55/100 | VERY_HIGH 76/100 | Watch |
| 8 | ETH/USD | 1543.81 | 59.33 | -0.19% | 0.65x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 9 | VVV/USD | 33.211 | 59.02 | -0.10% | 0.15x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 10 | XLM/USD | 0.11779 | 58.61 | -0.37% | 0.86x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 11 | CC/USD | 0.08182 | 58.20 | -0.29% | 1.04x | WEAK 39/100 | VERY_HIGH 73/100 | Watch |
| 12 | VIRTUAL/USD | 0.3276 | 57.08 | -0.70% | 0.22x | WEAK 29/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD | 0.00039513 | 68.53 | +0.33% | 1.07x | 3135 | MODERATE 59/100 | EXTREME 86/100 | Do nothing |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
