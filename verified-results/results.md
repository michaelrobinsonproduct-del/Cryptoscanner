# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T04:58:01.918106+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46226823993
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 62218ae8ffc7b951b394728070905d9278571593 (atomic ledger/results publication)
**Ledger generation:** 2254 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05687 | 89.727 | 97.365 | +7.99% | -0.21% | 0.34x | 5.3 | 2026-11-29T04:57:56.991792+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | FUN/USD | 0.01049 | 62.419 | 47.895 | +3.76% | -0.10% | 3.68x | 19.1 | 2026-11-29T04:57:56.991792+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | LINK/USD | 9.131 | 55.473 | 47.375 | +1.01% | +0.13% | 1.75x | 3.4 | 2026-11-29T04:57:56.991792+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ZEC/USD | 723.57 | 52.009 | 58.257 | +0.60% | +0.34% | 0.21x | 1.9 | 2026-11-29T04:57:56.991792+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SYRUP/USD | 0.06837 | 47.028 | 53.823 | +4.49% | +0.32% | 0.16x | 17.6 | 2026-11-29T04:57:56.991792+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | TIA/USD | 0.3319 | 33.533 | 42.841 | +1.84% | -0.39% | 0.26x | 3.0 | 2026-11-29T04:57:56.991792+00:00 | Not calibrated | WEAK 22/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | TEL/USD | 0.002318 | 10.441 | 15.352 | +0.83% | -0.04% | 0.53x | 43.3 | 2026-11-29T04:57:56.991792+00:00 | Not calibrated | WEAK 0/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 97.365 | 0.05687 | -0.21% | 0.34x |
| 2 | ZEC/USD | 58.257 | 723.57 | +0.34% | 0.21x |
| 3 | SYRUP/USD | 53.823 | 0.06837 | +0.32% | 0.16x |
| 4 | FUN/USD | 47.895 | 0.01049 | -0.10% | 3.68x |
| 5 | LINK/USD | 47.375 | 9.131 | +0.13% | 1.75x |
| 6 | TIA/USD | 42.841 | 0.3319 | -0.39% | 0.26x |
| 7 | TEL/USD | 15.352 | 0.002318 | -0.04% | 0.53x |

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

- Persisted scans: 2254; predictions: 19807; observations: 1365100.
- Matured sampled outcomes across 1/6/24/48h: 49331; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46226823993 · **Generation:** 2254 · **Legacy run:** 46226823993
**Main quote time:** 2026-11-29T04:58:01.918106+00:00 · **Legacy report time:** 2026-11-29T04:58:50.523436+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05687 | 89.73 | -0.21% | 0.34x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 2 | FUN/USD | 0.01049 | 62.42 | -0.10% | 3.68x | MODERATE 56/100 | VERY_HIGH 79/100 | Watch |
| 3 | LINK/USD ⭐ | 9.131 | 55.47 | +0.13% | 1.75x | STRONG 73/100 | HIGH 55/100 | Watch |
| 4 | ZEC/USD | 723.57 | 52.01 | +0.34% | 0.21x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 5 | SYRUP/USD | 0.06837 | 47.03 | +0.32% | 0.16x | MODERATE 49/100 | EXTREME 88/100 | Do nothing |
| 6 | TIA/USD | 0.3319 | 33.53 | -0.39% | 0.26x | WEAK 22/100 | EXTREME 88/100 | Do nothing |
| 7 | TEL/USD | 0.002318 | 10.44 | -0.04% | 0.53x | WEAK 0/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 9.131 | 54.85 | +0.13% | 1.75x | 4330 | STRONG 72/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
