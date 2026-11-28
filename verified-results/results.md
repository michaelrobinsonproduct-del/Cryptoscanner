# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T22:13:07.145186+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46195224022
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 52902822983f092ddcd9e223b577f8963eb3dedc (atomic ledger/results publication)
**Ledger generation:** 2213 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 426.77 | 87.463 | 88.047 | +4.79% | +0.47% | 0.71x | 0.9 | 2026-11-28T22:13:02.536116+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05206 | 80.866 | 75.795 | +3.62% | +0.19% | 1.41x | 3.8 | 2026-11-28T22:13:02.536116+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SENT/USD | 0.02481 | 73.679 | 60.907 | +4.62% | -0.45% | 10.82x | 5.6 | 2026-11-28T22:13:02.536116+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | SPACE/USD | 0.004435 | 66.722 | 69.791 | +6.15% | -1.23% | 1.31x | 9.0 | 2026-11-28T22:13:02.536116+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 5 | TEL/USD | 0.002324 | 61.886 | 65.601 | +10.67% | +0.34% | 0.46x | 21.5 | 2026-11-28T22:13:02.536116+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 94/100 | Do nothing | WATCH |
| 6 | BCH/USD | 210.76 | 60.316 | 45.766 | +1.82% | -0.09% | 4.69x | 5.7 | 2026-11-28T22:13:02.536116+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 7 | VVV/USD | 26.076 | 48.410 | 44.630 | +1.27% | -0.15% | 1.45x | 8.8 | 2026-11-28T22:13:02.536116+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 8 | CC/USD | 0.07465 | 29.236 | 38.174 | +0.67% | -0.31% | 0.26x | 2.7 | 2026-11-28T22:13:02.536116+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | AKE/USD | 0.00111633 | 28.386 | 35.994 | +2.75% | +0.03% | 0.22x | 34.8 | 2026-11-28T22:13:02.536116+00:00 | Not calibrated | WEAK 24/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 88.047 | 426.77 | +0.47% | 0.71x |
| 2 | NIGHT/USD | 75.795 | 0.05206 | +0.19% | 1.41x |
| 3 | SPACE/USD | 69.791 | 0.004435 | -1.23% | 1.31x |
| 4 | TEL/USD | 65.601 | 0.002324 | +0.34% | 0.46x |
| 5 | SENT/USD | 60.907 | 0.02481 | -0.45% | 10.82x |
| 6 | BCH/USD | 45.766 | 210.76 | -0.09% | 4.69x |
| 7 | VVV/USD | 44.630 | 26.076 | -0.15% | 1.45x |
| 8 | CC/USD | 38.174 | 0.07465 | -0.31% | 0.26x |
| 9 | AKE/USD | 35.994 | 0.00111633 | +0.03% | 0.22x |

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

- Persisted scans: 2213; predictions: 19527; observations: 1340172.
- Matured sampled outcomes across 1/6/24/48h: 47924; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46195224022 · **Generation:** 2213 · **Legacy run:** 46195224022
**Main quote time:** 2026-11-28T22:13:07.145186+00:00 · **Legacy report time:** 2026-11-28T22:14:07.353066+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 426.77 | 87.46 | +0.47% | 0.71x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.05206 | 80.87 | +0.19% | 1.41x | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | SENT/USD | 0.02481 | 73.68 | -0.45% | 10.82x | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |
| 4 | SPACE/USD | 0.004435 | 66.72 | -1.23% | 1.31x | MODERATE 53/100 | VERY_HIGH 77/100 | Do nothing |
| 5 | TEL/USD | 0.002324 | 61.89 | +0.34% | 0.46x | MODERATE 51/100 | EXTREME 94/100 | Do nothing |
| 6 | BCH/USD | 210.76 | 60.32 | -0.09% | 4.69x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 7 | VVV/USD | 26.076 | 48.41 | -0.15% | 1.45x | WEAK 44/100 | HIGH 61/100 | Watch |
| 8 | CC/USD | 0.07465 | 29.24 | -0.31% | 0.26x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | AKE/USD | 0.00111633 | 28.39 | +0.03% | 0.22x | WEAK 24/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.0521 | 82.07 | +0.19% | 1.41x | 16792 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
