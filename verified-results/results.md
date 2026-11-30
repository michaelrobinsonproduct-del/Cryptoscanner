# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T11:49:34.532223+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46412082666
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 924ae5f1d0b06ee0ea0055ec07baa2fe38345b72 (atomic ledger/results publication)
**Ledger generation:** 2440 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.9813 | 71.765 | 59.935 | +0.92% | -0.63% | 7.56x | 3.0 | 2026-11-30T11:49:25.729690+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XDG/USD | 0.0581118 | 68.678 | 63.212 | +1.17% | -0.21% | 1.65x | 0.0 | 2026-11-30T11:49:25.729690+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1661.65 | 61.834 | 57.978 | +0.43% | -0.06% | 1.41x | 0.1 | 2026-11-30T11:49:25.729690+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ZEC/USD | 768.29 | 61.014 | 69.391 | +2.38% | -0.32% | 0.32x | 4.6 | 2026-11-30T11:49:25.729690+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.491e-06 | 57.642 | 45.774 | +0.58% | -0.63% | 12.14x | 2.9 | 2026-11-30T11:49:25.729690+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SKY/USD | 0.04907 | 56.903 | 63.865 | +4.74% | +0.08% | 0.26x | 6.1 | 2026-11-30T11:49:25.729690+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | AVAX/USD | 6.425 | 55.934 | 43.445 | +0.61% | -0.36% | 2.43x | 1.6 | 2026-11-30T11:49:25.729690+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XLM/USD | 0.122866 | 47.087 | 50.322 | +0.70% | -0.39% | 0.87x | 0.1 | 2026-11-30T11:49:25.729690+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | AAVE/USD | 92.54 | 44.832 | 40.301 | +1.02% | -0.14% | 1.52x | 5.4 | 2026-11-30T11:49:25.729690+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |
| 10 | SHIB/USD | 3.65e-06 | 41.803 | 43.950 | +1.70% | -0.87% | 1.22x | 2.7 | 2026-11-30T11:49:25.729690+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 11 | DOT/USD | 0.6408 | 37.807 | 42.987 | +1.60% | -0.65% | 0.81x | 1.6 | 2026-11-30T11:49:25.729690+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | BAT/USD | 0.07423 | 31.082 | 35.011 | +0.95% | -0.47% | 0.84x | 5.4 | 2026-11-30T11:49:25.729690+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 69.391 | 768.29 | -0.32% | 0.32x |
| 2 | SKY/USD | 63.865 | 0.04907 | +0.08% | 0.26x |
| 3 | XDG/USD | 63.212 | 0.0581118 | -0.21% | 1.65x |
| 4 | NEAR/USD | 59.935 | 2.9813 | -0.63% | 7.56x |
| 5 | ETH/USD | 57.978 | 1661.65 | -0.06% | 1.41x |
| 6 | XLM/USD | 50.322 | 0.122866 | -0.39% | 0.87x |
| 7 | PEPE/USD | 45.774 | 3.491e-06 | -0.63% | 12.14x |
| 8 | SHIB/USD | 43.950 | 3.65e-06 | -0.87% | 1.22x |
| 9 | AVAX/USD | 43.445 | 6.425 | -0.36% | 2.43x |
| 10 | DOT/USD | 42.987 | 0.6408 | -0.65% | 0.81x |
| 11 | AAVE/USD | 40.301 | 92.54 | -0.14% | 1.52x |
| 12 | BAT/USD | 35.011 | 0.07423 | -0.47% | 0.84x |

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

- Persisted scans: 2440; predictions: 21626; observations: 1478366.
- Matured sampled outcomes across 1/6/24/48h: 55813; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46412082666 · **Generation:** 2440 · **Legacy run:** 46412082666
**Main quote time:** 2026-11-30T11:49:34.532223+00:00 · **Legacy report time:** 2026-11-30T11:50:42.080606+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.9813 | 71.76 | -0.63% | 7.56x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | XDG/USD | 0.0581118 | 68.68 | -0.21% | 1.65x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1661.65 | 61.83 | -0.06% | 1.41x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 4 | ZEC/USD | 768.29 | 61.01 | -0.32% | 0.32x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 5 | PEPE/USD | 3.491e-06 | 57.64 | -0.63% | 12.14x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 6 | SKY/USD | 0.04907 | 56.90 | +0.08% | 0.26x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |
| 7 | AVAX/USD | 6.425 | 55.93 | -0.36% | 2.43x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 8 | XLM/USD | 0.122866 | 47.09 | -0.39% | 0.87x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 9 | AAVE/USD | 92.54 | 44.83 | -0.14% | 1.52x | WEAK 42/100 | HIGH 66/100 | Watch |
| 10 | SHIB/USD | 3.65e-06 | 41.80 | -0.87% | 1.22x | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing |
| 11 | DOT/USD | 0.6408 | 37.81 | -0.65% | 0.81x | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | BAT/USD | 0.07423 | 31.08 | -0.47% | 0.84x | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing |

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
