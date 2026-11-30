# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T15:40:18.559484+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46451897092
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** adf0d27cd6c68747894fc215738312060edaa9fe (atomic ledger/results publication)
**Ledger generation:** 2462 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SPACE/USD | 0.005736 | 82.417 | 68.981 | +5.99% | -0.31% | 5.10x | 10.4 | 2026-11-30T15:40:10.687865+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | 2Z/USD | 0.01686 | 76.546 | 73.266 | +7.53% | +1.08% | 0.79x | 5.9 | 2026-11-30T15:40:10.687865+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | USELESS/USD | 0.07782 | 63.766 | 71.521 | +7.69% | -0.71% | 0.58x | 18.0 | 2026-11-30T15:40:10.687865+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | ZEC/USD | 762.37 | 62.890 | 62.275 | +1.59% | +0.91% | 0.61x | 7.7 | 2026-11-30T15:40:10.687865+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SKY/USD | 0.04928 | 59.368 | 62.344 | +5.19% | +0.26% | 0.57x | 20.3 | 2026-11-30T15:40:10.687865+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | SENT/USD | 0.024252 | 52.997 | 39.251 | +1.66% | -0.25% | 3.99x | 6.2 | 2026-11-30T15:40:10.687865+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | SHIB/USD | 3.619e-06 | 50.044 | 35.872 | +0.84% | -0.17% | 2.59x | 5.5 | 2026-11-30T15:40:10.687865+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 8 | ME/USD | 0.0336 | 41.151 | 46.735 | +4.35% | +0.54% | 0.17x | 29.9 | 2026-11-30T15:40:10.687865+00:00 | Not calibrated | WEAK 41/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | FUN/USD | 0.01139 | 31.800 | 34.508 | +0.89% | +0.35% | 0.55x | 8.7 | 2026-11-30T15:40:10.687865+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | ATOM/USD | 1.1857 | 30.608 | 38.204 | +2.07% | +0.25% | 0.12x | 16.0 | 2026-11-30T15:40:10.687865+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | DOT/USD | 0.6374 | 30.460 | 37.558 | +1.06% | -0.50% | 0.54x | 4.7 | 2026-11-30T15:40:10.687865+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | DRV/USD | 0.37357 | 29.705 | 38.905 | +0.66% | -1.41% | 0.79x | 1.6 | 2026-11-30T15:40:10.687865+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 77/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | 2Z/USD | 73.266 | 0.01686 | +1.08% | 0.79x |
| 2 | USELESS/USD | 71.521 | 0.07782 | -0.71% | 0.58x |
| 3 | SPACE/USD | 68.981 | 0.005736 | -0.31% | 5.10x |
| 4 | SKY/USD | 62.344 | 0.04928 | +0.26% | 0.57x |
| 5 | ZEC/USD | 62.275 | 762.37 | +0.91% | 0.61x |
| 6 | ME/USD | 46.735 | 0.0336 | +0.54% | 0.17x |
| 7 | SENT/USD | 39.251 | 0.024252 | -0.25% | 3.99x |
| 8 | DRV/USD | 38.905 | 0.37357 | -1.41% | 0.79x |
| 9 | ATOM/USD | 38.204 | 1.1857 | +0.25% | 0.12x |
| 10 | DOT/USD | 37.558 | 0.6374 | -0.50% | 0.54x |
| 11 | SHIB/USD | 35.872 | 3.619e-06 | -0.17% | 2.59x |
| 12 | FUN/USD | 34.508 | 0.01139 | +0.35% | 0.55x |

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

- Persisted scans: 2462; predictions: 21886; observations: 1491768.
- Matured sampled outcomes across 1/6/24/48h: 56673; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 188 (sampled only; not a success-rate estimate).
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

**Writer:** 46451897092 · **Generation:** 2462 · **Legacy run:** 46451897092
**Main quote time:** 2026-11-30T15:40:18.559484+00:00 · **Legacy report time:** 2026-11-30T15:41:06.249588+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD | 0.005736 | 82.42 | -0.31% | 5.10x | MODERATE 66/100 | VERY_HIGH 72/100 | Watch |
| 2 | 2Z/USD | 0.01686 | 76.55 | +1.08% | 0.79x | MODERATE 68/100 | VERY_HIGH 74/100 | Watch |
| 3 | USELESS/USD | 0.07782 | 63.77 | -0.71% | 0.58x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 4 | ZEC/USD | 762.37 | 62.89 | +0.91% | 0.61x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 5 | SKY/USD | 0.04928 | 59.37 | +0.26% | 0.57x | MODERATE 50/100 | EXTREME 87/100 | Do nothing |
| 6 | SENT/USD | 0.024252 | 53.00 | -0.25% | 3.99x | MODERATE 56/100 | VERY_HIGH 73/100 | Watch |
| 7 | SHIB/USD | 3.619e-06 | 50.04 | -0.17% | 2.59x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 8 | ME/USD | 0.0336 | 41.15 | +0.54% | 0.17x | WEAK 41/100 | EXTREME 94/100 | Do nothing |
| 9 | FUN/USD | 0.01139 | 31.80 | +0.35% | 0.55x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |
| 10 | ATOM/USD | 1.1857 | 30.61 | +0.25% | 0.12x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |
| 11 | DOT/USD | 0.6374 | 30.46 | -0.50% | 0.54x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | DRV/USD | 0.37357 | 29.70 | -1.41% | 0.79x | WEAK 20/100 | VERY_HIGH 77/100 | Do nothing |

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
