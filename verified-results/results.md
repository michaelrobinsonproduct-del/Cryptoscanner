# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T22:23:03.345339+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46196073600
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** d04b1a66169100964f306184353f44b81aaf501b (atomic ledger/results publication)
**Ledger generation:** 2214 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 427.19 | 86.718 | 87.715 | +4.89% | +0.31% | 0.74x | 3.0 | 2026-11-28T22:22:59.788483+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05192 | 73.149 | 71.370 | +3.34% | -0.21% | 1.28x | 7.7 | 2026-11-28T22:22:59.788483+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 3 | BCH/USD | 211.64 | 63.062 | 48.276 | +2.24% | -0.04% | 5.73x | 6.6 | 2026-11-28T22:22:59.788483+00:00 | Not calibrated | MODERATE 62/100 | HIGH 66/100 | Watch | WATCH |
| 4 | VVV/USD | 26.054 | 54.565 | 45.128 | +1.18% | -0.26% | 2.07x | 6.5 | 2026-11-28T22:22:59.788483+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SENT/USD | 0.024802 | 54.543 | 60.070 | +4.59% | -0.10% | 0.50x | 6.8 | 2026-11-28T22:22:59.788483+00:00 | Not calibrated | WEAK 32/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | TEL/USD | 0.002314 | 42.260 | 54.708 | +10.19% | -1.03% | 0.27x | 43.3 | 2026-11-28T22:22:59.788483+00:00 | Not calibrated | WEAK 11/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 87.715 | 427.19 | +0.31% | 0.74x |
| 2 | NIGHT/USD | 71.370 | 0.05192 | -0.21% | 1.28x |
| 3 | SENT/USD | 60.070 | 0.024802 | -0.10% | 0.50x |
| 4 | TEL/USD | 54.708 | 0.002314 | -1.03% | 0.27x |
| 5 | BCH/USD | 48.276 | 211.64 | -0.04% | 5.73x |
| 6 | VVV/USD | 45.128 | 26.054 | -0.26% | 2.07x |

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

- Persisted scans: 2214; predictions: 19533; observations: 1340780.
- Matured sampled outcomes across 1/6/24/48h: 47960; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46196073600 · **Generation:** 2214 · **Legacy run:** 46196073600
**Main quote time:** 2026-11-28T22:23:03.345339+00:00 · **Legacy report time:** 2026-11-28T22:24:01.982261+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 427.19 | 86.72 | +0.31% | 0.74x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 2 | NIGHT/USD | 0.05192 | 73.15 | -0.21% | 1.28x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 3 | BCH/USD | 211.64 | 63.06 | -0.04% | 5.73x | MODERATE 62/100 | HIGH 66/100 | Watch |
| 4 | VVV/USD | 26.054 | 54.56 | -0.26% | 2.07x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 5 | SENT/USD | 0.024802 | 54.54 | -0.10% | 0.50x | WEAK 32/100 | EXTREME 88/100 | Do nothing |
| 6 | TEL/USD | 0.002314 | 42.26 | -1.03% | 0.27x | WEAK 11/100 | EXTREME 100/100 | Do nothing |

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
