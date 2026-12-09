# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T04:34:12.101589+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48228869984
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** df68cadbbc7adf7a877baea8e37b0146ac2599c0 (atomic ledger/results publication)
**Ledger generation:** 3497 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PAXG/USD | 3760.26 | 56.712 | 42.265 | +0.83% | -0.11% | 4.24x | 1.1 | 2026-12-09T04:34:08.313319+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 2 | APE/USD | 0.04312 | 55.474 | 63.167 | +7.08% | -0.88% | 0.67x | 30.1 | 2026-12-09T04:34:08.313319+00:00 | Not calibrated | WEAK 23/100 | EXTREME 93/100 | Do nothing | WATCH |
| 3 | FIGHT/USD | 0.02553 | 47.605 | 55.524 | +7.86% | -0.42% | 0.42x | 43.4 | 2026-12-09T04:34:08.313319+00:00 | Not calibrated | WEAK 14/100 | EXTREME 100/100 | Do nothing | WATCH |
| 4 | XAUT/USD | 3763.2 | 38.849 | 37.744 | +0.87% | -0.09% | 1.15x | 0.3 | 2026-12-09T04:34:08.313319+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 5 | CAP/USD | 0.084874 | 36.488 | 40.401 | +1.79% | -0.02% | 0.62x | 6.1 | 2026-12-09T04:34:08.313319+00:00 | Not calibrated | WEAK 23/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | PONS/USD | 0.1099 | 35.926 | 38.253 | +1.67% | -0.54% | 1.04x | 9.1 | 2026-12-09T04:34:08.313319+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 7 | AZTEC/USD | 0.008658 | 17.122 | 33.236 | +1.24% | -1.94% | 0.36x | 12.7 | 2026-12-09T04:34:08.313319+00:00 | Not calibrated | WEAK 9/100 | EXTREME 98/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | APE/USD | 63.167 | 0.04312 | -0.88% | 0.67x |
| 2 | FIGHT/USD | 55.524 | 0.02553 | -0.42% | 0.42x |
| 3 | PAXG/USD | 42.265 | 3760.26 | -0.11% | 4.24x |
| 4 | CAP/USD | 40.401 | 0.084874 | -0.02% | 0.62x |
| 5 | PONS/USD | 38.253 | 0.1099 | -0.54% | 1.04x |
| 6 | XAUT/USD | 37.744 | 3763.2 | -0.09% | 1.15x |
| 7 | AZTEC/USD | 33.236 | 0.008658 | -1.94% | 0.36x |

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

- Persisted scans: 3497; predictions: 32777; observations: 2119899.
- Matured sampled outcomes across 1/6/24/48h: 92678; gap abstentions: 35425. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48228869984 · **Generation:** 3497 · **Legacy run:** 48228869984
**Main quote time:** 2026-12-09T04:34:12.101589+00:00 · **Legacy report time:** 2026-12-09T04:34:47.979937+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PAXG/USD | 3760.26 | 56.71 | -0.11% | 4.24x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 2 | APE/USD | 0.04312 | 55.47 | -0.88% | 0.67x | WEAK 23/100 | EXTREME 93/100 | Do nothing |
| 3 | FIGHT/USD | 0.02553 | 47.60 | -0.42% | 0.42x | WEAK 14/100 | EXTREME 100/100 | Do nothing |
| 4 | XAUT/USD | 3763.2 | 38.85 | -0.09% | 1.15x | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing |
| 5 | CAP/USD | 0.084874 | 36.49 | -0.02% | 0.62x | WEAK 23/100 | EXTREME 88/100 | Do nothing |
| 6 | PONS/USD | 0.1099 | 35.93 | -0.54% | 1.04x | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing |
| 7 | AZTEC/USD | 0.008658 | 17.12 | -1.94% | 0.36x | WEAK 9/100 | EXTREME 98/100 | Do nothing |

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
