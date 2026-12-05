# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T08:00:50.401783+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47496388181
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 2bc266da57823049eb2652183ee37507c01bc534 (atomic ledger/results publication)
**Ledger generation:** 3101 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 22.514 | 88.612 | 76.192 | +4.14% | -0.52% | 5.74x | 15.6 | 2026-12-05T08:00:42.351761+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 2 | LTC/USD | 33.93 | 74.417 | 58.089 | +0.86% | +0.27% | 3.77x | 5.9 | 2026-12-05T08:00:42.351761+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XLM/USD | 0.105913 | 74.122 | 67.097 | +2.09% | +0.39% | 1.51x | 5.1 | 2026-12-05T08:00:42.351761+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | CC/USD | 0.06927 | 72.781 | 82.261 | +7.31% | -0.20% | 0.15x | 10.1 | 2026-12-05T08:00:42.351761+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | BNB/USD | 442.75 | 71.771 | 74.434 | +3.03% | +0.39% | 0.54x | 3.6 | 2026-12-05T08:00:42.351761+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04698 | 67.757 | 70.413 | +2.71% | -0.34% | 0.90x | 2.1 | 2026-12-05T08:00:42.351761+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 7 | UNI/USD | 3.8199 | 67.143 | 70.777 | +2.72% | -0.17% | 0.72x | 6.5 | 2026-12-05T08:00:42.351761+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | BILL/USD | 0.003434 | 66.361 | 65.985 | +7.99% | +0.44% | 0.82x | 23.4 | 2026-12-05T08:00:42.351761+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 9 | TRUMP/USD | 0.7391 | 66.307 | 74.269 | +7.24% | -0.35% | 0.38x | 19.0 | 2026-12-05T08:00:42.351761+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | SUI/USD | 0.5641 | 63.713 | 64.958 | +1.68% | -0.14% | 0.95x | 3.6 | 2026-12-05T08:00:42.351761+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XRP/USD | 0.7461 | 63.191 | 64.783 | +1.46% | +0.24% | 0.72x | 0.9 | 2026-12-05T08:00:42.351761+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ENA/USD | 0.0876 | 63.188 | 70.704 | +3.06% | -0.34% | 0.42x | 11.4 | 2026-12-05T08:00:42.351761+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 82.261 | 0.06927 | -0.20% | 0.15x |
| 2 | VVV/USD | 76.192 | 22.514 | -0.52% | 5.74x |
| 3 | BNB/USD | 74.434 | 442.75 | +0.39% | 0.54x |
| 4 | TRUMP/USD | 74.269 | 0.7391 | -0.35% | 0.38x |
| 5 | UNI/USD | 70.777 | 3.8199 | -0.17% | 0.72x |
| 6 | ENA/USD | 70.704 | 0.0876 | -0.34% | 0.42x |
| 7 | NIGHT/USD | 70.413 | 0.04698 | -0.34% | 0.90x |
| 8 | XLM/USD | 67.097 | 0.105913 | +0.39% | 1.51x |
| 9 | BILL/USD | 65.985 | 0.003434 | +0.44% | 0.82x |
| 10 | SUI/USD | 64.958 | 0.5641 | -0.14% | 0.95x |
| 11 | XRP/USD | 64.783 | 0.7461 | +0.24% | 0.72x |
| 12 | LTC/USD | 58.089 | 33.93 | +0.27% | 3.77x |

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

- Persisted scans: 3101; predictions: 28211; observations: 1880653.
- Matured sampled outcomes across 1/6/24/48h: 77893; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 412 (sampled only; not a success-rate estimate).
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

**Writer:** 47496388181 · **Generation:** 3101 · **Legacy run:** 47496388181
**Main quote time:** 2026-12-05T08:00:50.401783+00:00 · **Legacy report time:** 2026-12-05T08:01:24.843742+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 22.514 | 88.61 | -0.52% | 5.74x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 2 | LTC/USD | 33.93 | 74.42 | +0.27% | 3.77x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 3 | XLM/USD | 0.105913 | 74.12 | +0.39% | 1.51x | STRONG 82/100 | HIGH 55/100 | Consider small entry |
| 4 | CC/USD | 0.06927 | 72.78 | -0.20% | 0.15x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 5 | BNB/USD | 442.75 | 71.77 | +0.39% | 0.54x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 6 | NIGHT/USD | 0.04698 | 67.76 | -0.34% | 0.90x | WEAK 39/100 | HIGH 68/100 | Watch |
| 7 | UNI/USD | 3.8199 | 67.14 | -0.17% | 0.72x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 8 | BILL/USD | 0.003434 | 66.36 | +0.44% | 0.82x | MODERATE 53/100 | VERY_HIGH 79/100 | Watch |
| 9 | TRUMP/USD | 0.7391 | 66.31 | -0.35% | 0.38x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | SUI/USD | 0.5641 | 63.71 | -0.14% | 0.95x | WEAK 37/100 | HIGH 68/100 | Watch |
| 11 | XRP/USD | 0.7461 | 63.19 | +0.24% | 0.72x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 12 | ENA/USD | 0.0876 | 63.19 | -0.34% | 0.42x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |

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
