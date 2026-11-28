# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T20:32:44.790430+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46186661245
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** bc468ec16214f7b164da619531c9210364213c22 (atomic ledger/results publication)
**Ledger generation:** 2203 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05243 | 73.001 | 80.991 | +4.36% | -0.06% | 0.23x | 5.7 | 2026-11-28T20:32:41.001087+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | TEL/USD | 0.002319 | 69.296 | 63.271 | +10.43% | +2.16% | 0.52x | 25.9 | 2026-11-28T20:32:41.001087+00:00 | Not calibrated | MODERATE 55/100 | EXTREME 94/100 | Do nothing | WATCH |
| 3 | MNT/USD | 0.3934 | 63.446 | 68.327 | +6.84% | +0.31% | 0.36x | 15.3 | 2026-11-28T20:32:41.001087+00:00 | Not calibrated | MODERATE 57/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | VVV/USD | 26.393 | 53.288 | 54.356 | +2.50% | -0.43% | 1.11x | 9.1 | 2026-11-28T20:32:41.001087+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XMR/USD | 414.28 | 51.921 | 53.497 | +1.72% | -1.42% | 1.55x | 27.1 | 2026-11-28T20:32:41.001087+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 6 | AKE/USD | 0.00110837 | 39.176 | 30.077 | +2.01% | -1.18% | 2.59x | 36.3 | 2026-11-28T20:32:41.001087+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | BCH/USD | 208.72 | 36.674 | 37.672 | +0.83% | +0.34% | 0.73x | 4.3 | 2026-11-28T20:32:41.001087+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | CC/USD | 0.07454 | 29.610 | 35.801 | +0.53% | -0.32% | 0.54x | 5.4 | 2026-11-28T20:32:41.001087+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 80.991 | 0.05243 | -0.06% | 0.23x |
| 2 | MNT/USD | 68.327 | 0.3934 | +0.31% | 0.36x |
| 3 | TEL/USD | 63.271 | 0.002319 | +2.16% | 0.52x |
| 4 | VVV/USD | 54.356 | 26.393 | -0.43% | 1.11x |
| 5 | XMR/USD | 53.497 | 414.28 | -1.42% | 1.55x |
| 6 | BCH/USD | 37.672 | 208.72 | +0.34% | 0.73x |
| 7 | CC/USD | 35.801 | 0.07454 | -0.32% | 0.54x |
| 8 | AKE/USD | 30.077 | 0.00110837 | -1.18% | 2.59x |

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

- Persisted scans: 2203; predictions: 19452; observations: 1334092.
- Matured sampled outcomes across 1/6/24/48h: 47532; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 158 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46186661245 · **Generation:** 2203 · **Legacy run:** 46186661245
**Main quote time:** 2026-11-28T20:32:44.790430+00:00 · **Legacy report time:** 2026-11-28T20:33:31.089866+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05243 | 73.00 | -0.06% | 0.23x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 2 | TEL/USD | 0.002319 | 69.30 | +2.16% | 0.52x | MODERATE 55/100 | EXTREME 94/100 | Do nothing |
| 3 | MNT/USD | 0.3934 | 63.45 | +0.31% | 0.36x | MODERATE 57/100 | EXTREME 88/100 | Do nothing |
| 4 | VVV/USD | 26.393 | 53.29 | -0.43% | 1.11x | WEAK 37/100 | HIGH 68/100 | Watch |
| 5 | XMR/USD | 414.28 | 51.92 | -1.42% | 1.55x | WEAK 36/100 | VERY_HIGH 77/100 | Do nothing |
| 6 | AKE/USD | 0.00110837 | 39.18 | -1.18% | 2.59x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |
| 7 | BCH/USD | 208.72 | 36.67 | +0.34% | 0.73x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |
| 8 | CC/USD | 0.07454 | 29.61 | -0.32% | 0.54x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |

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
