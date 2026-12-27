# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T10:27:23.353696+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52093942900
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e755ed5bdb324ad4703b37bdf270af4027d2fe54 (atomic ledger/results publication)
**Ledger generation:** 5563 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.6502 | 70.736 | 56.938 | +2.34% | -0.24% | 3.10x | 1.1 | 2026-12-27T10:27:13.614968+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 2 | STRK/USD | 0.06347 | 69.547 | 59.368 | +4.03% | -0.14% | 2.09x | 14.2 | 2026-12-27T10:27:13.614968+00:00 | Not calibrated | MODERATE 60/100 | HIGH 67/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10817 | 66.211 | 51.765 | +1.89% | -0.11% | 3.39x | 3.7 | 2026-12-27T10:27:13.614968+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 60.37 | 66.145 | 59.429 | +0.75% | +0.03% | 1.66x | 1.7 | 2026-12-27T10:27:13.614968+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XBT/USD | 49761.3 | 60.284 | 61.567 | +0.94% | +0.19% | 0.78x | 0.0 | 2026-12-27T10:27:13.614968+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ETH/USD | 1593.37 | 57.598 | 61.702 | +0.97% | +0.08% | 0.55x | 0.1 | 2026-12-27T10:27:13.614968+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | CC/USD | 0.09131 | 54.731 | 39.293 | +1.14% | +0.09% | 3.54x | 5.5 | 2026-12-27T10:27:13.614968+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 8 | ZEC/USD | 807.76 | 50.749 | 57.412 | +0.51% | +0.04% | 0.31x | 2.4 | 2026-12-27T10:27:13.614968+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | CAP/USD | 0.108526 | 49.192 | 35.795 | +0.29% | -0.32% | 17.44x | 0.1 | 2026-12-27T10:27:13.614968+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 10 | SHIB/USD | 3.181e-06 | 45.978 | 30.821 | +0.38% | +0.03% | 4.97x | 6.3 | 2026-12-27T10:27:13.614968+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |
| 11 | NIGHT/USD | 0.03906 | 45.633 | 51.481 | +1.88% | -0.15% | 0.49x | 2.6 | 2026-12-27T10:27:13.614968+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XLM/USD | 0.115951 | 41.465 | 43.347 | +0.39% | -0.08% | 0.85x | 0.1 | 2026-12-27T10:27:13.614968+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 61.702 | 1593.37 | +0.08% | 0.55x |
| 2 | XBT/USD | 61.567 | 49761.3 | +0.19% | 0.78x |
| 3 | SOL/USD | 59.429 | 60.37 | +0.03% | 1.66x |
| 4 | STRK/USD | 59.368 | 0.06347 | -0.14% | 2.09x |
| 5 | ZEC/USD | 57.412 | 807.76 | +0.04% | 0.31x |
| 6 | UNI/USD | 56.938 | 4.6502 | -0.24% | 3.10x |
| 7 | ALGO/USD | 51.765 | 0.10817 | -0.11% | 3.39x |
| 8 | NIGHT/USD | 51.481 | 0.03906 | -0.15% | 0.49x |
| 9 | XLM/USD | 43.347 | 0.115951 | -0.08% | 0.85x |
| 10 | CC/USD | 39.293 | 0.09131 | +0.09% | 3.54x |
| 11 | CAP/USD | 35.795 | 0.108526 | -0.32% | 17.44x |
| 12 | SHIB/USD | 30.821 | 3.181e-06 | +0.03% | 4.97x |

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

- Persisted scans: 5563; predictions: 53632; observations: 3359347.
- Matured sampled outcomes across 1/6/24/48h: 162553; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52093942900 · **Generation:** 5563 · **Legacy run:** 52093942900
**Main quote time:** 2026-12-27T10:27:23.353696+00:00 · **Legacy report time:** 2026-12-27T10:27:54.737292+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 4.6502 | 70.74 | -0.24% | 3.10x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 2 | STRK/USD | 0.06347 | 69.55 | -0.14% | 2.09x | MODERATE 60/100 | HIGH 67/100 | Watch |
| 3 | ALGO/USD | 0.10817 | 66.21 | -0.11% | 3.39x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD | 60.37 | 66.15 | +0.03% | 1.66x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 5 | XBT/USD | 49761.3 | 60.28 | +0.19% | 0.78x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 6 | ETH/USD | 1593.37 | 57.60 | +0.08% | 0.55x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 7 | CC/USD ⭐ | 0.09131 | 54.73 | +0.09% | 3.54x | STRONG 82/100 | HIGH 60/100 | Watch |
| 8 | ZEC/USD | 807.76 | 50.75 | +0.04% | 0.31x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 9 | CAP/USD | 0.108526 | 49.19 | -0.32% | 17.44x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 10 | SHIB/USD | 3.181e-06 | 45.98 | +0.03% | 4.97x | MODERATE 68/100 | HIGH 67/100 | Watch |
| 11 | NIGHT/USD | 0.03906 | 45.63 | -0.15% | 0.49x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XLM/USD | 0.115951 | 41.47 | -0.08% | 0.85x | WEAK 26/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09131 | 57.00 | +0.09% | 3.54x | 4924 | STRONG 83/100 | HIGH 60/100 | Watch |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
