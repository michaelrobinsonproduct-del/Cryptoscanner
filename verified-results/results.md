# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T21:14:37.171034+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51438711683
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d81acdce8c0141de54a9f46725e8b13a5e601da7 (atomic ledger/results publication)
**Ledger generation:** 5196 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.554 | 96.237 | 88.188 | +6.74% | -0.01% | 1.81x | 11.1 | 2026-12-23T21:14:30.380585+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 2 | VIRTUAL/USD | 0.31 | 76.344 | 61.022 | +4.84% | +0.06% | 3.72x | 9.7 | 2026-12-23T21:14:30.380585+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1256 | 72.638 | 62.374 | +3.29% | -0.95% | 3.93x | 15.9 | 2026-12-23T21:14:30.380585+00:00 | Not calibrated | MODERATE 61/100 | HIGH 67/100 | Watch | WATCH |
| 4 | RIVER/USD | 1.2177 | 70.495 | 70.362 | +9.21% | +0.07% | 0.98x | 14.0 | 2026-12-23T21:14:30.380585+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | JTO/USD | 0.15932 | 67.068 | 74.248 | +8.13% | -0.18% | 0.37x | 6.9 | 2026-12-23T21:14:30.380585+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | MON/USD | 0.00842 | 66.337 | 70.857 | +5.38% | -0.47% | 0.79x | 11.9 | 2026-12-23T21:14:30.380585+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 7 | ONDO/USD | 0.16177 | 57.358 | 59.346 | +3.16% | +0.01% | 0.80x | 8.0 | 2026-12-23T21:14:30.380585+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 8 | TAO/USD | 167.9918 | 54.698 | 53.310 | +0.40% | -0.23% | 1.25x | 9.0 | 2026-12-23T21:14:30.380585+00:00 | Not calibrated | WEAK 37/100 | HIGH 61/100 | Watch | WATCH |
| 9 | PUMP/USD | 0.002727 | 52.092 | 64.765 | +3.81% | -0.73% | 0.10x | 11.0 | 2026-12-23T21:14:30.380585+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | SKY/USD | 0.04474 | 46.890 | 34.874 | +0.29% | -0.13% | 2.27x | 4.5 | 2026-12-23T21:14:30.380585+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |
| 11 | XTEN/USD | 0.1676 | 36.664 | 21.365 | +0.36% | +0.06% | 19.98x | 24.0 | 2026-12-23T21:14:30.380585+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 88.188 | 31.554 | -0.01% | 1.81x |
| 2 | JTO/USD | 74.248 | 0.15932 | -0.18% | 0.37x |
| 3 | MON/USD | 70.857 | 0.00842 | -0.47% | 0.79x |
| 4 | RIVER/USD | 70.362 | 1.2177 | +0.07% | 0.98x |
| 5 | PUMP/USD | 64.765 | 0.002727 | -0.73% | 0.10x |
| 6 | ENA/USD | 62.374 | 0.1256 | -0.95% | 3.93x |
| 7 | VIRTUAL/USD | 61.022 | 0.31 | +0.06% | 3.72x |
| 8 | ONDO/USD | 59.346 | 0.16177 | +0.01% | 0.80x |
| 9 | TAO/USD | 53.310 | 167.9918 | -0.23% | 1.25x |
| 10 | SKY/USD | 34.874 | 0.04474 | -0.13% | 2.27x |
| 11 | XTEN/USD | 21.365 | 0.1676 | +0.06% | 19.98x |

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

- Persisted scans: 5196; predictions: 50202; observations: 3138048.
- Matured sampled outcomes across 1/6/24/48h: 148045; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1072 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51438711683 · **Generation:** 5196 · **Legacy run:** 51438711683
**Main quote time:** 2026-12-23T21:14:37.171034+00:00 · **Legacy report time:** 2026-12-23T21:15:27.975153+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 31.554 | 96.24 | -0.01% | 1.81x | MODERATE 63/100 | HIGH 67/100 | Watch |
| 2 | VIRTUAL/USD | 0.31 | 76.34 | +0.06% | 3.72x | STRONG 83/100 | HIGH 60/100 | Watch |
| 3 | ENA/USD | 0.1256 | 72.64 | -0.95% | 3.93x | MODERATE 61/100 | HIGH 67/100 | Watch |
| 4 | RIVER/USD | 1.2177 | 70.49 | +0.07% | 0.98x | MODERATE 50/100 | VERY_HIGH 73/100 | Watch |
| 5 | JTO/USD | 0.15932 | 67.07 | -0.18% | 0.37x | WEAK 39/100 | VERY_HIGH 81/100 | Watch |
| 6 | MON/USD | 0.00842 | 66.34 | -0.47% | 0.79x | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing |
| 7 | ONDO/USD | 0.16177 | 57.36 | +0.01% | 0.80x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 8 | TAO/USD | 167.9918 | 54.70 | -0.23% | 1.25x | WEAK 37/100 | HIGH 61/100 | Watch |
| 9 | PUMP/USD | 0.002727 | 52.09 | -0.73% | 0.10x | WEAK 26/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | SKY/USD | 0.04474 | 46.89 | -0.13% | 2.27x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 11 | XTEN/USD | 0.1676 | 36.66 | +0.06% | 19.98x | MODERATE 53/100 | VERY_HIGH 79/100 | Watch |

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
