# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T16:30:36.155944+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49133833105
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 02dbc3277f788f8a9e4be0d4b5709adddce92a24 (atomic ledger/results publication)
**Ledger generation:** 4021 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.22 | 87.189 | 76.970 | +3.26% | -0.18% | 2.11x | 1.6 | 2026-12-13T16:30:29.558862+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 2 | UNI/USD | 3.9529 | 82.329 | 67.544 | +4.39% | -0.04% | 5.25x | 6.8 | 2026-12-13T16:30:29.558862+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PIEVERSE/USD | 4.7667 | 80.568 | 69.975 | +11.68% | -0.88% | 4.22x | 15.1 | 2026-12-13T16:30:29.558862+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.672e-06 | 77.328 | 61.373 | +3.88% | +0.19% | 14.52x | 5.5 | 2026-12-13T16:30:29.558862+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ETH/USD | 1474.7 | 76.054 | 62.171 | +1.18% | -0.22% | 3.43x | 2.2 | 2026-12-13T16:30:29.558862+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.78184 | 64.341 | 58.813 | +0.60% | -0.05% | 1.58x | 0.8 | 2026-12-13T16:30:29.558862+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ZEC/USD | 722.84 | 60.333 | 61.947 | +1.24% | -0.63% | 1.15x | 3.5 | 2026-12-13T16:30:29.558862+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.5029 | 58.348 | 61.607 | +1.20% | -0.33% | 0.84x | 3.6 | 2026-12-13T16:30:29.558862+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | VVV/USD | 23.061 | 57.335 | 61.091 | +3.56% | -0.60% | 0.92x | 7.4 | 2026-12-13T16:30:29.558862+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | SOL/USD | 57.45 | 54.306 | 58.544 | +0.63% | -0.29% | 0.72x | 1.7 | 2026-12-13T16:30:29.558862+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | SUI/USD | 0.5799 | 52.944 | 38.719 | +0.26% | -0.15% | 4.27x | 1.7 | 2026-12-13T16:30:29.558862+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 12 | LIGHTER/USD | 2.092 | 51.647 | 58.921 | +5.07% | -0.05% | 0.30x | 19.1 | 2026-12-13T16:30:29.558862+00:00 | Not calibrated | WEAK 26/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 76.970 | 61.22 | -0.18% | 2.11x |
| 2 | PIEVERSE/USD | 69.975 | 4.7667 | -0.88% | 4.22x |
| 3 | UNI/USD | 67.544 | 3.9529 | -0.04% | 5.25x |
| 4 | ETH/USD | 62.171 | 1474.7 | -0.22% | 3.43x |
| 5 | ZEC/USD | 61.947 | 722.84 | -0.63% | 1.15x |
| 6 | NEAR/USD | 61.607 | 2.5029 | -0.33% | 0.84x |
| 7 | PEPE/USD | 61.373 | 3.672e-06 | +0.19% | 14.52x |
| 8 | VVV/USD | 61.091 | 23.061 | -0.60% | 0.92x |
| 9 | LIGHTER/USD | 58.921 | 2.092 | -0.05% | 0.30x |
| 10 | XRP/USD | 58.813 | 0.78184 | -0.05% | 1.58x |
| 11 | SOL/USD | 58.544 | 57.45 | -0.29% | 0.72x |
| 12 | SUI/USD | 38.719 | 0.5799 | -0.15% | 4.27x |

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

- Persisted scans: 4021; predictions: 38480; observations: 2432998.
- Matured sampled outcomes across 1/6/24/48h: 113083; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 960 (sampled only; not a success-rate estimate).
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

**Writer:** 49133833105 · **Generation:** 4021 · **Legacy run:** 49133833105
**Main quote time:** 2026-12-13T16:30:36.155944+00:00 · **Legacy report time:** 2026-12-13T16:31:16.332625+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 61.22 | 87.19 | -0.18% | 2.11x | STRONG 74/100 | HIGH 61/100 | Watch |
| 2 | UNI/USD | 3.9529 | 82.33 | -0.04% | 5.25x | STRONG 71/100 | HIGH 61/100 | Watch |
| 3 | PIEVERSE/USD | 4.7667 | 80.57 | -0.88% | 4.22x | MODERATE 65/100 | VERY_HIGH 72/100 | Watch |
| 4 | PEPE/USD ⭐ | 3.672e-06 | 77.33 | +0.19% | 14.52x | STRONG 94/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD | 1474.7 | 76.05 | -0.22% | 3.43x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.78184 | 64.34 | -0.05% | 1.58x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 7 | ZEC/USD | 722.84 | 60.33 | -0.63% | 1.15x | WEAK 40/100 | HIGH 68/100 | Watch |
| 8 | NEAR/USD | 2.5029 | 58.35 | -0.33% | 0.84x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 9 | VVV/USD | 23.061 | 57.34 | -0.60% | 0.92x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 10 | SOL/USD | 57.45 | 54.31 | -0.29% | 0.72x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | SUI/USD | 0.5799 | 52.94 | -0.15% | 4.27x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 12 | LIGHTER/USD | 2.092 | 51.65 | -0.05% | 0.30x | WEAK 26/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.668e-06 | 89.37 | +0.19% | 14.52x | 2631 | STRONG 100/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
