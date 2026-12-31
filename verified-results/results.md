# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T17:07:03.379450+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53003518683
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7ef5e56c83319a65225fd68a248b7126f6f3e399 (atomic ledger/results publication)
**Ledger generation:** 6070 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 69.52 | 92.447 | 89.720 | +5.06% | -0.14% | 1.34x | 1.4 | 2026-12-31T17:06:56.453044+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 1009.83 | 75.096 | 81.163 | +3.74% | -0.15% | 0.47x | 0.1 | 2026-12-31T17:06:56.453044+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | SOMI/USD | 0.1901 | 63.942 | 68.288 | +8.88% | -1.34% | 1.24x | 15.8 | 2026-12-31T17:06:56.453044+00:00 | Not calibrated | WEAK 37/100 | EXTREME 90/100 | Do nothing | WATCH |
| 4 | ACU/USD | 0.1108 | 56.424 | 67.599 | +5.42% | -0.81% | 0.29x | 9.0 | 2026-12-31T17:06:56.453044+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 5 | STRK/USD | 0.07495 | 56.258 | 63.937 | +1.85% | -0.45% | 0.46x | 8.0 | 2026-12-31T17:06:56.453044+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | CC/USD | 0.0986 | 54.257 | 60.072 | +1.30% | +0.02% | 0.41x | 8.1 | 2026-12-31T17:06:56.453044+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.003553 | 52.803 | 60.928 | +2.04% | -0.25% | 0.31x | 8.4 | 2026-12-31T17:06:56.453044+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | PAXG/USD | 3556.36 | 46.066 | 51.100 | +1.41% | +0.17% | 0.41x | 2.0 | 2026-12-31T17:06:56.453044+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ATOM/USD | 0.9485 | 43.364 | 52.336 | +3.57% | -0.62% | 0.41x | 10.5 | 2026-12-31T17:06:56.453044+00:00 | Not calibrated | WEAK 22/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | GRASS/USD | 0.3376 | 38.620 | 43.421 | +2.30% | -0.27% | 0.65x | 14.8 | 2026-12-31T17:06:56.453044+00:00 | Not calibrated | WEAK 19/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | POPCAT/USD | 0.02601 | 36.103 | 40.523 | +3.05% | +0.74% | 0.19x | 27.0 | 2026-12-31T17:06:56.453044+00:00 | Not calibrated | WEAK 38/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 89.720 | 69.52 | -0.14% | 1.34x |
| 2 | ZEC/USD | 81.163 | 1009.83 | -0.15% | 0.47x |
| 3 | SOMI/USD | 68.288 | 0.1901 | -1.34% | 1.24x |
| 4 | ACU/USD | 67.599 | 0.1108 | -0.81% | 0.29x |
| 5 | STRK/USD | 63.937 | 0.07495 | -0.45% | 0.46x |
| 6 | PUMP/USD | 60.928 | 0.003553 | -0.25% | 0.31x |
| 7 | CC/USD | 60.072 | 0.0986 | +0.02% | 0.41x |
| 8 | ATOM/USD | 52.336 | 0.9485 | -0.62% | 0.41x |
| 9 | PAXG/USD | 51.100 | 3556.36 | +0.17% | 0.41x |
| 10 | GRASS/USD | 43.421 | 0.3376 | -0.27% | 0.65x |
| 11 | POPCAT/USD | 40.523 | 0.02601 | +0.74% | 0.19x |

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

- Persisted scans: 6070; predictions: 58859; observations: 3665893.
- Matured sampled outcomes across 1/6/24/48h: 181387; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1280 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53003518683 · **Generation:** 6070 · **Legacy run:** 53003518683
**Main quote time:** 2026-12-31T17:07:03.379450+00:00 · **Legacy report time:** 2026-12-31T17:07:37.788153+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 69.52 | 92.45 | -0.14% | 1.34x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 1009.83 | 75.10 | -0.15% | 0.47x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 3 | SOMI/USD | 0.1901 | 63.94 | -1.34% | 1.24x | WEAK 37/100 | EXTREME 90/100 | Do nothing |
| 4 | ACU/USD | 0.1108 | 56.42 | -0.81% | 0.29x | WEAK 33/100 | VERY_HIGH 81/100 | Do nothing |
| 5 | STRK/USD | 0.07495 | 56.26 | -0.45% | 0.46x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | CC/USD | 0.0986 | 54.26 | +0.02% | 0.41x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 7 | PUMP/USD | 0.003553 | 52.80 | -0.25% | 0.31x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | PAXG/USD | 3556.36 | 46.07 | +0.17% | 0.41x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 9 | ATOM/USD | 0.9485 | 43.36 | -0.62% | 0.41x | WEAK 22/100 | EXTREME 87/100 | Do nothing |
| 10 | GRASS/USD | 0.3376 | 38.62 | -0.27% | 0.65x | WEAK 19/100 | EXTREME 87/100 | Do nothing |
| 11 | POPCAT/USD | 0.02601 | 36.10 | +0.74% | 0.19x | WEAK 38/100 | EXTREME 87/100 | Do nothing |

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
