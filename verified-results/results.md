# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T13:44:07.088103+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51346161298
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 32e67f582ebaa6e97fc2c342ae762b4d310c22ac (atomic ledger/results publication)
**Ledger generation:** 5158 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00846 | 72.535 | 76.056 | +5.88% | -0.94% | 1.12x | 11.9 | 2026-12-23T13:44:02.977879+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | VVV/USD | 30.033 | 57.631 | 57.537 | +1.59% | -0.63% | 1.33x | 8.0 | 2026-12-23T13:44:02.977879+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 3 | RIVER/USD | 1.2387 | 50.549 | 55.519 | +11.09% | -0.01% | 0.51x | 43.6 | 2026-12-23T13:44:02.977879+00:00 | Not calibrated | WEAK 15/100 | EXTREME 100/100 | Do nothing | WATCH |
| 4 | ASTER/USD | 0.41074 | 37.834 | 38.673 | +1.80% | +0.56% | 0.63x | 12.9 | 2026-12-23T13:44:02.977879+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | XTEN/USD | 0.1689 | 37.313 | 24.389 | +1.14% | -0.42% | 4.73x | 29.7 | 2026-12-23T13:44:02.977879+00:00 | Not calibrated | WEAK 39/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | KSM/USD | 2.067 | 25.861 | 29.746 | +0.83% | -0.19% | 0.71x | 14.5 | 2026-12-23T13:44:02.977879+00:00 | Not calibrated | WEAK 13/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 76.056 | 0.00846 | -0.94% | 1.12x |
| 2 | VVV/USD | 57.537 | 30.033 | -0.63% | 1.33x |
| 3 | RIVER/USD | 55.519 | 1.2387 | -0.01% | 0.51x |
| 4 | ASTER/USD | 38.673 | 0.41074 | +0.56% | 0.63x |
| 5 | KSM/USD | 29.746 | 2.067 | -0.19% | 0.71x |
| 6 | XTEN/USD | 24.389 | 0.1689 | -0.42% | 4.73x |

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

- Persisted scans: 5158; predictions: 49904; observations: 3115210.
- Matured sampled outcomes across 1/6/24/48h: 146880; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1058 (sampled only; not a success-rate estimate).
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

**Writer:** 51346161298 · **Generation:** 5158 · **Legacy run:** 51346161298
**Main quote time:** 2026-12-23T13:44:07.088103+00:00 · **Legacy report time:** 2026-12-23T13:44:54.088537+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00846 | 72.54 | -0.94% | 1.12x | WEAK 41/100 | VERY_HIGH 74/100 | Watch |
| 2 | VVV/USD | 30.033 | 57.63 | -0.63% | 1.33x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 3 | RIVER/USD | 1.2387 | 50.55 | -0.01% | 0.51x | WEAK 15/100 | EXTREME 100/100 | Do nothing |
| 4 | ASTER/USD | 0.41074 | 37.83 | +0.56% | 0.63x | WEAK 44/100 | VERY_HIGH 81/100 | Watch |
| 5 | XTEN/USD | 0.1689 | 37.31 | -0.42% | 4.73x | WEAK 39/100 | EXTREME 85/100 | Do nothing |
| 6 | KSM/USD | 2.067 | 25.86 | -0.19% | 0.71x | WEAK 13/100 | EXTREME 94/100 | Do nothing |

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
