# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T21:28:57.764714+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46311981747
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** e2e71b023859735369f6693f730aefc5ccf226ae (atomic ledger/results publication)
**Ledger generation:** 2355 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PONS/USD | 0.117 | 85.346 | 72.035 | +9.96% | -0.34% | 11.08x | 8.5 | 2026-11-29T21:28:49.251053+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | HYPE/USD | 64.36 | 84.140 | 72.526 | +2.61% | -0.68% | 3.18x | 1.6 | 2026-11-29T21:28:49.251053+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 735 | 77.606 | 66.605 | +2.19% | -0.59% | 2.40x | 7.5 | 2026-11-29T21:28:49.251053+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 4 | DRV/USD | 0.37348 | 76.906 | 66.391 | +7.98% | +0.36% | 1.87x | 23.8 | 2026-11-29T21:28:49.251053+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.05486 | 74.972 | 81.501 | +4.18% | -0.47% | 0.58x | 5.5 | 2026-11-29T21:28:49.251053+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | TAO/USD | 183.875 | 74.386 | 61.159 | +1.14% | -0.35% | 3.70x | 3.6 | 2026-11-29T21:28:49.251053+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XBT/USD | 59632.8 | 71.942 | 58.645 | +0.52% | -0.34% | 21.46x | 0.0 | 2026-11-29T21:28:49.251053+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SOL/USD | 70.95 | 71.586 | 58.963 | +0.67% | -0.48% | 5.30x | 1.4 | 2026-11-29T21:28:49.251053+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 9 | TRUST/USD | 0.05037 | 70.271 | 67.906 | +7.61% | -1.63% | 2.05x | 15.9 | 2026-11-29T21:28:49.251053+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 10 | XDG/USD | 0.0571197 | 70.171 | 56.183 | +0.73% | -0.20% | 5.37x | 1.0 | 2026-11-29T21:28:49.251053+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 11 | LINK/USD | 9.12408 | 61.025 | 47.733 | +0.93% | -0.34% | 9.09x | 6.0 | 2026-11-29T21:28:49.251053+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ZRO/USD | 1.124 | 59.173 | 69.987 | +6.04% | -0.62% | 0.23x | 17.8 | 2026-11-29T21:28:49.251053+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 81.501 | 0.05486 | -0.47% | 0.58x |
| 2 | HYPE/USD | 72.526 | 64.36 | -0.68% | 3.18x |
| 3 | PONS/USD | 72.035 | 0.117 | -0.34% | 11.08x |
| 4 | ZRO/USD | 69.987 | 1.124 | -0.62% | 0.23x |
| 5 | TRUST/USD | 67.906 | 0.05037 | -1.63% | 2.05x |
| 6 | ZEC/USD | 66.605 | 735 | -0.59% | 2.40x |
| 7 | DRV/USD | 66.391 | 0.37348 | +0.36% | 1.87x |
| 8 | TAO/USD | 61.159 | 183.875 | -0.35% | 3.70x |
| 9 | SOL/USD | 58.963 | 70.95 | -0.48% | 5.30x |
| 10 | XBT/USD | 58.645 | 59632.8 | -0.34% | 21.46x |
| 11 | XDG/USD | 56.183 | 0.0571197 | -0.20% | 5.37x |
| 12 | LINK/USD | 47.733 | 9.12408 | -0.34% | 9.09x |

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

- Persisted scans: 2355; predictions: 20673; observations: 1426609.
- Matured sampled outcomes across 1/6/24/48h: 52611; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 170 (sampled only; not a success-rate estimate).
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

**Writer:** 46311981747 · **Generation:** 2355 · **Legacy run:** 46311981747
**Main quote time:** 2026-11-29T21:28:57.764714+00:00 · **Legacy report time:** 2026-11-29T21:29:50.477538+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD | 0.117 | 85.35 | -0.34% | 11.08x | STRONG 73/100 | VERY_HIGH 73/100 | Watch |
| 2 | HYPE/USD | 64.36 | 84.14 | -0.68% | 3.18x | STRONG 72/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 735 | 77.61 | -0.59% | 2.40x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 4 | DRV/USD ⭐ | 0.37348 | 76.91 | +0.36% | 1.87x | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 5 | NIGHT/USD | 0.05486 | 74.97 | -0.47% | 0.58x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 6 | TAO/USD | 183.875 | 74.39 | -0.35% | 3.70x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 7 | XBT/USD | 59632.8 | 71.94 | -0.34% | 21.46x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 8 | SOL/USD | 70.95 | 71.59 | -0.48% | 5.30x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 9 | TRUST/USD | 0.05037 | 70.27 | -1.63% | 2.05x | MODERATE 60/100 | VERY_HIGH 83/100 | Do nothing |
| 10 | XDG/USD | 0.0571197 | 70.17 | -0.20% | 5.37x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 11 | LINK/USD | 9.12408 | 61.02 | -0.34% | 9.09x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 12 | ZRO/USD | 1.124 | 59.17 | -0.62% | 0.23x | WEAK 30/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DRV/USD ⭐ | 0.37348 | 76.55 | +0.36% | 1.87x | 3172 | STRONG 88/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** DRV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
