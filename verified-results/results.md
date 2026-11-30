# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T01:49:17.888553+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46336668736
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** db8e9e1a606881370a570674fab75d97329cbc98 (atomic ledger/results publication)
**Ledger generation:** 2381 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SENT/USD | 0.024872 | 56.665 | 57.283 | +4.26% | +0.49% | 0.69x | 7.2 | 2026-11-30T01:49:09.329388+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | ZEC/USD | 765.11 | 56.267 | 66.612 | +1.96% | -0.71% | 0.32x | 4.2 | 2026-11-30T01:49:09.329388+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | PEPE/USD | 3.52e-06 | 45.327 | 53.981 | +1.41% | -0.31% | 0.29x | 5.7 | 2026-11-30T01:49:09.329388+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | XTZ/USD | 0.22801 | 39.436 | 42.281 | +2.99% | +0.73% | 0.35x | 19.3 | 2026-11-30T01:49:09.329388+00:00 | Not calibrated | MODERATE 45/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | PONS/USD | 0.1216 | 38.191 | 31.148 | +1.67% | +0.25% | 1.58x | 24.7 | 2026-11-30T01:49:09.329388+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | QNT/USD | 136.82 | 38.146 | 37.194 | +0.57% | -0.32% | 1.26x | 8.8 | 2026-11-30T01:49:09.329388+00:00 | Not calibrated | WEAK 29/100 | HIGH 61/100 | Do nothing | WATCH |
| 7 | USELESS/USD | 0.07337 | 31.334 | 34.109 | +1.54% | -1.11% | 1.28x | 20.4 | 2026-11-30T01:49:09.329388+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | 2Z/USD | 0.01576 | 30.147 | 31.589 | +0.51% | -0.57% | 1.14x | 6.3 | 2026-11-30T01:49:09.329388+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | CRV/USD | 0.17017 | 24.610 | 33.328 | +0.26% | -0.38% | 0.32x | 10.0 | 2026-11-30T01:49:09.329388+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | SPACE/USD | 0.005426 | 21.907 | 27.717 | +0.26% | -0.11% | 0.47x | 11.0 | 2026-11-30T01:49:09.329388+00:00 | Not calibrated | WEAK 11/100 | EXTREME 94/100 | Do nothing | WATCH |
| 11 | FUN/USD | 0.01137 | 18.858 | 33.136 | +0.71% | -1.14% | 0.14x | 8.8 | 2026-11-30T01:49:09.329388+00:00 | Not calibrated | WEAK 14/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 66.612 | 765.11 | -0.71% | 0.32x |
| 2 | SENT/USD | 57.283 | 0.024872 | +0.49% | 0.69x |
| 3 | PEPE/USD | 53.981 | 3.52e-06 | -0.31% | 0.29x |
| 4 | XTZ/USD | 42.281 | 0.22801 | +0.73% | 0.35x |
| 5 | QNT/USD | 37.194 | 136.82 | -0.32% | 1.26x |
| 6 | USELESS/USD | 34.109 | 0.07337 | -1.11% | 1.28x |
| 7 | CRV/USD | 33.328 | 0.17017 | -0.38% | 0.32x |
| 8 | FUN/USD | 33.136 | 0.01137 | -1.14% | 0.14x |
| 9 | 2Z/USD | 31.589 | 0.01576 | -0.57% | 1.14x |
| 10 | PONS/USD | 31.148 | 0.1216 | +0.25% | 1.58x |
| 11 | SPACE/USD | 27.717 | 0.005426 | -0.11% | 0.47x |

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

- Persisted scans: 2381; predictions: 20926; observations: 1442443.
- Matured sampled outcomes across 1/6/24/48h: 53616; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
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

**Writer:** 46336668736 · **Generation:** 2381 · **Legacy run:** 46336668736
**Main quote time:** 2026-11-30T01:49:17.888553+00:00 · **Legacy report time:** 2026-11-30T01:50:10.970370+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.024872 | 56.67 | +0.49% | 0.69x | MODERATE 68/100 | VERY_HIGH 82/100 | Watch |
| 2 | ZEC/USD | 765.11 | 56.27 | -0.71% | 0.32x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | PEPE/USD | 3.52e-06 | 45.33 | -0.31% | 0.29x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | XTZ/USD | 0.22801 | 39.44 | +0.73% | 0.35x | MODERATE 45/100 | EXTREME 88/100 | Do nothing |
| 5 | PONS/USD ⭐ | 0.1216 | 38.19 | +0.25% | 1.58x | MODERATE 64/100 | VERY_HIGH 72/100 | Watch |
| 6 | QNT/USD | 136.82 | 38.15 | -0.32% | 1.26x | WEAK 29/100 | HIGH 61/100 | Do nothing |
| 7 | USELESS/USD | 0.07337 | 31.33 | -1.11% | 1.28x | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | 2Z/USD | 0.01576 | 30.15 | -0.57% | 1.14x | WEAK 25/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | CRV/USD | 0.17017 | 24.61 | -0.38% | 0.32x | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | SPACE/USD | 0.005426 | 21.91 | -0.11% | 0.47x | WEAK 11/100 | EXTREME 94/100 | Do nothing |
| 11 | FUN/USD | 0.01137 | 18.86 | -1.14% | 0.14x | WEAK 14/100 | EXTREME 85/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.024852 | 78.30 | +0.51% | 1.20x | 5124 | STRONG 84/100 | VERY_HIGH 74/100 | Watch |
| 2 | ETH/USD | 1656.9 | 53.84 | +0.44% | 1.25x | 40471 | MODERATE 62/100 | HIGH 62/100 | Watch |
| 3 | PONS/USD ⭐ | 0.1219 | 50.35 | +0.50% | 1.68x | 3448 | STRONG 75/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** SENT/USD, PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
