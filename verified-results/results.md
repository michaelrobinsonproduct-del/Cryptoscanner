# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T21:43:05.347374+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46192701451
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 018fcbe0ecce9e931c2af541fb926193a3436768 (atomic ledger/results publication)
**Ledger generation:** 2210 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 423.97 | 88.014 | 77.445 | +4.10% | +1.73% | 1.19x | 12.5 | 2026-11-28T21:43:01.697571+00:00 | Not calibrated | STRONG 74/100 | HIGH 68/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05199 | 81.444 | 72.217 | +3.48% | +0.50% | 1.67x | 9.6 | 2026-11-28T21:43:01.697571+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SENT/USD | 0.024858 | 59.443 | 63.319 | +4.82% | +0.53% | 0.35x | 3.6 | 2026-11-28T21:43:01.697571+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | CC/USD | 0.07484 | 52.787 | 36.043 | +0.93% | +0.35% | 7.19x | 10.7 | 2026-11-28T21:43:01.697571+00:00 | Not calibrated | STRONG 76/100 | HIGH 66/100 | Watch | WATCH |
| 5 | VVV/USD | 26.127 | 47.664 | 46.959 | +1.47% | +0.03% | 1.06x | 7.3 | 2026-11-28T21:43:01.697571+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 6 | TEL/USD | 0.002344 | 39.824 | 57.200 | +11.62% | -2.09% | 0.31x | 38.5 | 2026-11-28T21:43:01.697571+00:00 | Not calibrated | WEAK 10/100 | EXTREME 100/100 | Do nothing | WATCH |
| 7 | BCH/USD | 210.41 | 35.459 | 43.590 | +1.65% | +0.19% | 0.09x | 6.7 | 2026-11-28T21:43:01.697571+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | AKE/USD | 0.00111243 | 34.816 | 29.337 | +2.39% | -1.90% | 4.94x | 43.2 | 2026-11-28T21:43:01.697571+00:00 | Not calibrated | WEAK 32/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 77.445 | 423.97 | +1.73% | 1.19x |
| 2 | NIGHT/USD | 72.217 | 0.05199 | +0.50% | 1.67x |
| 3 | SENT/USD | 63.319 | 0.024858 | +0.53% | 0.35x |
| 4 | TEL/USD | 57.200 | 0.002344 | -2.09% | 0.31x |
| 5 | VVV/USD | 46.959 | 26.127 | +0.03% | 1.06x |
| 6 | BCH/USD | 43.590 | 210.41 | +0.19% | 0.09x |
| 7 | CC/USD | 36.043 | 0.07484 | +0.35% | 7.19x |
| 8 | AKE/USD | 29.337 | 0.00111243 | -1.90% | 4.94x |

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

- Persisted scans: 2210; predictions: 19502; observations: 1338348.
- Matured sampled outcomes across 1/6/24/48h: 47811; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46192701451 · **Generation:** 2210 · **Legacy run:** 46192701451
**Main quote time:** 2026-11-28T21:43:05.347374+00:00 · **Legacy report time:** 2026-11-28T21:44:05.297620+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 423.97 | 88.01 | +1.73% | 1.19x | STRONG 84/100 | HIGH 68/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.05199 | 81.44 | +0.50% | 1.67x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | SENT/USD | 0.024858 | 59.44 | +0.53% | 0.35x | MODERATE 60/100 | VERY_HIGH 82/100 | Watch |
| 4 | CC/USD ⭐ | 0.07484 | 52.79 | +0.35% | 7.19x | STRONG 86/100 | HIGH 66/100 | Consider small entry |
| 5 | VVV/USD | 26.127 | 47.66 | +0.03% | 1.06x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 6 | TEL/USD | 0.002344 | 39.82 | -2.09% | 0.31x | WEAK 10/100 | EXTREME 100/100 | Do nothing |
| 7 | BCH/USD | 210.41 | 35.46 | +0.19% | 0.09x | WEAK 38/100 | VERY_HIGH 75/100 | Watch |
| 8 | AKE/USD | 0.00111243 | 34.82 | -1.90% | 4.94x | WEAK 32/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 423.97 | 94.64 | +1.73% | 1.19x | 16373 | STRONG 92/100 | HIGH 62/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.05202 | 82.30 | +0.50% | 1.67x | 17054 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.07484 | 45.14 | +0.35% | 7.19x | 5283 | STRONG 88/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** XMR/USD, NIGHT/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
