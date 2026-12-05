# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T20:05:49.043577+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47562728832
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 908ab58ae34fd1d0ed9baf3e71b3698634170317 (atomic ledger/results publication)
**Ledger generation:** 3161 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 2.977e-06 | 99.834 | 94.950 | +7.05% | +1.26% | 0.86x | 10.1 | 2026-12-05T20:05:41.470473+00:00 | Not calibrated | STRONG 75/100 | HIGH 68/100 | Watch | WATCH |
| 2 | VVV/USD | 23.647 | 90.791 | 90.685 | +9.38% | +1.49% | 0.27x | 18.6 | 2026-12-05T20:05:41.470473+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ENA/USD | 0.0879 | 89.986 | 67.480 | +3.41% | +1.50% | 2.85x | 22.8 | 2026-12-05T20:05:41.470473+00:00 | Not calibrated | STRONG 90/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | TRUMP/USD | 0.7467 | 83.541 | 78.070 | +8.34% | +1.46% | 0.82x | 6.7 | 2026-12-05T20:05:41.470473+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 5 | XLM/USD | 0.107739 | 82.155 | 79.789 | +3.85% | +0.64% | 0.92x | 4.4 | 2026-12-05T20:05:41.470473+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 6 | HBAR/USD | 0.04542 | 77.240 | 75.060 | +3.18% | +0.33% | 1.05x | 4.4 | 2026-12-05T20:05:41.470473+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 7 | AUD/USD | 0.65815 | 71.214 | 55.788 | +0.30% | +0.09% | 28.31x | 2.6 | 2026-12-05T20:05:41.470473+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PI/USD | 0.04783 | 66.296 | 60.005 | +5.07% | +0.97% | 1.14x | 12.6 | 2026-12-05T20:05:41.470473+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 9 | CC/USD | 0.06555 | 57.585 | 57.295 | +1.55% | +0.21% | 0.92x | 7.6 | 2026-12-05T20:05:41.470473+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 10 | FIL/USD | 0.3992 | 43.481 | 41.049 | +0.55% | +0.94% | 0.78x | 10.0 | 2026-12-05T20:05:41.470473+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 11 | PONS/USD | 0.0807 | 42.731 | 37.490 | +1.77% | +1.51% | 0.77x | 12.4 | 2026-12-05T20:05:41.470473+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 12 | TIA/USD | 0.2335 | 42.484 | 32.993 | +0.34% | +1.08% | 1.41x | 8.6 | 2026-12-05T20:05:41.470473+00:00 | Not calibrated | MODERATE 66/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 94.950 | 2.977e-06 | +1.26% | 0.86x |
| 2 | VVV/USD | 90.685 | 23.647 | +1.49% | 0.27x |
| 3 | XLM/USD | 79.789 | 0.107739 | +0.64% | 0.92x |
| 4 | TRUMP/USD | 78.070 | 0.7467 | +1.46% | 0.82x |
| 5 | HBAR/USD | 75.060 | 0.04542 | +0.33% | 1.05x |
| 6 | ENA/USD | 67.480 | 0.0879 | +1.50% | 2.85x |
| 7 | PI/USD | 60.005 | 0.04783 | +0.97% | 1.14x |
| 8 | CC/USD | 57.295 | 0.06555 | +0.21% | 0.92x |
| 9 | AUD/USD | 55.788 | 0.65815 | +0.09% | 28.31x |
| 10 | FIL/USD | 41.049 | 0.3992 | +0.94% | 0.78x |
| 11 | PONS/USD | 37.490 | 0.0807 | +1.51% | 0.77x |
| 12 | TIA/USD | 32.993 | 0.2335 | +1.08% | 1.41x |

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

- Persisted scans: 3161; predictions: 28895; observations: 1917073.
- Matured sampled outcomes across 1/6/24/48h: 80351; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 432 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47562728832 · **Generation:** 3161 · **Legacy run:** 47562728832
**Main quote time:** 2026-12-05T20:05:49.043577+00:00 · **Legacy report time:** 2026-12-05T20:06:21.562882+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 2.977e-06 | 99.83 | +1.26% | 0.86x | STRONG 75/100 | HIGH 68/100 | Watch |
| 2 | VVV/USD | 23.647 | 90.79 | +1.49% | 0.27x | STRONG 70/100 | VERY_HIGH 76/100 | Watch |
| 3 | ENA/USD ⭐ | 0.0879 | 89.99 | +1.50% | 2.85x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 4 | TRUMP/USD | 0.7467 | 83.54 | +1.46% | 0.82x | STRONG 72/100 | HIGH 67/100 | Watch |
| 5 | XLM/USD | 0.107739 | 82.16 | +0.64% | 0.92x | STRONG 71/100 | HIGH 62/100 | Watch |
| 6 | HBAR/USD ⭐ | 0.04542 | 77.24 | +0.33% | 1.05x | STRONG 84/100 | HIGH 62/100 | Watch |
| 7 | AUD/USD | 0.65815 | 71.21 | +0.09% | 28.31x | STRONG 81/100 | HIGH 55/100 | Watch |
| 8 | PI/USD ⭐ | 0.04783 | 66.30 | +0.97% | 1.14x | STRONG 73/100 | VERY_HIGH 80/100 | Watch |
| 9 | CC/USD | 0.06555 | 57.59 | +0.21% | 0.92x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 10 | FIL/USD | 0.3992 | 43.48 | +0.94% | 0.78x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 11 | PONS/USD | 0.0807 | 42.73 | +1.51% | 0.77x | MODERATE 46/100 | VERY_HIGH 80/100 | Watch |
| 12 | TIA/USD | 0.2335 | 42.48 | +1.08% | 1.41x | MODERATE 66/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.0878 | 88.43 | +1.50% | 2.85x | 11311 | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 2 | HBAR/USD ⭐ | 0.04547 | 79.53 | +0.33% | 1.05x | 35437 | STRONG 85/100 | HIGH 62/100 | Watch |
| 3 | PI/USD ⭐ | 0.04783 | 71.72 | +0.97% | 1.14x | 2373 | STRONG 76/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** ENA/USD, HBAR/USD, PI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
