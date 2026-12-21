# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T13:43:16.105462+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50812336508
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 606f00a75e19da2cf00f7bb6cf636465e548658e (atomic ledger/results publication)
**Ledger generation:** 4887 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SKY/USD | 0.04524 | 47.549 | 38.937 | +1.48% | -0.20% | 1.96x | 6.6 | 2026-12-21T13:43:12.449474+00:00 | Not calibrated | WEAK 44/100 | HIGH 66/100 | Watch | WATCH |
| 2 | GEN/USD | 0.02655 | 46.325 | 51.100 | +4.45% | +0.04% | 0.50x | 26.4 | 2026-12-21T13:43:12.449474+00:00 | Not calibrated | WEAK 33/100 | EXTREME 87/100 | Do nothing | WATCH |
| 3 | AUD/USD | 0.64801 | 43.934 | 38.413 | +0.25% | +0.04% | 1.53x | 1.4 | 2026-12-21T13:43:12.449474+00:00 | Not calibrated | MODERATE 57/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ENSO/USD | 0.3279 | 42.667 | 59.222 | +5.13% | -5.29% | 1.84x | 15.2 | 2026-12-21T13:43:12.449474+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 5 | PIEVERSE/USD | 3.7856 | 40.005 | 30.148 | +0.48% | -1.03% | 3.33x | 13.0 | 2026-12-21T13:43:12.449474+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | DRIFT/USD | 0.005922 | 30.594 | 29.349 | +0.36% | -0.27% | 1.26x | 8.4 | 2026-12-21T13:43:12.449474+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 7 | PROS/USD | 0.6724 | 27.092 | 30.686 | +0.75% | -0.22% | 0.75x | 13.4 | 2026-12-21T13:43:12.449474+00:00 | Not calibrated | WEAK 14/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 8 | DCR/USD | 7.464 | 26.172 | 28.143 | +0.28% | +0.01% | 0.80x | 10.7 | 2026-12-21T13:43:12.449474+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENSO/USD | 59.222 | 0.3279 | -5.29% | 1.84x |
| 2 | GEN/USD | 51.100 | 0.02655 | +0.04% | 0.50x |
| 3 | SKY/USD | 38.937 | 0.04524 | -0.20% | 1.96x |
| 4 | AUD/USD | 38.413 | 0.64801 | +0.04% | 1.53x |
| 5 | PROS/USD | 30.686 | 0.6724 | -0.22% | 0.75x |
| 6 | PIEVERSE/USD | 30.148 | 3.7856 | -1.03% | 3.33x |
| 7 | DRIFT/USD | 29.349 | 0.005922 | -0.27% | 1.26x |
| 8 | DCR/USD | 28.143 | 7.464 | +0.01% | 0.80x |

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

- Persisted scans: 4887; predictions: 47838; observations: 2952868.
- Matured sampled outcomes across 1/6/24/48h: 141020; gap abstentions: 47490. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50812336508 · **Generation:** 4887 · **Legacy run:** 50812336508
**Main quote time:** 2026-12-21T13:43:16.105462+00:00 · **Legacy report time:** 2026-12-21T13:43:48.721508+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD | 0.04524 | 47.55 | -0.20% | 1.96x | WEAK 44/100 | HIGH 66/100 | Watch |
| 2 | GEN/USD | 0.02655 | 46.33 | +0.04% | 0.50x | WEAK 33/100 | EXTREME 87/100 | Do nothing |
| 3 | AUD/USD | 0.64801 | 43.93 | +0.04% | 1.53x | MODERATE 57/100 | HIGH 55/100 | Watch |
| 4 | ENSO/USD | 0.3279 | 42.67 | -5.29% | 1.84x | WEAK 36/100 | VERY_HIGH 83/100 | Do nothing |
| 5 | PIEVERSE/USD | 3.7856 | 40.01 | -1.03% | 3.33x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 6 | DRIFT/USD | 0.005922 | 30.59 | -0.27% | 1.26x | WEAK 25/100 | VERY_HIGH 73/100 | Do nothing |
| 7 | PROS/USD | 0.6724 | 27.09 | -0.22% | 0.75x | WEAK 14/100 | VERY_HIGH 79/100 | Do nothing |
| 8 | DCR/USD | 7.464 | 26.17 | +0.01% | 0.80x | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing |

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
