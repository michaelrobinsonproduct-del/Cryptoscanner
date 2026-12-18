# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T05:13:16.606125+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50229387756
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d914894848429b226302b4448ef29c8a876388fb (atomic ledger/results publication)
**Ledger generation:** 4558 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.2415 | 71.467 | 57.111 | +0.52% | -0.13% | 3.64x | 3.1 | 2026-12-18T05:13:08.210718+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SUI/USD | 0.5605 | 66.032 | 56.352 | +0.45% | -0.51% | 2.23x | 3.6 | 2026-12-18T05:13:08.210718+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10349 | 55.797 | 59.484 | +1.40% | -0.08% | 0.67x | 10.6 | 2026-12-18T05:13:08.210718+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 4 | HYPE/USD | 63.1 | 55.667 | 60.815 | +0.94% | +0.29% | 0.34x | 1.6 | 2026-12-18T05:13:08.210718+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | LINK/USD | 7.4979 | 53.426 | 57.826 | +0.65% | -0.09% | 0.61x | 3.5 | 2026-12-18T05:13:08.210718+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | MON/USD | 0.00813 | 51.122 | 57.277 | +2.01% | -0.12% | 0.45x | 12.3 | 2026-12-18T05:13:08.210718+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 7 | QNT/USD | 116.13 | 44.865 | 44.005 | +0.65% | -0.08% | 1.12x | 3.4 | 2026-12-18T05:13:08.210718+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | ENA/USD | 0.1169 | 44.197 | 54.908 | +1.21% | -0.34% | 0.10x | 17.2 | 2026-12-18T05:13:08.210718+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | AUD/USD | 0.64668 | 43.892 | 41.274 | +0.32% | +0.03% | 1.25x | 1.5 | 2026-12-18T05:13:08.210718+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 10 | TRX/USD | 0.279617 | 41.194 | 43.239 | +0.51% | +0.07% | 0.76x | 1.4 | 2026-12-18T05:13:08.210718+00:00 | Not calibrated | WEAK 41/100 | HIGH 62/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5731 | 35.037 | 42.336 | +0.61% | -0.24% | 0.39x | 3.5 | 2026-12-18T05:13:08.210718+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 60.815 | 63.1 | +0.29% | 0.34x |
| 2 | ALGO/USD | 59.484 | 0.10349 | -0.08% | 0.67x |
| 3 | LINK/USD | 57.826 | 7.4979 | -0.09% | 0.61x |
| 4 | MON/USD | 57.277 | 0.00813 | -0.12% | 0.45x |
| 5 | NEAR/USD | 57.111 | 2.2415 | -0.13% | 3.64x |
| 6 | SUI/USD | 56.352 | 0.5605 | -0.51% | 2.23x |
| 7 | ENA/USD | 54.908 | 0.1169 | -0.34% | 0.10x |
| 8 | QNT/USD | 44.005 | 116.13 | -0.08% | 1.12x |
| 9 | TRX/USD | 43.239 | 0.279617 | +0.07% | 0.76x |
| 10 | DOT/USD | 42.336 | 0.5731 | -0.24% | 0.39x |
| 11 | AUD/USD | 41.274 | 0.64668 | +0.03% | 1.25x |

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

- Persisted scans: 4558; predictions: 44566; observations: 2754741.
- Matured sampled outcomes across 1/6/24/48h: 132970; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50229387756 · **Generation:** 4558 · **Legacy run:** 50229387756
**Main quote time:** 2026-12-18T05:13:16.606125+00:00 · **Legacy report time:** 2026-12-18T05:13:54.052353+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.2415 | 71.47 | -0.13% | 3.64x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | SUI/USD | 0.5605 | 66.03 | -0.51% | 2.23x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 3 | ALGO/USD | 0.10349 | 55.80 | -0.08% | 0.67x | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing |
| 4 | HYPE/USD | 63.1 | 55.67 | +0.29% | 0.34x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 5 | LINK/USD | 7.4979 | 53.43 | -0.09% | 0.61x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | MON/USD | 0.00813 | 51.12 | -0.12% | 0.45x | WEAK 26/100 | VERY_HIGH 82/100 | Do nothing |
| 7 | QNT/USD | 116.13 | 44.87 | -0.08% | 1.12x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 8 | ENA/USD | 0.1169 | 44.20 | -0.34% | 0.10x | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | AUD/USD | 0.64668 | 43.89 | +0.03% | 1.25x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 10 | TRX/USD | 0.279617 | 41.19 | +0.07% | 0.76x | WEAK 41/100 | HIGH 62/100 | Watch |
| 11 | DOT/USD | 0.5731 | 35.04 | -0.24% | 0.39x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |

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
