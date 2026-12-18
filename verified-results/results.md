# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T13:32:22.994197+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50304464421
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c6dca296bb52df67b15f1a7da0dbdf46ff311b68 (atomic ledger/results publication)
**Ledger generation:** 4590 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 64.01 | 84.768 | 70.236 | +2.40% | -0.09% | 3.44x | 3.1 | 2026-12-18T13:32:16.250676+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 26.515 | 68.491 | 53.772 | +1.64% | -0.06% | 5.35x | 9.8 | 2026-12-18T13:32:16.250676+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.1027 | 60.555 | 57.441 | +0.63% | -0.93% | 1.78x | 3.9 | 2026-12-18T13:32:16.250676+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.002617 | 60.131 | 61.898 | +3.85% | -0.08% | 0.86x | 7.6 | 2026-12-18T13:32:16.250676+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 5 | AUD/USD | 0.64675 | 55.931 | 40.900 | +0.34% | +0.01% | 7.81x | 1.7 | 2026-12-18T13:32:16.250676+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 6 | CC/USD | 0.07506 | 55.248 | 56.892 | +2.56% | -0.45% | 1.06x | 1.3 | 2026-12-18T13:32:16.250676+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 7 | VELO/USD | 0.001507 | 49.412 | 58.620 | +8.26% | -2.35% | 1.25x | 39.7 | 2026-12-18T13:32:16.250676+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.280266 | 45.377 | 45.988 | +0.74% | +0.04% | 0.92x | 0.0 | 2026-12-18T13:32:16.250676+00:00 | Not calibrated | WEAK 43/100 | HIGH 62/100 | Watch | WATCH |
| 9 | LINK/USD | 7.49369 | 45.334 | 53.315 | +0.60% | -0.56% | 0.48x | 6.3 | 2026-12-18T13:32:16.250676+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | MON/USD | 0.00802 | 36.801 | 42.749 | +0.63% | -0.62% | 0.71x | 25.0 | 2026-12-18T13:32:16.250676+00:00 | Not calibrated | WEAK 13/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 70.236 | 64.01 | -0.09% | 3.44x |
| 2 | PUMP/USD | 61.898 | 0.002617 | -0.08% | 0.86x |
| 3 | VELO/USD | 58.620 | 0.001507 | -2.35% | 1.25x |
| 4 | ALGO/USD | 57.441 | 0.1027 | -0.93% | 1.78x |
| 5 | CC/USD | 56.892 | 0.07506 | -0.45% | 1.06x |
| 6 | VVV/USD | 53.772 | 26.515 | -0.06% | 5.35x |
| 7 | LINK/USD | 53.315 | 7.49369 | -0.56% | 0.48x |
| 8 | TRX/USD | 45.988 | 0.280266 | +0.04% | 0.92x |
| 9 | MON/USD | 42.749 | 0.00802 | -0.62% | 0.71x |
| 10 | AUD/USD | 40.900 | 0.64675 | +0.01% | 7.81x |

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

- Persisted scans: 4590; predictions: 44947; observations: 2773924.
- Matured sampled outcomes across 1/6/24/48h: 134501; gap abstentions: 41255. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50304464421 · **Generation:** 4590 · **Legacy run:** 50304464421
**Main quote time:** 2026-12-18T13:32:22.994197+00:00 · **Legacy report time:** 2026-12-18T13:33:00.686420+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 64.01 | 84.77 | -0.09% | 3.44x | STRONG 72/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 26.515 | 68.49 | -0.06% | 5.35x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 3 | ALGO/USD | 0.1027 | 60.55 | -0.93% | 1.78x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 4 | PUMP/USD | 0.002617 | 60.13 | -0.08% | 0.86x | WEAK 35/100 | HIGH 68/100 | Watch |
| 5 | AUD/USD | 0.64675 | 55.93 | +0.01% | 7.81x | STRONG 73/100 | HIGH 55/100 | Watch |
| 6 | CC/USD | 0.07506 | 55.25 | -0.45% | 1.06x | WEAK 38/100 | HIGH 68/100 | Watch |
| 7 | VELO/USD | 0.001507 | 49.41 | -2.35% | 1.25x | WEAK 20/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | TRX/USD | 0.280266 | 45.38 | +0.04% | 0.92x | WEAK 43/100 | HIGH 62/100 | Watch |
| 9 | LINK/USD | 7.49369 | 45.33 | -0.56% | 0.48x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | MON/USD | 0.00802 | 36.80 | -0.62% | 0.71x | WEAK 13/100 | EXTREME 88/100 | Do nothing |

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
