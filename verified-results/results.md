# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T19:51:08.421150+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46499447121
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 78be115bee3d0c4f3affd332f8ef656b615c9aa7 (atomic ledger/results publication)
**Ledger generation:** 2486 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 764.01 | 78.959 | 65.973 | +1.81% | -0.40% | 2.64x | 3.4 | 2026-11-30T19:51:01.988512+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | 2Z/USD | 0.01687 | 72.706 | 61.843 | +7.59% | -0.83% | 2.70x | 29.8 | 2026-11-30T19:51:01.988512+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 3 | RE/USD | 0.22112 | 67.469 | 68.132 | +11.42% | -0.04% | 0.95x | 22.3 | 2026-11-30T19:51:01.988512+00:00 | Not calibrated | WEAK 29/100 | EXTREME 85/100 | Do nothing | WATCH |
| 4 | BASED/USD | 0.04245 | 58.064 | 64.093 | +7.77% | -0.82% | 0.81x | 23.6 | 2026-11-30T19:51:01.988512+00:00 | Not calibrated | WEAK 24/100 | EXTREME 92/100 | Do nothing | WATCH |
| 5 | AAVE/USD | 92.3 | 51.730 | 38.619 | +0.75% | -0.38% | 4.14x | 5.4 | 2026-11-30T19:51:01.988512+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.7379 | 51.363 | 56.219 | +4.08% | +0.00% | 0.51x | 16.3 | 2026-11-30T19:51:01.988512+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | SENT/USD | 0.024606 | 41.141 | 48.680 | +3.14% | -0.43% | 0.46x | 8.1 | 2026-11-30T19:51:01.988512+00:00 | Not calibrated | WEAK 26/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | DOT/USD | 0.6354 | 37.166 | 37.522 | +0.75% | -0.45% | 1.19x | 1.6 | 2026-11-30T19:51:01.988512+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 9 | SHIB/USD | 3.61e-06 | 32.810 | 35.066 | +0.59% | -0.28% | 0.91x | 2.8 | 2026-11-30T19:51:01.988512+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | RE/USD | 68.132 | 0.22112 | -0.04% | 0.95x |
| 2 | ZEC/USD | 65.973 | 764.01 | -0.40% | 2.64x |
| 3 | BASED/USD | 64.093 | 0.04245 | -0.82% | 0.81x |
| 4 | 2Z/USD | 61.843 | 0.01687 | -0.83% | 2.70x |
| 5 | TRUMP/USD | 56.219 | 0.7379 | +0.00% | 0.51x |
| 6 | SENT/USD | 48.680 | 0.024606 | -0.43% | 0.46x |
| 7 | AAVE/USD | 38.619 | 92.3 | -0.38% | 4.14x |
| 8 | DOT/USD | 37.522 | 0.6354 | -0.45% | 1.19x |
| 9 | SHIB/USD | 35.066 | 3.61e-06 | -0.28% | 0.91x |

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

- Persisted scans: 2486; predictions: 22166; observations: 1506408.
- Matured sampled outcomes across 1/6/24/48h: 57662; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46499447121 · **Generation:** 2486 · **Legacy run:** 46499447121
**Main quote time:** 2026-11-30T19:51:08.421150+00:00 · **Legacy report time:** 2026-11-30T19:51:55.834376+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 764.01 | 78.96 | -0.40% | 2.64x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | 2Z/USD | 0.01687 | 72.71 | -0.83% | 2.70x | MODERATE 56/100 | VERY_HIGH 78/100 | Watch |
| 3 | RE/USD | 0.22112 | 67.47 | -0.04% | 0.95x | WEAK 29/100 | EXTREME 85/100 | Do nothing |
| 4 | BASED/USD | 0.04245 | 58.06 | -0.82% | 0.81x | WEAK 24/100 | EXTREME 92/100 | Do nothing |
| 5 | AAVE/USD | 92.3 | 51.73 | -0.38% | 4.14x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 6 | TRUMP/USD | 0.7379 | 51.36 | +0.00% | 0.51x | WEAK 41/100 | VERY_HIGH 81/100 | Watch |
| 7 | SENT/USD | 0.024606 | 41.14 | -0.43% | 0.46x | WEAK 26/100 | EXTREME 88/100 | Do nothing |
| 8 | DOT/USD | 0.6354 | 37.17 | -0.45% | 1.19x | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing |
| 9 | SHIB/USD | 3.61e-06 | 32.81 | -0.28% | 0.91x | WEAK 21/100 | VERY_HIGH 73/100 | Do nothing |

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
