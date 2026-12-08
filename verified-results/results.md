# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T19:00:32.724175+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48135789288
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2f6b4f5e1424b01458922a57444524a0241b1f3e (atomic ledger/results publication)
**Ledger generation:** 3441 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 589; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 340.01 | 95.501 | 96.328 | +7.65% | -0.26% | 1.05x | 7.3 | 2026-12-08T19:00:24.696280+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 2 | HYPE/USD | 59.91 | 79.061 | 79.970 | +3.69% | -0.12% | 0.97x | 1.7 | 2026-12-08T19:00:24.696280+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 3 | AAVE/USD | 91.85 | 75.908 | 82.555 | +8.21% | -0.88% | 0.77x | 4.4 | 2026-12-08T19:00:24.696280+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.76e-06 | 74.946 | 77.691 | +4.74% | -0.53% | 0.99x | 5.3 | 2026-12-08T19:00:24.696280+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ANTS/USD | 0.2934 | 66.707 | 67.577 | +6.50% | +0.55% | 0.64x | 20.5 | 2026-12-08T19:00:24.696280+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | ZEC/USD | 761.5 | 66.496 | 71.758 | +2.96% | -0.06% | 0.50x | 7.9 | 2026-12-08T19:00:24.696280+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | BILL/USD | 0.004144 | 63.861 | 69.555 | +9.83% | -0.98% | 0.92x | 14.5 | 2026-12-08T19:00:24.696280+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 8 | SOL/USD | 60.7 | 62.586 | 73.127 | +2.71% | -0.74% | 0.31x | 1.6 | 2026-12-08T19:00:24.696280+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XRP/USD | 0.79786 | 60.607 | 64.777 | +1.41% | -0.30% | 0.73x | 0.1 | 2026-12-08T19:00:24.696280+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | LTC/USD | 35.41 | 54.812 | 61.181 | +1.08% | -0.20% | 0.46x | 2.8 | 2026-12-08T19:00:24.696280+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | NEAR/USD | 2.9834 | 53.912 | 64.653 | +1.91% | -0.88% | 0.37x | 7.4 | 2026-12-08T19:00:24.696280+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | SUI/USD | 0.593 | 51.859 | 57.160 | +0.73% | -0.42% | 0.68x | 1.7 | 2026-12-08T19:00:24.696280+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 96.328 | 340.01 | -0.26% | 1.05x |
| 2 | AAVE/USD | 82.555 | 91.85 | -0.88% | 0.77x |
| 3 | HYPE/USD | 79.970 | 59.91 | -0.12% | 0.97x |
| 4 | PEPE/USD | 77.691 | 3.76e-06 | -0.53% | 0.99x |
| 5 | SOL/USD | 73.127 | 60.7 | -0.74% | 0.31x |
| 6 | ZEC/USD | 71.758 | 761.5 | -0.06% | 0.50x |
| 7 | BILL/USD | 69.555 | 0.004144 | -0.98% | 0.92x |
| 8 | ANTS/USD | 67.577 | 0.2934 | +0.55% | 0.64x |
| 9 | XRP/USD | 64.777 | 0.79786 | -0.30% | 0.73x |
| 10 | NEAR/USD | 64.653 | 2.9834 | -0.88% | 0.37x |
| 11 | LTC/USD | 61.181 | 35.41 | -0.20% | 0.46x |
| 12 | SUI/USD | 57.160 | 0.593 | -0.42% | 0.68x |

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

- Persisted scans: 3441; predictions: 32212; observations: 2086683.
- Matured sampled outcomes across 1/6/24/48h: 91771; gap abstentions: 34674. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48135789288 · **Generation:** 3441 · **Legacy run:** 48135789288
**Main quote time:** 2026-12-08T19:00:32.724175+00:00 · **Legacy report time:** 2026-12-08T19:01:08.190644+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 340.01 | 95.50 | -0.26% | 1.05x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 2 | HYPE/USD | 59.91 | 79.06 | -0.12% | 0.97x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 3 | AAVE/USD | 91.85 | 75.91 | -0.88% | 0.77x | WEAK 43/100 | HIGH 68/100 | Watch |
| 4 | PEPE/USD | 3.76e-06 | 74.95 | -0.53% | 0.99x | WEAK 42/100 | HIGH 68/100 | Watch |
| 5 | ANTS/USD | 0.2934 | 66.71 | +0.55% | 0.64x | MODERATE 53/100 | EXTREME 87/100 | Do nothing |
| 6 | ZEC/USD | 761.5 | 66.50 | -0.06% | 0.50x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 7 | BILL/USD | 0.004144 | 63.86 | -0.98% | 0.92x | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing |
| 8 | SOL/USD | 60.7 | 62.59 | -0.74% | 0.31x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | XRP/USD | 0.79786 | 60.61 | -0.30% | 0.73x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 10 | LTC/USD | 35.41 | 54.81 | -0.20% | 0.46x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | NEAR/USD | 2.9834 | 53.91 | -0.88% | 0.37x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | SUI/USD | 0.593 | 51.86 | -0.42% | 0.68x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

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
