# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T09:50:12.340178+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49767145204
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 00aae78e65fa8e3f1dea6f0c7b292ed3c8eb658d (atomic ledger/results publication)
**Ledger generation:** 4366 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.8179 | 86.560 | 69.965 | +7.90% | +0.32% | 4.39x | 18.4 | 2026-12-16T09:50:04.363749+00:00 | Not calibrated | STRONG 93/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 23.996 | 75.927 | 77.306 | +4.25% | +0.25% | 0.74x | 3.3 | 2026-12-16T09:50:04.363749+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | LTC/USD | 41.55 | 72.316 | 68.795 | +2.31% | -0.72% | 1.71x | 4.8 | 2026-12-16T09:50:04.363749+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XMR/USD | 354.25 | 71.689 | 64.758 | +1.41% | -0.16% | 1.77x | 0.3 | 2026-12-16T09:50:04.363749+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 5 | HYPE/USD | 63.36 | 71.294 | 68.430 | +2.14% | -0.36% | 1.47x | 3.2 | 2026-12-16T09:50:04.363749+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 6 | DOT/USD | 0.5424 | 62.885 | 47.516 | +1.65% | +0.07% | 12.15x | 1.8 | 2026-12-16T09:50:04.363749+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 7 | TRX/USD | 0.281401 | 62.059 | 47.029 | +0.95% | +0.01% | 2.70x | 1.0 | 2026-12-16T09:50:04.363749+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SOL/USD | 55.22 | 60.821 | 59.202 | +0.73% | +0.02% | 1.15x | 1.8 | 2026-12-16T09:50:04.363749+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ZBCN/USD | 0.001501 | 56.937 | 62.393 | +7.68% | -0.27% | 0.59x | 33.4 | 2026-12-16T09:50:04.363749+00:00 | Not calibrated | WEAK 23/100 | EXTREME 93/100 | Do nothing | WATCH |
| 10 | ENA/USD | 0.0969 | 50.082 | 35.082 | +0.52% | +0.00% | 7.74x | 20.7 | 2026-12-16T09:50:04.363749+00:00 | Not calibrated | MODERATE 60/100 | HIGH 67/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.509e-06 | 48.238 | 52.577 | +1.50% | -0.45% | 0.79x | 2.9 | 2026-12-16T09:50:04.363749+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | AVAX/USD | 5.593 | 47.378 | 49.621 | +1.88% | +0.07% | 0.74x | 3.6 | 2026-12-16T09:50:04.363749+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 77.306 | 23.996 | +0.25% | 0.74x |
| 2 | TRUMP/USD | 69.965 | 0.8179 | +0.32% | 4.39x |
| 3 | LTC/USD | 68.795 | 41.55 | -0.72% | 1.71x |
| 4 | HYPE/USD | 68.430 | 63.36 | -0.36% | 1.47x |
| 5 | XMR/USD | 64.758 | 354.25 | -0.16% | 1.77x |
| 6 | ZBCN/USD | 62.393 | 0.001501 | -0.27% | 0.59x |
| 7 | SOL/USD | 59.202 | 55.22 | +0.02% | 1.15x |
| 8 | PEPE/USD | 52.577 | 3.509e-06 | -0.45% | 0.79x |
| 9 | AVAX/USD | 49.621 | 5.593 | +0.07% | 0.74x |
| 10 | DOT/USD | 47.516 | 0.5424 | +0.07% | 12.15x |
| 11 | TRX/USD | 47.029 | 0.281401 | +0.01% | 2.70x |
| 12 | ENA/USD | 35.082 | 0.0969 | +0.00% | 7.74x |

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

- Persisted scans: 4366; predictions: 42286; observations: 2639629.
- Matured sampled outcomes across 1/6/24/48h: 124265; gap abstentions: 39628. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49767145204 · **Generation:** 4366 · **Legacy run:** 49767145204
**Main quote time:** 2026-12-16T09:50:12.340178+00:00 · **Legacy report time:** 2026-12-16T09:50:49.417423+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.8179 | 86.56 | +0.32% | 4.39x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | VVV/USD | 23.996 | 75.93 | +0.25% | 0.74x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 3 | LTC/USD | 41.55 | 72.32 | -0.72% | 1.71x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 4 | XMR/USD | 354.25 | 71.69 | -0.16% | 1.77x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 5 | HYPE/USD | 63.36 | 71.29 | -0.36% | 1.47x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 6 | DOT/USD | 0.5424 | 62.88 | +0.07% | 12.15x | STRONG 76/100 | HIGH 55/100 | Watch |
| 7 | TRX/USD | 0.281401 | 62.06 | +0.01% | 2.70x | STRONG 76/100 | HIGH 55/100 | Watch |
| 8 | SOL/USD | 55.22 | 60.82 | +0.02% | 1.15x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 9 | ZBCN/USD | 0.001501 | 56.94 | -0.27% | 0.59x | WEAK 23/100 | EXTREME 93/100 | Do nothing |
| 10 | ENA/USD | 0.0969 | 50.08 | +0.00% | 7.74x | MODERATE 60/100 | HIGH 67/100 | Watch |
| 11 | PEPE/USD | 3.509e-06 | 48.24 | -0.45% | 0.79x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 12 | AVAX/USD | 5.593 | 47.38 | +0.07% | 0.74x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.8184 | 81.45 | +0.32% | 4.39x | 5301 | STRONG 96/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
