# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T02:36:50.174808+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51883618079
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e1c67711829108126fc92e10e180479670e1c4db (atomic ledger/results publication)
**Ledger generation:** 5433 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 813.78 | 69.628 | 56.152 | +0.36% | -0.30% | 2.84x | 2.7 | 2026-12-26T02:36:41.846708+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 50010.4 | 62.028 | 57.034 | +0.29% | -0.02% | 1.51x | 0.0 | 2026-12-26T02:36:41.846708+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 3 | TAO/USD | 177.0251 | 58.090 | 59.732 | +1.90% | +0.55% | 0.56x | 5.8 | 2026-12-26T02:36:41.846708+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | CC/USD | 0.09028 | 51.085 | 52.719 | +1.77% | +0.26% | 0.71x | 1.1 | 2026-12-26T02:36:41.846708+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1307 | 50.952 | 37.097 | +0.62% | -0.23% | 3.66x | 15.3 | 2026-12-26T02:36:41.846708+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 6 | HBAR/USD | 0.04748 | 49.383 | 34.489 | +0.30% | -0.02% | 8.06x | 2.1 | 2026-12-26T02:36:41.846708+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.2723 | 45.051 | 48.160 | +0.69% | +0.01% | 0.68x | 4.0 | 2026-12-26T02:36:41.846708+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XMR/USD | 412.03 | 44.776 | 51.001 | +0.35% | -0.83% | 0.79x | 12.9 | 2026-12-26T02:36:41.846708+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 9 | FIGHT/USD | 0.02284 | 43.282 | 42.076 | +2.98% | +1.10% | 0.57x | 21.8 | 2026-12-26T02:36:41.846708+00:00 | Not calibrated | WEAK 42/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | VVV/USD | 32.856 | 35.341 | 42.597 | +1.27% | +0.22% | 0.16x | 8.8 | 2026-12-26T02:36:41.846708+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | CAP/USD | 0.106099 | 31.769 | 39.963 | +1.26% | -0.51% | 0.44x | 14.2 | 2026-12-26T02:36:41.846708+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 59.732 | 177.0251 | +0.55% | 0.56x |
| 2 | XBT/USD | 57.034 | 50010.4 | -0.02% | 1.51x |
| 3 | ZEC/USD | 56.152 | 813.78 | -0.30% | 2.84x |
| 4 | CC/USD | 52.719 | 0.09028 | +0.26% | 0.71x |
| 5 | XMR/USD | 51.001 | 412.03 | -0.83% | 0.79x |
| 6 | NEAR/USD | 48.160 | 2.2723 | +0.01% | 0.68x |
| 7 | VVV/USD | 42.597 | 32.856 | +0.22% | 0.16x |
| 8 | FIGHT/USD | 42.076 | 0.02284 | +1.10% | 0.57x |
| 9 | CAP/USD | 39.963 | 0.106099 | -0.51% | 0.44x |
| 10 | ENA/USD | 37.097 | 0.1307 | -0.23% | 3.66x |
| 11 | HBAR/USD | 34.489 | 0.04748 | -0.02% | 8.06x |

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

- Persisted scans: 5433; predictions: 52845; observations: 3280909.
- Matured sampled outcomes across 1/6/24/48h: 157991; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51883618079 · **Generation:** 5433 · **Legacy run:** 51883618079
**Main quote time:** 2026-12-26T02:36:50.174808+00:00 · **Legacy report time:** 2026-12-26T02:37:19.067557+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 813.78 | 69.63 | -0.30% | 2.84x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD | 50010.4 | 62.03 | -0.02% | 1.51x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 3 | TAO/USD | 177.0251 | 58.09 | +0.55% | 0.56x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 4 | CC/USD | 0.09028 | 51.08 | +0.26% | 0.71x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 5 | ENA/USD | 0.1307 | 50.95 | -0.23% | 3.66x | MODERATE 50/100 | HIGH 67/100 | Watch |
| 6 | HBAR/USD | 0.04748 | 49.38 | -0.02% | 8.06x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 7 | NEAR/USD | 2.2723 | 45.05 | +0.01% | 0.68x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 8 | XMR/USD | 412.03 | 44.78 | -0.83% | 0.79x | WEAK 22/100 | VERY_HIGH 74/100 | Do nothing |
| 9 | FIGHT/USD | 0.02284 | 43.28 | +1.10% | 0.57x | WEAK 42/100 | EXTREME 87/100 | Do nothing |
| 10 | VVV/USD | 32.856 | 35.34 | +0.22% | 0.16x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 11 | CAP/USD | 0.106099 | 31.77 | -0.51% | 0.44x | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
