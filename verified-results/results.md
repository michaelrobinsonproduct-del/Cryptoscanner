# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T11:59:01.334554+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46413581786
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 4948d9a2916b6fc92de3366c407790e0916a9cbb (atomic ledger/results publication)
**Ledger generation:** 2441 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.07918 | 81.894 | 68.667 | +9.58% | +0.15% | 2.25x | 22.8 | 2026-11-30T11:58:53.308197+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.9627 | 66.632 | 55.180 | +0.29% | -0.71% | 4.34x | 3.7 | 2026-11-30T11:58:53.308197+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.484e-06 | 58.302 | 42.873 | +0.37% | +0.09% | 4.01x | 5.7 | 2026-11-30T11:58:53.308197+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SKY/USD | 0.0491 | 57.067 | 64.306 | +4.80% | +0.06% | 0.25x | 6.1 | 2026-11-30T11:58:53.308197+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0579281 | 56.128 | 60.912 | +0.85% | -0.18% | 0.61x | 0.1 | 2026-11-30T11:58:53.308197+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | ZEC/USD | 761.23 | 51.875 | 62.192 | +1.44% | -0.63% | 0.28x | 5.8 | 2026-11-30T11:58:53.308197+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XLM/USD | 0.122733 | 46.437 | 47.476 | +0.59% | -0.07% | 0.93x | 4.2 | 2026-11-30T11:58:53.308197+00:00 | Not calibrated | WEAK 28/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | CRV/USD | 0.17044 | 38.202 | 31.724 | +0.42% | -0.44% | 1.87x | 12.3 | 2026-11-30T11:58:53.308197+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 9 | DOT/USD | 0.6406 | 37.350 | 42.782 | +1.57% | -0.09% | 0.50x | 1.6 | 2026-11-30T11:58:53.308197+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | SHIB/USD | 3.65e-06 | 37.028 | 42.574 | +1.70% | -0.16% | 0.53x | 5.5 | 2026-11-30T11:58:53.308197+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | AAVE/USD | 92.02 | 26.886 | 36.811 | +0.45% | -0.52% | 0.27x | 4.4 | 2026-11-30T11:58:53.308197+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 68.667 | 0.07918 | +0.15% | 2.25x |
| 2 | SKY/USD | 64.306 | 0.0491 | +0.06% | 0.25x |
| 3 | ZEC/USD | 62.192 | 761.23 | -0.63% | 0.28x |
| 4 | XDG/USD | 60.912 | 0.0579281 | -0.18% | 0.61x |
| 5 | NEAR/USD | 55.180 | 2.9627 | -0.71% | 4.34x |
| 6 | XLM/USD | 47.476 | 0.122733 | -0.07% | 0.93x |
| 7 | PEPE/USD | 42.873 | 3.484e-06 | +0.09% | 4.01x |
| 8 | DOT/USD | 42.782 | 0.6406 | -0.09% | 0.50x |
| 9 | SHIB/USD | 42.574 | 3.65e-06 | -0.16% | 0.53x |
| 10 | AAVE/USD | 36.811 | 92.02 | -0.52% | 0.27x |
| 11 | CRV/USD | 31.724 | 0.17044 | -0.44% | 1.87x |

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

- Persisted scans: 2441; predictions: 21637; observations: 1478975.
- Matured sampled outcomes across 1/6/24/48h: 55846; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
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

**Writer:** 46413581786 · **Generation:** 2441 · **Legacy run:** 46413581786
**Main quote time:** 2026-11-30T11:59:01.334554+00:00 · **Legacy report time:** 2026-11-30T11:59:43.554340+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.07918 | 81.89 | +0.15% | 2.25x | STRONG 86/100 | VERY_HIGH 72/100 | Watch |
| 2 | NEAR/USD | 2.9627 | 66.63 | -0.71% | 4.34x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 3 | PEPE/USD | 3.484e-06 | 58.30 | +0.09% | 4.01x | STRONG 74/100 | HIGH 55/100 | Watch |
| 4 | SKY/USD | 0.0491 | 57.07 | +0.06% | 0.25x | MODERATE 49/100 | VERY_HIGH 75/100 | Watch |
| 5 | XDG/USD | 0.0579281 | 56.13 | -0.18% | 0.61x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | ZEC/USD | 761.23 | 51.87 | -0.63% | 0.28x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XLM/USD | 0.122733 | 46.44 | -0.07% | 0.93x | WEAK 28/100 | HIGH 68/100 | Do nothing |
| 8 | CRV/USD | 0.17044 | 38.20 | -0.44% | 1.87x | WEAK 34/100 | VERY_HIGH 72/100 | Do nothing |
| 9 | DOT/USD | 0.6406 | 37.35 | -0.09% | 0.50x | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | SHIB/USD | 3.65e-06 | 37.03 | -0.16% | 0.53x | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | AAVE/USD | 92.02 | 26.89 | -0.52% | 0.27x | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.07931 | 76.38 | +0.15% | 2.25x | 2389 | STRONG 83/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
