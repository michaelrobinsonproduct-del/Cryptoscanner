# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T06:37:53.769140+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52069047545
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9dc123c43c13b710f33ba1acc5ff879707429cc0 (atomic ledger/results publication)
**Ledger generation:** 5547 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06648 | 92.587 | 70.504 | +8.97% | +3.64% | 1.39x | 24.1 | 2026-12-27T06:37:46.108667+00:00 | Not calibrated | STRONG 81/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | ZEC/USD | 810.16 | 74.409 | 58.950 | +0.81% | +0.09% | 4.15x | 3.5 | 2026-12-27T06:37:46.108667+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XMR/USD | 391.38 | 52.619 | 56.016 | +0.58% | -0.01% | 0.67x | 6.1 | 2026-12-27T06:37:46.108667+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | SOL/USD | 60.07 | 49.944 | 55.920 | +0.25% | +0.08% | 0.36x | 1.7 | 2026-12-27T06:37:46.108667+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03903 | 47.378 | 49.119 | +1.80% | -0.05% | 0.85x | 5.1 | 2026-12-27T06:37:46.108667+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | ALGO/USD | 0.10789 | 46.069 | 47.811 | +1.63% | +0.20% | 0.73x | 8.3 | 2026-12-27T06:37:46.108667+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | RIVER/USD | 1.2456 | 45.800 | 48.835 | +2.94% | -1.07% | 1.23x | 8.0 | 2026-12-27T06:37:46.108667+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.09095 | 41.589 | 36.346 | +0.74% | +0.70% | 1.18x | 6.6 | 2026-12-27T06:37:46.108667+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 9 | DGAI/USD | 0.6938 | 41.373 | 40.322 | +0.68% | +0.17% | 1.02x | 15.1 | 2026-12-27T06:37:46.108667+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 10 | UNI/USD | 4.5768 | 39.084 | 42.077 | +0.72% | +0.65% | 0.38x | 4.8 | 2026-12-27T06:37:46.108667+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | GWEI/USD | 0.016526 | 20.480 | 24.780 | +0.74% | +0.02% | 0.56x | 24.2 | 2026-12-27T06:37:46.108667+00:00 | Not calibrated | WEAK 20/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 70.504 | 0.06648 | +3.64% | 1.39x |
| 2 | ZEC/USD | 58.950 | 810.16 | +0.09% | 4.15x |
| 3 | XMR/USD | 56.016 | 391.38 | -0.01% | 0.67x |
| 4 | SOL/USD | 55.920 | 60.07 | +0.08% | 0.36x |
| 5 | NIGHT/USD | 49.119 | 0.03903 | -0.05% | 0.85x |
| 6 | RIVER/USD | 48.835 | 1.2456 | -1.07% | 1.23x |
| 7 | ALGO/USD | 47.811 | 0.10789 | +0.20% | 0.73x |
| 8 | UNI/USD | 42.077 | 4.5768 | +0.65% | 0.38x |
| 9 | DGAI/USD | 40.322 | 0.6938 | +0.17% | 1.02x |
| 10 | CC/USD | 36.346 | 0.09095 | +0.70% | 1.18x |
| 11 | GWEI/USD | 24.780 | 0.016526 | +0.02% | 0.56x |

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

- Persisted scans: 5547; predictions: 53443; observations: 3349684.
- Matured sampled outcomes across 1/6/24/48h: 162107; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52069047545 · **Generation:** 5547 · **Legacy run:** 52069047545
**Main quote time:** 2026-12-27T06:37:53.769140+00:00 · **Legacy report time:** 2026-12-27T06:38:18.690623+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06648 | 92.59 | +3.64% | 1.39x | STRONG 91/100 | VERY_HIGH 77/100 | Watch |
| 2 | ZEC/USD ⭐ | 810.16 | 74.41 | +0.09% | 4.15x | STRONG 92/100 | HIGH 55/100 | Watch |
| 3 | XMR/USD | 391.38 | 52.62 | -0.01% | 0.67x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | SOL/USD | 60.07 | 49.94 | +0.08% | 0.36x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 5 | NIGHT/USD | 0.03903 | 47.38 | -0.05% | 0.85x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 6 | ALGO/USD | 0.10789 | 46.07 | +0.20% | 0.73x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 7 | RIVER/USD | 1.2456 | 45.80 | -1.07% | 1.23x | WEAK 33/100 | VERY_HIGH 77/100 | Do nothing |
| 8 | CC/USD ⭐ | 0.09095 | 41.59 | +0.70% | 1.18x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 9 | DGAI/USD ⭐ | 0.6938 | 41.37 | +0.17% | 1.02x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 10 | UNI/USD | 4.5768 | 39.08 | +0.65% | 0.38x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 11 | GWEI/USD | 0.016526 | 20.48 | +0.02% | 0.56x | WEAK 20/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06666 | 84.09 | +3.64% | 1.39x | 6101 | STRONG 87/100 | VERY_HIGH 77/100 | Watch |
| 2 | ZEC/USD ⭐ | 810.11 | 58.82 | +0.09% | 4.15x | 14151 | STRONG 84/100 | HIGH 55/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.69466 | 40.16 | +0.17% | 1.02x | 36429 | MODERATE 50/100 | HIGH 68/100 | Watch |
| 4 | CC/USD ⭐ | 0.09092 | 39.97 | +0.70% | 1.18x | 5589 | MODERATE 65/100 | HIGH 67/100 | Watch |

**Same-run overlap:** STRK/USD, ZEC/USD, CC/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
