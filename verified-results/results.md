# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T13:20:25.256188+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46425562757
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 026c72e8c63e899ae5d42d0a89205b1f6f6eeed7 (atomic ledger/results publication)
**Ledger generation:** 2449 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | 2Z/USD | 0.01658 | 69.995 | 65.269 | +5.74% | -0.36% | 1.65x | 12.1 | 2026-11-30T13:20:19.004078+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | XDG/USD | 0.0580495 | 66.802 | 61.708 | +1.07% | -0.32% | 1.67x | 0.5 | 2026-11-30T13:20:19.004078+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 766.84 | 65.152 | 68.686 | +2.19% | -0.35% | 0.82x | 3.3 | 2026-11-30T13:20:19.004078+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 4 | SYRUP/USD | 0.07327 | 64.192 | 55.665 | +6.64% | +0.69% | 1.51x | 41.1 | 2026-11-30T13:20:19.004078+00:00 | Not calibrated | MODERATE 62/100 | EXTREME 89/100 | Do nothing | WATCH |
| 5 | USELESS/USD | 0.08019 | 64.052 | 68.626 | +10.97% | -1.53% | 1.31x | 23.8 | 2026-11-30T13:20:19.004078+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | PEPE/USD | 3.491e-06 | 51.446 | 45.367 | +0.58% | -0.29% | 1.75x | 2.9 | 2026-11-30T13:20:19.004078+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SKY/USD | 0.04908 | 51.289 | 63.222 | +4.76% | -0.87% | 0.24x | 8.1 | 2026-11-30T13:20:19.004078+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 8 | NEAR/USD | 2.9824 | 49.669 | 60.028 | +0.96% | -0.25% | 0.09x | 3.4 | 2026-11-30T13:20:19.004078+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | FUN/USD | 0.01165 | 45.525 | 46.525 | +3.19% | -0.85% | 1.33x | 17.1 | 2026-11-30T13:20:19.004078+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 10 | XLM/USD | 0.122796 | 44.470 | 48.426 | +0.64% | -0.21% | 0.71x | 3.6 | 2026-11-30T13:20:19.004078+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | CC/USD | 0.07469 | 42.497 | 37.289 | +0.46% | -0.31% | 1.67x | 1.3 | 2026-11-30T13:20:19.004078+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 12 | DOT/USD | 0.6388 | 38.109 | 40.852 | +1.28% | -0.31% | 0.88x | 1.6 | 2026-11-30T13:20:19.004078+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 68.686 | 766.84 | -0.35% | 0.82x |
| 2 | USELESS/USD | 68.626 | 0.08019 | -1.53% | 1.31x |
| 3 | 2Z/USD | 65.269 | 0.01658 | -0.36% | 1.65x |
| 4 | SKY/USD | 63.222 | 0.04908 | -0.87% | 0.24x |
| 5 | XDG/USD | 61.708 | 0.0580495 | -0.32% | 1.67x |
| 6 | NEAR/USD | 60.028 | 2.9824 | -0.25% | 0.09x |
| 7 | SYRUP/USD | 55.665 | 0.07327 | +0.69% | 1.51x |
| 8 | XLM/USD | 48.426 | 0.122796 | -0.21% | 0.71x |
| 9 | FUN/USD | 46.525 | 0.01165 | -0.85% | 1.33x |
| 10 | PEPE/USD | 45.367 | 3.491e-06 | -0.29% | 1.75x |
| 11 | DOT/USD | 40.852 | 0.6388 | -0.31% | 0.88x |
| 12 | CC/USD | 37.289 | 0.07469 | -0.31% | 1.67x |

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

- Persisted scans: 2449; predictions: 21731; observations: 1483847.
- Matured sampled outcomes across 1/6/24/48h: 56125; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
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

**Writer:** 46425562757 · **Generation:** 2449 · **Legacy run:** 46425562757
**Main quote time:** 2026-11-30T13:20:25.256188+00:00 · **Legacy report time:** 2026-11-30T13:21:29.761857+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | 2Z/USD | 0.01658 | 69.99 | -0.36% | 1.65x | MODERATE 50/100 | VERY_HIGH 79/100 | Watch |
| 2 | XDG/USD | 0.0580495 | 66.80 | -0.32% | 1.67x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 766.84 | 65.15 | -0.35% | 0.82x | WEAK 38/100 | HIGH 68/100 | Watch |
| 4 | SYRUP/USD ⭐ | 0.07327 | 64.19 | +0.69% | 1.51x | STRONG 72/100 | EXTREME 89/100 | Do nothing |
| 5 | USELESS/USD | 0.08019 | 64.05 | -1.53% | 1.31x | WEAK 42/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | PEPE/USD | 3.491e-06 | 51.45 | -0.29% | 1.75x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 7 | SKY/USD | 0.04908 | 51.29 | -0.87% | 0.24x | WEAK 31/100 | VERY_HIGH 81/100 | Do nothing |
| 8 | NEAR/USD | 2.9824 | 49.67 | -0.25% | 0.09x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | FUN/USD | 0.01165 | 45.53 | -0.85% | 1.33x | WEAK 38/100 | VERY_HIGH 72/100 | Watch |
| 10 | XLM/USD | 0.122796 | 44.47 | -0.21% | 0.71x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | CC/USD | 0.07469 | 42.50 | -0.31% | 1.67x | WEAK 41/100 | HIGH 66/100 | Watch |
| 12 | DOT/USD | 0.6388 | 38.11 | -0.31% | 0.88x | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SYRUP/USD ⭐ | 0.07334 | 67.90 | +0.69% | 1.51x | 1809 | STRONG 74/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** SYRUP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
