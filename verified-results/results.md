# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T05:00:50.321290+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47481081231
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 596d42d0df90f131cecda7c1fe65ab469c2411f1 (atomic ledger/results publication)
**Ledger generation:** 3085 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.046 | 65.065 | 52.026 | +0.57% | +1.56% | 1.52x | 4.3 | 2026-12-05T05:00:42.589975+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XLM/USD | 0.105249 | 63.190 | 62.840 | +1.45% | +0.08% | 0.99x | 4.7 | 2026-12-05T05:00:42.589975+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.7283 | 62.442 | 68.035 | +5.67% | +0.37% | 0.25x | 23.4 | 2026-12-05T05:00:42.589975+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | MON/USD | 0.00803 | 61.635 | 68.080 | +4.97% | -0.37% | 0.54x | 12.5 | 2026-12-05T05:00:42.589975+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | UNI/USD | 3.768 | 61.634 | 60.962 | +1.33% | -0.90% | 1.52x | 6.6 | 2026-12-05T05:00:42.589975+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 6 | LTC/USD | 34.17 | 61.287 | 64.566 | +1.58% | -0.06% | 0.70x | 2.9 | 2026-12-05T05:00:42.589975+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | BNB/USD | 435.3 | 59.506 | 62.154 | +1.30% | +0.48% | 0.50x | 3.9 | 2026-12-05T05:00:42.589975+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | CRV/USD | 0.13276 | 58.588 | 63.437 | +2.99% | +0.44% | 0.30x | 8.3 | 2026-12-05T05:00:42.589975+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TAO/USD | 145.0599 | 57.084 | 59.967 | +1.24% | -0.01% | 0.71x | 7.4 | 2026-12-05T05:00:42.589975+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | HBAR/USD | 0.04463 | 56.044 | 62.456 | +1.39% | -0.11% | 0.41x | 4.5 | 2026-12-05T05:00:42.589975+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | VVV/USD | 21.85 | 53.887 | 60.419 | +1.07% | -0.03% | 0.36x | 4.1 | 2026-12-05T05:00:42.589975+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | SUI/USD | 0.5576 | 48.891 | 55.843 | +0.50% | -0.09% | 0.35x | 5.4 | 2026-12-05T05:00:42.589975+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 68.080 | 0.00803 | -0.37% | 0.54x |
| 2 | TRUMP/USD | 68.035 | 0.7283 | +0.37% | 0.25x |
| 3 | LTC/USD | 64.566 | 34.17 | -0.06% | 0.70x |
| 4 | CRV/USD | 63.437 | 0.13276 | +0.44% | 0.30x |
| 5 | XLM/USD | 62.840 | 0.105249 | +0.08% | 0.99x |
| 6 | HBAR/USD | 62.456 | 0.04463 | -0.11% | 0.41x |
| 7 | BNB/USD | 62.154 | 435.3 | +0.48% | 0.50x |
| 8 | UNI/USD | 60.962 | 3.768 | -0.90% | 1.52x |
| 9 | VVV/USD | 60.419 | 21.85 | -0.03% | 0.36x |
| 10 | TAO/USD | 59.967 | 145.0599 | -0.01% | 0.71x |
| 11 | SUI/USD | 55.843 | 0.5576 | -0.09% | 0.35x |
| 12 | NIGHT/USD | 52.026 | 0.046 | +1.56% | 1.52x |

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

- Persisted scans: 3085; predictions: 28019; observations: 1870961.
- Matured sampled outcomes across 1/6/24/48h: 77475; gap abstentions: 30977. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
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

**Writer:** 47481081231 · **Generation:** 3085 · **Legacy run:** 47481081231
**Main quote time:** 2026-12-05T05:00:50.321290+00:00 · **Legacy report time:** 2026-12-05T05:01:24.418452+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.046 | 65.06 | +1.56% | 1.52x | STRONG 78/100 | HIGH 55/100 | Watch |
| 2 | XLM/USD | 0.105249 | 63.19 | +0.08% | 0.99x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 3 | TRUMP/USD | 0.7283 | 62.44 | +0.37% | 0.25x | MODERATE 51/100 | VERY_HIGH 82/100 | Watch |
| 4 | MON/USD | 0.00803 | 61.63 | -0.37% | 0.54x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | UNI/USD | 3.768 | 61.63 | -0.90% | 1.52x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 6 | LTC/USD | 34.17 | 61.29 | -0.06% | 0.70x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 7 | BNB/USD | 435.3 | 59.51 | +0.48% | 0.50x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 8 | CRV/USD | 0.13276 | 58.59 | +0.44% | 0.30x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 9 | TAO/USD | 145.0599 | 57.08 | -0.01% | 0.71x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | HBAR/USD | 0.04463 | 56.04 | -0.11% | 0.41x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | VVV/USD | 21.85 | 53.89 | -0.03% | 0.36x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | SUI/USD | 0.5576 | 48.89 | -0.09% | 0.35x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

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
