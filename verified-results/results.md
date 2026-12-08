# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T22:09:44.217812+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48172312812
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f20f8798feb40a08e4e55510ad0fbe297d6af512 (atomic ledger/results publication)
**Ledger generation:** 3459 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 592; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 345.02 | 99.110 | 95.222 | +9.24% | -0.09% | 1.43x | 9.6 | 2026-12-08T22:09:37.385447+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 764.11 | 73.140 | 76.532 | +3.31% | -0.38% | 0.85x | 3.3 | 2026-12-08T22:09:37.385447+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 3 | HYPE/USD | 59.37 | 71.890 | 72.578 | +2.75% | -0.29% | 1.07x | 3.4 | 2026-12-08T22:09:37.385447+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ANTS/USD | 0.2952 | 68.406 | 73.295 | +7.15% | -0.71% | 0.86x | 10.2 | 2026-12-08T22:09:37.385447+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 5 | XRP/USD | 0.7904 | 65.761 | 58.140 | +0.46% | -0.15% | 1.83x | 0.1 | 2026-12-08T22:09:37.385447+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 6 | AVAX/USD | 5.694 | 65.350 | 52.365 | +2.28% | -0.40% | 19.11x | 5.3 | 2026-12-08T22:09:37.385447+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.936 | 63.786 | 53.946 | +0.29% | -1.03% | 7.91x | 6.1 | 2026-12-08T22:09:37.385447+00:00 | Not calibrated | MODERATE 62/100 | HIGH 65/100 | Watch | WATCH |
| 8 | SOL/USD | 59.78 | 63.785 | 62.218 | +1.15% | -0.17% | 1.24x | 1.7 | 2026-12-08T22:09:37.385447+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 9 | APE/USD | 0.04067 | 60.474 | 61.015 | +4.55% | +0.80% | 0.55x | 7.4 | 2026-12-08T22:09:37.385447+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.705e-06 | 58.278 | 67.963 | +3.20% | -1.30% | 0.68x | 2.7 | 2026-12-08T22:09:37.385447+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | LTC/USD | 35.25 | 51.546 | 57.977 | +0.63% | -0.14% | 0.43x | 2.8 | 2026-12-08T22:09:37.385447+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | QNT/USD | 119.8 | 43.159 | 45.154 | +1.22% | +0.13% | 0.73x | 5.0 | 2026-12-08T22:09:37.385447+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 95.222 | 345.02 | -0.09% | 1.43x |
| 2 | ZEC/USD | 76.532 | 764.11 | -0.38% | 0.85x |
| 3 | ANTS/USD | 73.295 | 0.2952 | -0.71% | 0.86x |
| 4 | HYPE/USD | 72.578 | 59.37 | -0.29% | 1.07x |
| 5 | PEPE/USD | 67.963 | 3.705e-06 | -1.30% | 0.68x |
| 6 | SOL/USD | 62.218 | 59.78 | -0.17% | 1.24x |
| 7 | APE/USD | 61.015 | 0.04067 | +0.80% | 0.55x |
| 8 | XRP/USD | 58.140 | 0.7904 | -0.15% | 1.83x |
| 9 | LTC/USD | 57.977 | 35.25 | -0.14% | 0.43x |
| 10 | NEAR/USD | 53.946 | 2.936 | -1.03% | 7.91x |
| 11 | AVAX/USD | 52.365 | 5.694 | -0.40% | 19.11x |
| 12 | QNT/USD | 45.154 | 119.8 | +0.13% | 0.73x |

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

- Persisted scans: 3459; predictions: 32423; observations: 2097329.
- Matured sampled outcomes across 1/6/24/48h: 91975; gap abstentions: 34986. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48172312812 · **Generation:** 3459 · **Legacy run:** 48172312812
**Main quote time:** 2026-12-08T22:09:44.217812+00:00 · **Legacy report time:** 2026-12-08T22:10:14.263026+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 345.02 | 99.11 | -0.09% | 1.43x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 764.11 | 73.14 | -0.38% | 0.85x | WEAK 42/100 | HIGH 68/100 | Watch |
| 3 | HYPE/USD | 59.37 | 71.89 | -0.29% | 1.07x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 4 | ANTS/USD | 0.2952 | 68.41 | -0.71% | 0.86x | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing |
| 5 | XRP/USD | 0.7904 | 65.76 | -0.15% | 1.83x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 6 | AVAX/USD | 5.694 | 65.35 | -0.40% | 19.11x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 7 | NEAR/USD | 2.936 | 63.79 | -1.03% | 7.91x | MODERATE 62/100 | HIGH 65/100 | Watch |
| 8 | SOL/USD | 59.78 | 63.78 | -0.17% | 1.24x | WEAK 42/100 | HIGH 68/100 | Watch |
| 9 | APE/USD ⭐ | 0.04067 | 60.47 | +0.80% | 0.55x | STRONG 70/100 | VERY_HIGH 75/100 | Watch |
| 10 | PEPE/USD | 3.705e-06 | 58.28 | -1.30% | 0.68x | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | LTC/USD | 35.25 | 51.55 | -0.14% | 0.43x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | QNT/USD | 119.8 | 43.16 | +0.13% | 0.73x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.04067 | 75.88 | +1.12% | 1.15x | 8316 | STRONG 83/100 | HIGH 67/100 | Watch |

**Same-run overlap:** APE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
