# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T02:58:17.007985+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46217930700
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 486f26014910c318a3ab034c907b5149b3340763 (atomic ledger/results publication)
**Ledger generation:** 2242 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05647 | 108.765 | 92.903 | +7.24% | +2.65% | 1.26x | 14.2 | 2026-11-29T02:58:13.007663+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 727.52 | 54.898 | 60.868 | +1.15% | +0.71% | 0.05x | 4.4 | 2026-11-29T02:58:13.007663+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | SYRUP/USD | 0.067 | 53.645 | 36.703 | +2.40% | +0.57% | 2.41x | 22.4 | 2026-11-29T02:58:13.007663+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | TEL/USD | 0.002324 | 39.833 | 17.201 | +1.09% | +1.53% | 3.57x | 43.2 | 2026-11-29T02:58:13.007663+00:00 | Not calibrated | MODERATE 60/100 | EXTREME 89/100 | Do nothing | WATCH |
| 5 | SKY/USD | 0.04732 | 34.361 | 35.992 | +0.79% | +0.62% | 0.53x | 6.3 | 2026-11-29T02:58:13.007663+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | ONDO/USD | 0.28964 | 33.274 | 39.292 | +1.18% | +0.29% | 0.25x | 9.7 | 2026-11-29T02:58:13.007663+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | TRUMP/USD | 0.757 | 27.223 | 36.194 | +0.26% | -0.40% | 0.30x | 13.2 | 2026-11-29T02:58:13.007663+00:00 | Not calibrated | WEAK 14/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 92.903 | 0.05647 | +2.65% | 1.26x |
| 2 | ZEC/USD | 60.868 | 727.52 | +0.71% | 0.05x |
| 3 | ONDO/USD | 39.292 | 0.28964 | +0.29% | 0.25x |
| 4 | SYRUP/USD | 36.703 | 0.067 | +0.57% | 2.41x |
| 5 | TRUMP/USD | 36.194 | 0.757 | -0.40% | 0.30x |
| 6 | SKY/USD | 35.992 | 0.04732 | +0.62% | 0.53x |
| 7 | TEL/USD | 17.201 | 0.002324 | +1.53% | 3.57x |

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

- Persisted scans: 2242; predictions: 19701; observations: 1357804.
- Matured sampled outcomes across 1/6/24/48h: 48856; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46217930700 · **Generation:** 2242 · **Legacy run:** 46217930700
**Main quote time:** 2026-11-29T02:58:17.007985+00:00 · **Legacy report time:** 2026-11-29T02:59:17.290428+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05647 | 108.77 | +2.65% | 1.26x | STRONG 90/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 727.52 | 54.90 | +0.71% | 0.05x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 3 | SYRUP/USD ⭐ | 0.067 | 53.65 | +0.57% | 2.41x | STRONG 82/100 | VERY_HIGH 79/100 | Watch |
| 4 | TEL/USD ⭐ | 0.002324 | 39.83 | +1.53% | 3.57x | STRONG 70/100 | EXTREME 89/100 | Do nothing |
| 5 | SKY/USD | 0.04732 | 34.36 | +0.62% | 0.53x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |
| 6 | ONDO/USD | 0.28964 | 33.27 | +0.29% | 0.25x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |
| 7 | TRUMP/USD | 0.757 | 27.22 | -0.40% | 0.30x | WEAK 14/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05627 | 98.35 | +2.65% | 1.26x | 19324 | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | SYRUP/USD ⭐ | 0.067 | 51.84 | +0.57% | 2.41x | 1804 | STRONG 81/100 | VERY_HIGH 79/100 | Watch |
| 3 | TEL/USD ⭐ | 0.002324 | 47.00 | +1.53% | 3.57x | 2478 | STRONG 73/100 | EXTREME 89/100 | Do nothing |
| 4 | LINK/USD | 9.05373 | 36.28 | +0.12% | 1.69x | 4362 | MODERATE 53/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD, SYRUP/USD, TEL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
