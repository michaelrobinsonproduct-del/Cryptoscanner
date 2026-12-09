# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T16:09:29.229908+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48344374736
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** db525c106a6f4f88cd0226e53e6a8628e77ed6f4 (atomic ledger/results publication)
**Ledger generation:** 3562 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 63.79 | 114.685 | 98.432 | +7.54% | +0.25% | 4.93x | 3.1 | 2026-12-09T16:09:20.985606+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | LINK/USD | 7.59463 | 97.156 | 83.101 | +4.52% | -0.19% | 2.88x | 7.1 | 2026-12-09T16:09:20.985606+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1524.42 | 95.394 | 99.967 | +6.72% | -0.19% | 0.64x | 0.1 | 2026-12-09T16:09:20.985606+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | XBT/USD | 50603 | 94.643 | 99.990 | +7.00% | +0.04% | 0.45x | 0.0 | 2026-12-09T16:09:20.985606+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | LTC/USD | 36.44 | 90.448 | 82.306 | +4.29% | +0.33% | 1.65x | 5.5 | 2026-12-09T16:09:20.985606+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XRP/USD | 0.82046 | 83.379 | 83.303 | +4.05% | -0.23% | 1.12x | 0.1 | 2026-12-09T16:09:20.985606+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 7 | SOL/USD | 62.41 | 80.429 | 86.219 | +4.57% | -0.11% | 0.48x | 1.6 | 2026-12-09T16:09:20.985606+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | AAVE/USD | 92.45 | 78.273 | 74.472 | +4.45% | -0.78% | 1.77x | 4.3 | 2026-12-09T16:09:20.985606+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ADA/USD | 0.131942 | 76.958 | 77.175 | +3.47% | -0.03% | 0.99x | 4.2 | 2026-12-09T16:09:20.985606+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ZEC/USD | 776.61 | 75.806 | 59.139 | +0.90% | +0.33% | 3.41x | 4.3 | 2026-12-09T16:09:20.985606+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | XDG/USD | 0.0501951 | 75.761 | 78.830 | +3.44% | +0.09% | 0.65x | 0.5 | 2026-12-09T16:09:20.985606+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TAO/USD | 153.6841 | 68.095 | 72.678 | +2.87% | -0.10% | 0.59x | 4.9 | 2026-12-09T16:09:20.985606+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.990 | 50603 | +0.04% | 0.45x |
| 2 | ETH/USD | 99.967 | 1524.42 | -0.19% | 0.64x |
| 3 | HYPE/USD | 98.432 | 63.79 | +0.25% | 4.93x |
| 4 | SOL/USD | 86.219 | 62.41 | -0.11% | 0.48x |
| 5 | XRP/USD | 83.303 | 0.82046 | -0.23% | 1.12x |
| 6 | LINK/USD | 83.101 | 7.59463 | -0.19% | 2.88x |
| 7 | LTC/USD | 82.306 | 36.44 | +0.33% | 1.65x |
| 8 | XDG/USD | 78.830 | 0.0501951 | +0.09% | 0.65x |
| 9 | ADA/USD | 77.175 | 0.131942 | -0.03% | 0.99x |
| 10 | AAVE/USD | 74.472 | 92.45 | -0.78% | 1.77x |
| 11 | TAO/USD | 72.678 | 153.6841 | -0.10% | 0.59x |
| 12 | ZEC/USD | 59.139 | 776.61 | +0.33% | 3.41x |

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

- Persisted scans: 3562; predictions: 33472; observations: 2158649.
- Matured sampled outcomes across 1/6/24/48h: 94003; gap abstentions: 36265. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48344374736 · **Generation:** 3562 · **Legacy run:** 48344374736
**Main quote time:** 2026-12-09T16:09:29.229908+00:00 · **Legacy report time:** 2026-12-09T16:09:55.521447+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63.79 | 114.68 | +0.25% | 4.93x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LINK/USD | 7.59463 | 97.16 | -0.19% | 2.88x | STRONG 79/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1524.42 | 95.39 | -0.19% | 0.64x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 4 | XBT/USD | 50603 | 94.64 | +0.04% | 0.45x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 5 | LTC/USD ⭐ | 36.44 | 90.45 | +0.33% | 1.65x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XRP/USD | 0.82046 | 83.38 | -0.23% | 1.12x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 7 | SOL/USD | 62.41 | 80.43 | -0.11% | 0.48x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 8 | AAVE/USD | 92.45 | 78.27 | -0.78% | 1.77x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 9 | ADA/USD | 0.131942 | 76.96 | -0.03% | 0.99x | WEAK 43/100 | HIGH 68/100 | Watch |
| 10 | ZEC/USD | 776.61 | 75.81 | +0.33% | 3.41x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 11 | XDG/USD | 0.0501951 | 75.76 | +0.09% | 0.65x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 12 | TAO/USD | 153.6841 | 68.10 | -0.10% | 0.59x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63.75 | 100.00 | +0.25% | 4.93x | 16715 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 36.4 | 92.60 | +0.33% | 1.65x | 13609 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | AVAX/USD | 5.893 | 78.13 | +0.20% | 1.85x | 2949 | STRONG 84/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
