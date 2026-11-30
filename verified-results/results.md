# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T20:11:16.034378+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46503051899
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** fa03fda0a169128409240eb40ac1bae6ea695856 (atomic ledger/results publication)
**Ledger generation:** 2488 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | 2Z/USD | 0.01664 | 73.737 | 65.554 | +6.12% | -1.36% | 3.15x | 18.1 | 2026-11-30T20:11:09.480832+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 2 | BASED/USD | 0.04211 | 69.352 | 67.603 | +6.91% | -0.85% | 1.60x | 16.6 | 2026-11-30T20:11:09.480832+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | ZEC/USD | 761.3 | 68.257 | 62.326 | +1.45% | -0.72% | 1.95x | 5.6 | 2026-11-30T20:11:09.480832+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.7445 | 65.460 | 65.509 | +5.01% | +1.03% | 0.48x | 10.8 | 2026-11-30T20:11:09.480832+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | AAVE/USD | 92.35 | 54.538 | 38.021 | +0.81% | +0.30% | 5.23x | 7.6 | 2026-11-30T20:11:09.480832+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 6 | ME/USD | 0.03284 | 28.015 | 32.900 | +1.99% | -0.09% | 0.56x | 24.4 | 2026-11-30T20:11:09.480832+00:00 | Not calibrated | WEAK 9/100 | EXTREME 100/100 | Do nothing | WATCH |
| 7 | SHIB/USD | 3.603e-06 | 26.840 | 33.678 | +0.39% | -0.25% | 0.44x | 2.8 | 2026-11-30T20:11:09.480832+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | BASED/USD | 67.603 | 0.04211 | -0.85% | 1.60x |
| 2 | 2Z/USD | 65.554 | 0.01664 | -1.36% | 3.15x |
| 3 | TRUMP/USD | 65.509 | 0.7445 | +1.03% | 0.48x |
| 4 | ZEC/USD | 62.326 | 761.3 | -0.72% | 1.95x |
| 5 | AAVE/USD | 38.021 | 92.35 | +0.30% | 5.23x |
| 6 | SHIB/USD | 33.678 | 3.603e-06 | -0.25% | 0.44x |
| 7 | ME/USD | 32.900 | 0.03284 | -0.09% | 0.56x |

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

- Persisted scans: 2488; predictions: 22180; observations: 1507628.
- Matured sampled outcomes across 1/6/24/48h: 57748; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 17; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46503051899 · **Generation:** 2488 · **Legacy run:** 46503051899
**Main quote time:** 2026-11-30T20:11:16.034378+00:00 · **Legacy report time:** 2026-11-30T20:12:03.502058+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | 2Z/USD | 0.01664 | 73.74 | -1.36% | 3.15x | MODERATE 62/100 | VERY_HIGH 76/100 | Do nothing |
| 2 | BASED/USD | 0.04211 | 69.35 | -0.85% | 1.60x | MODERATE 50/100 | VERY_HIGH 79/100 | Watch |
| 3 | ZEC/USD | 761.3 | 68.26 | -0.72% | 1.95x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 4 | TRUMP/USD | 0.7445 | 65.46 | +1.03% | 0.48x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |
| 5 | AAVE/USD | 92.35 | 54.54 | +0.30% | 5.23x | STRONG 82/100 | HIGH 60/100 | Watch |
| 6 | ME/USD | 0.03284 | 28.01 | -0.09% | 0.56x | WEAK 9/100 | EXTREME 100/100 | Do nothing |
| 7 | SHIB/USD | 3.603e-06 | 26.84 | -0.25% | 0.44x | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing |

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
