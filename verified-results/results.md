# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T06:53:16.683745+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47766848304
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** bbe5919a802b70e168b5f2ec1527f06a039617ea (atomic ledger/results publication)
**Ledger generation:** 3355 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1490.72 | 90.020 | 84.332 | +4.20% | +0.26% | 1.44x | 0.1 | 2026-12-07T06:53:07.366293+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.635e-06 | 89.788 | 78.759 | +3.59% | -0.36% | 2.28x | 2.8 | 2026-12-07T06:53:07.366293+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 48203.4 | 89.738 | 82.419 | +3.92% | +0.54% | 1.46x | 0.0 | 2026-12-07T06:53:07.366293+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 4 | VVV/USD | 24.957 | 88.304 | 87.597 | +6.35% | -0.19% | 1.16x | 9.6 | 2026-12-07T06:53:07.366293+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XRP/USD | 0.79231 | 87.069 | 75.968 | +3.00% | +0.02% | 2.10x | 0.1 | 2026-12-07T06:53:07.366293+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ADA/USD | 0.130199 | 77.177 | 60.419 | +1.02% | +0.35% | 3.05x | 3.4 | 2026-12-07T06:53:07.366293+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XDG/USD | 0.0500577 | 70.889 | 70.025 | +2.16% | -0.06% | 1.11x | 0.2 | 2026-12-07T06:53:07.366293+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 8 | TAO/USD | 157.6906 | 70.049 | 63.926 | +1.63% | +0.47% | 1.38x | 4.9 | 2026-12-07T06:53:07.366293+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 9 | INJ/USD | 5.328 | 68.626 | 53.345 | +0.30% | +0.06% | 15.30x | 7.5 | 2026-12-07T06:53:07.366293+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 10 | LTC/USD | 35.24 | 67.498 | 64.884 | +1.61% | +0.63% | 0.95x | 2.8 | 2026-12-07T06:53:07.366293+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 11 | PEARL/USD | 1.4315 | 67.313 | 55.305 | +3.06% | -0.60% | 4.93x | 0.7 | 2026-12-07T06:53:07.366293+00:00 | Not calibrated | MODERATE 64/100 | HIGH 66/100 | Watch | WATCH |
| 12 | XMR/USD | 305.5 | 66.411 | 67.471 | +2.44% | +0.31% | 0.74x | 9.2 | 2026-12-07T06:53:07.366293+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 87.597 | 24.957 | -0.19% | 1.16x |
| 2 | ETH/USD | 84.332 | 1490.72 | +0.26% | 1.44x |
| 3 | XBT/USD | 82.419 | 48203.4 | +0.54% | 1.46x |
| 4 | PEPE/USD | 78.759 | 3.635e-06 | -0.36% | 2.28x |
| 5 | XRP/USD | 75.968 | 0.79231 | +0.02% | 2.10x |
| 6 | XDG/USD | 70.025 | 0.0500577 | -0.06% | 1.11x |
| 7 | XMR/USD | 67.471 | 305.5 | +0.31% | 0.74x |
| 8 | LTC/USD | 64.884 | 35.24 | +0.63% | 0.95x |
| 9 | TAO/USD | 63.926 | 157.6906 | +0.47% | 1.38x |
| 10 | ADA/USD | 60.419 | 0.130199 | +0.35% | 3.05x |
| 11 | PEARL/USD | 55.305 | 1.4315 | -0.60% | 4.93x |
| 12 | INJ/USD | 53.345 | 5.328 | +0.06% | 15.30x |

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

- Persisted scans: 3355; predictions: 31184; observations: 2034904.
- Matured sampled outcomes across 1/6/24/48h: 88225; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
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

**Writer:** 47766848304 · **Generation:** 3355 · **Legacy run:** 47766848304
**Main quote time:** 2026-12-07T06:53:16.683745+00:00 · **Legacy report time:** 2026-12-07T06:53:55.689831+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1490.72 | 90.02 | +0.26% | 1.44x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | PEPE/USD | 3.635e-06 | 89.79 | -0.36% | 2.28x | STRONG 75/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD ⭐ | 48203.4 | 89.74 | +0.54% | 1.46x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | VVV/USD | 24.957 | 88.30 | -0.19% | 1.16x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 5 | XRP/USD | 0.79231 | 87.07 | +0.02% | 2.10x | STRONG 89/100 | HIGH 55/100 | Watch |
| 6 | ADA/USD | 0.130199 | 77.18 | +0.35% | 3.05x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 7 | XDG/USD | 0.0500577 | 70.89 | -0.06% | 1.11x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 8 | TAO/USD | 157.6906 | 70.05 | +0.47% | 1.38x | STRONG 80/100 | HIGH 55/100 | Watch |
| 9 | INJ/USD | 5.328 | 68.63 | +0.06% | 15.30x | STRONG 79/100 | HIGH 55/100 | Watch |
| 10 | LTC/USD | 35.24 | 67.50 | +0.63% | 0.95x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 11 | PEARL/USD | 1.4315 | 67.31 | -0.60% | 4.93x | MODERATE 64/100 | HIGH 66/100 | Watch |
| 12 | XMR/USD | 305.5 | 66.41 | +0.31% | 0.74x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1490.24 | 100.00 | +0.26% | 1.44x | 55995 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD ⭐ | 48190.3 | 100.00 | +0.54% | 1.46x | 193157 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | AKE/USD | 0.00052557 | 76.95 | +1.54% | 1.15x | 6960 | MODERATE 58/100 | VERY_HIGH 79/100 | Watch |
| 4 | SHX/USD | 0.003154 | 70.81 | +0.41% | 1.16x | 2419 | MODERATE 60/100 | EXTREME 86/100 | Do nothing |

**Same-run overlap:** ETH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
