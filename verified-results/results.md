# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T20:05:19.736580+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51657423458
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ba377550f90f819b2f61bc4691bc7044a923a638 (atomic ledger/results publication)
**Ledger generation:** 5306 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.00299 | 96.539 | 88.816 | +7.09% | -0.47% | 2.01x | 3.3 | 2026-12-24T20:05:13.017492+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 746.27 | 78.263 | 86.695 | +4.85% | -0.83% | 0.57x | 4.6 | 2026-12-24T20:05:13.017492+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XBT/USD | 48353.8 | 73.537 | 75.082 | +2.87% | +0.12% | 0.78x | 0.0 | 2026-12-24T20:05:13.017492+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 4 | VVV/USD | 33.122 | 68.713 | 66.524 | +2.23% | -0.13% | 1.29x | 8.1 | 2026-12-24T20:05:13.017492+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XRP/USD | 0.7956 | 67.541 | 73.781 | +2.75% | -0.08% | 0.41x | 1.0 | 2026-12-24T20:05:13.017492+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.11163 | 62.044 | 65.675 | +2.56% | +0.65% | 0.31x | 7.2 | 2026-12-24T20:05:13.017492+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | GBP/USD | 1.27895 | 58.557 | 57.039 | +0.32% | -0.02% | 1.16x | 0.5 | 2026-12-24T20:05:13.017492+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XLM/USD | 0.11714 | 57.045 | 59.237 | +1.67% | -0.03% | 0.80x | 1.5 | 2026-12-24T20:05:13.017492+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | CC/USD | 0.08227 | 55.185 | 63.475 | +4.14% | -0.45% | 0.40x | 1.2 | 2026-12-24T20:05:13.017492+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | VIRTUAL/USD | 0.3245 | 52.659 | 61.314 | +4.68% | -0.25% | 0.26x | 12.3 | 2026-12-24T20:05:13.017492+00:00 | Not calibrated | WEAK 26/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | ETH/USD | 1531.21 | 50.803 | 58.025 | +0.44% | -0.03% | 0.29x | 0.1 | 2026-12-24T20:05:13.017492+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | UNI/USD | 4.374 | 44.962 | 38.173 | +0.36% | -0.58% | 1.97x | 5.7 | 2026-12-24T20:05:13.017492+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 88.816 | 0.00299 | -0.47% | 2.01x |
| 2 | ZEC/USD | 86.695 | 746.27 | -0.83% | 0.57x |
| 3 | XBT/USD | 75.082 | 48353.8 | +0.12% | 0.78x |
| 4 | XRP/USD | 73.781 | 0.7956 | -0.08% | 0.41x |
| 5 | VVV/USD | 66.524 | 33.122 | -0.13% | 1.29x |
| 6 | ALGO/USD | 65.675 | 0.11163 | +0.65% | 0.31x |
| 7 | CC/USD | 63.475 | 0.08227 | -0.45% | 0.40x |
| 8 | VIRTUAL/USD | 61.314 | 0.3245 | -0.25% | 0.26x |
| 9 | XLM/USD | 59.237 | 0.11714 | -0.03% | 0.80x |
| 10 | ETH/USD | 58.025 | 1531.21 | -0.03% | 0.29x |
| 11 | GBP/USD | 57.039 | 1.27895 | -0.02% | 1.16x |
| 12 | UNI/USD | 38.173 | 4.374 | -0.58% | 1.97x |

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

- Persisted scans: 5306; predictions: 51414; observations: 3204330.
- Matured sampled outcomes across 1/6/24/48h: 152386; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1125 (sampled only; not a success-rate estimate).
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

**Writer:** 51657423458 · **Generation:** 5306 · **Legacy run:** 51657423458
**Main quote time:** 2026-12-24T20:05:19.736580+00:00 · **Legacy report time:** 2026-12-24T20:05:41.583562+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.00299 | 96.54 | -0.47% | 2.01x | STRONG 78/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 746.27 | 78.26 | -0.83% | 0.57x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 3 | XBT/USD | 48353.8 | 73.54 | +0.12% | 0.78x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 4 | VVV/USD | 33.122 | 68.71 | -0.13% | 1.29x | WEAK 44/100 | HIGH 61/100 | Watch |
| 5 | XRP/USD | 0.7956 | 67.54 | -0.08% | 0.41x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 6 | ALGO/USD | 0.11163 | 62.04 | +0.65% | 0.31x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 7 | GBP/USD | 1.27895 | 58.56 | -0.02% | 1.16x | WEAK 39/100 | HIGH 68/100 | Watch |
| 8 | XLM/USD | 0.11714 | 57.05 | -0.03% | 0.80x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 9 | CC/USD | 0.08227 | 55.19 | -0.45% | 0.40x | WEAK 33/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | VIRTUAL/USD | 0.3245 | 52.66 | -0.25% | 0.26x | WEAK 26/100 | EXTREME 87/100 | Do nothing |
| 11 | ETH/USD | 1531.21 | 50.80 | -0.03% | 0.29x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | UNI/USD | 4.374 | 44.96 | -0.58% | 1.97x | WEAK 42/100 | HIGH 61/100 | Watch |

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
