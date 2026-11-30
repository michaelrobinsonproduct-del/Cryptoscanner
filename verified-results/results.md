# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T10:09:16.456869+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46396534009
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 90fc8778103bca59bf113e1f236d1af72805450a (atomic ledger/results publication)
**Ledger generation:** 2430 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0579827 | 76.060 | 60.394 | +0.95% | +0.13% | 17.54x | 1.0 | 2026-11-30T10:09:09.740079+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 3.994 | 74.368 | 52.524 | +4.57% | +4.52% | 0.92x | 36.4 | 2026-11-30T10:09:09.740079+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 84/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.9839 | 72.632 | 60.218 | +1.01% | -0.52% | 2.84x | 3.7 | 2026-11-30T10:09:09.740079+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 66.36 | 72.467 | 59.347 | +0.73% | -0.38% | 3.23x | 1.5 | 2026-11-30T10:09:09.740079+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | AAVE/USD | 91.97 | 51.678 | 36.787 | +0.39% | -0.02% | 7.68x | 4.3 | 2026-11-30T10:09:09.740079+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.513e-06 | 44.899 | 50.344 | +1.21% | -0.51% | 0.71x | 2.8 | 2026-11-30T10:09:09.740079+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | SKY/USD | 0.04822 | 44.083 | 49.810 | +2.92% | -0.87% | 0.86x | 8.3 | 2026-11-30T10:09:09.740079+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 8 | XLM/USD | 0.12239 | 40.920 | 47.289 | +0.31% | -0.28% | 0.50x | 2.0 | 2026-11-30T10:09:09.740079+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | DOT/USD | 0.6375 | 39.758 | 38.550 | +1.08% | -0.30% | 1.27x | 3.1 | 2026-11-30T10:09:09.740079+00:00 | Not calibrated | WEAK 30/100 | HIGH 66/100 | Do nothing | WATCH |
| 10 | SHIB/USD | 3.635e-06 | 32.443 | 39.553 | +1.28% | -0.06% | 0.32x | 5.5 | 2026-11-30T10:09:09.740079+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | BAT/USD | 0.07378 | 29.219 | 30.704 | +0.34% | -0.14% | 0.92x | 5.4 | 2026-11-30T10:09:09.740079+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 12 | W/USD | 0.00891 | 27.445 | 29.707 | +0.56% | -0.45% | 1.00x | 11.2 | 2026-11-30T10:09:09.740079+00:00 | Not calibrated | WEAK 14/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDG/USD | 60.394 | 0.0579827 | +0.13% | 17.54x |
| 2 | NEAR/USD | 60.218 | 2.9839 | -0.52% | 2.84x |
| 3 | HYPE/USD | 59.347 | 66.36 | -0.38% | 3.23x |
| 4 | PIEVERSE/USD | 52.524 | 3.994 | +4.52% | 0.92x |
| 5 | PEPE/USD | 50.344 | 3.513e-06 | -0.51% | 0.71x |
| 6 | SKY/USD | 49.810 | 0.04822 | -0.87% | 0.86x |
| 7 | XLM/USD | 47.289 | 0.12239 | -0.28% | 0.50x |
| 8 | SHIB/USD | 39.553 | 3.635e-06 | -0.06% | 0.32x |
| 9 | DOT/USD | 38.550 | 0.6375 | -0.30% | 1.27x |
| 10 | AAVE/USD | 36.787 | 91.97 | -0.02% | 7.68x |
| 11 | BAT/USD | 30.704 | 0.07378 | -0.14% | 0.92x |
| 12 | W/USD | 29.707 | 0.00891 | -0.45% | 1.00x |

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

- Persisted scans: 2430; predictions: 21506; observations: 1472282.
- Matured sampled outcomes across 1/6/24/48h: 55488; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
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

**Writer:** 46396534009 · **Generation:** 2430 · **Legacy run:** 46396534009
**Main quote time:** 2026-11-30T10:09:16.456869+00:00 · **Legacy report time:** 2026-11-30T10:10:08.577570+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0579827 | 76.06 | +0.13% | 17.54x | STRONG 93/100 | HIGH 55/100 | Watch |
| 2 | PIEVERSE/USD | 3.994 | 74.37 | +4.52% | 0.92x | MODERATE 52/100 | VERY_HIGH 84/100 | Watch |
| 3 | NEAR/USD | 2.9839 | 72.63 | -0.52% | 2.84x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 66.36 | 72.47 | -0.38% | 3.23x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | AAVE/USD | 91.97 | 51.68 | -0.02% | 7.68x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 6 | PEPE/USD | 3.513e-06 | 44.90 | -0.51% | 0.71x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | SKY/USD | 0.04822 | 44.08 | -0.87% | 0.86x | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing |
| 8 | XLM/USD | 0.12239 | 40.92 | -0.28% | 0.50x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | DOT/USD | 0.6375 | 39.76 | -0.30% | 1.27x | WEAK 30/100 | HIGH 66/100 | Do nothing |
| 10 | SHIB/USD | 3.635e-06 | 32.44 | -0.06% | 0.32x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | BAT/USD | 0.07378 | 29.22 | -0.14% | 0.92x | WEAK 20/100 | VERY_HIGH 80/100 | Do nothing |
| 12 | W/USD | 0.00891 | 27.44 | -0.45% | 1.00x | WEAK 14/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0580135 | 70.40 | +0.60% | 30.71x | 7936 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
