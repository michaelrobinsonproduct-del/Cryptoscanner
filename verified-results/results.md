# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T19:49:16.239363+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46302577243
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 913fe50603d1f0bfe679860a4ab3bab9949d9934 (atomic ledger/results publication)
**Ledger generation:** 2345 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 65.66 | 94.450 | 86.290 | +4.69% | -0.12% | 1.88x | 3.0 | 2026-11-29T19:49:08.616129+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05492 | 85.361 | 82.308 | +4.29% | +0.00% | 1.31x | 5.5 | 2026-11-29T19:49:08.616129+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZEC/USD | 756.57 | 82.406 | 88.766 | +5.19% | +0.12% | 0.31x | 5.2 | 2026-11-29T19:49:08.616129+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | LIGHTER/USD | 2.858 | 77.405 | 70.071 | +11.95% | +0.17% | 1.65x | 17.5 | 2026-11-29T19:49:08.616129+00:00 | Not calibrated | MODERATE 69/100 | HIGH 66/100 | Watch | WATCH |
| 5 | XRP/USD | 0.9467 | 75.515 | 60.499 | +0.79% | +0.00% | 2.89x | 0.1 | 2026-11-29T19:49:08.616129+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0579484 | 74.846 | 64.983 | +2.19% | -0.13% | 2.05x | 0.9 | 2026-11-29T19:49:08.616129+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 7 | DRV/USD | 0.3734 | 72.827 | 73.377 | +7.96% | +0.44% | 0.72x | 8.8 | 2026-11-29T19:49:08.616129+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | TRUST/USD | 0.05087 | 70.382 | 69.018 | +8.67% | -0.76% | 1.52x | 13.7 | 2026-11-29T19:49:08.616129+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 9 | ZRO/USD | 1.144 | 68.326 | 72.554 | +7.92% | +0.44% | 0.36x | 17.5 | 2026-11-29T19:49:08.616129+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | XBT/USD | 60369.9 | 67.927 | 67.343 | +1.76% | +0.04% | 1.04x | 0.0 | 2026-11-29T19:49:08.616129+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.521e-06 | 67.019 | 72.424 | +4.29% | +0.37% | 0.27x | 5.7 | 2026-11-29T19:49:08.616129+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TAO/USD | 186.2306 | 66.695 | 67.563 | +2.43% | -0.10% | 0.96x | 6.7 | 2026-11-29T19:49:08.616129+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 88.766 | 756.57 | +0.12% | 0.31x |
| 2 | HYPE/USD | 86.290 | 65.66 | -0.12% | 1.88x |
| 3 | NIGHT/USD | 82.308 | 0.05492 | +0.00% | 1.31x |
| 4 | DRV/USD | 73.377 | 0.3734 | +0.44% | 0.72x |
| 5 | ZRO/USD | 72.554 | 1.144 | +0.44% | 0.36x |
| 6 | PEPE/USD | 72.424 | 3.521e-06 | +0.37% | 0.27x |
| 7 | LIGHTER/USD | 70.071 | 2.858 | +0.17% | 1.65x |
| 8 | TRUST/USD | 69.018 | 0.05087 | -0.76% | 1.52x |
| 9 | TAO/USD | 67.563 | 186.2306 | -0.10% | 0.96x |
| 10 | XBT/USD | 67.343 | 60369.9 | +0.04% | 1.04x |
| 11 | XDG/USD | 64.983 | 0.0579484 | -0.13% | 2.05x |
| 12 | XRP/USD | 60.499 | 0.9467 | +0.00% | 2.89x |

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

- Persisted scans: 2345; predictions: 20553; observations: 1420519.
- Matured sampled outcomes across 1/6/24/48h: 52151; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 170 (sampled only; not a success-rate estimate).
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

**Writer:** 46302577243 · **Generation:** 2345 · **Legacy run:** 46302577243
**Main quote time:** 2026-11-29T19:49:16.239363+00:00 · **Legacy report time:** 2026-11-29T19:50:18.608845+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 65.66 | 94.45 | -0.12% | 1.88x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | NIGHT/USD | 0.05492 | 85.36 | +0.00% | 1.31x | STRONG 78/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD | 756.57 | 82.41 | +0.12% | 0.31x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 4 | LIGHTER/USD | 2.858 | 77.40 | +0.17% | 1.65x | MODERATE 69/100 | HIGH 66/100 | Watch |
| 5 | XRP/USD | 0.9467 | 75.52 | +0.00% | 2.89x | STRONG 83/100 | HIGH 55/100 | Watch |
| 6 | XDG/USD | 0.0579484 | 74.85 | -0.13% | 2.05x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 7 | DRV/USD | 0.3734 | 72.83 | +0.44% | 0.72x | MODERATE 66/100 | VERY_HIGH 75/100 | Watch |
| 8 | TRUST/USD | 0.05087 | 70.38 | -0.76% | 1.52x | MODERATE 50/100 | VERY_HIGH 79/100 | Watch |
| 9 | ZRO/USD | 1.144 | 68.33 | +0.44% | 0.36x | MODERATE 59/100 | VERY_HIGH 81/100 | Watch |
| 10 | XBT/USD | 60369.9 | 67.93 | +0.04% | 1.04x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 11 | PEPE/USD | 3.521e-06 | 67.02 | +0.37% | 0.27x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 12 | TAO/USD | 186.2306 | 66.69 | -0.10% | 0.96x | WEAK 38/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD | 0.01159 | 74.51 | +0.52% | 1.42x | 5386 | STRONG 82/100 | HIGH 60/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
