# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T13:04:57.103451+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51338203924
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2772de2b0560d8e8bdaacca50afa6e535cd4bd5d (atomic ledger/results publication)
**Ledger generation:** 5154 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00857 | 68.551 | 73.757 | +7.26% | -0.12% | 0.54x | 23.4 | 2026-12-23T13:04:50.901970+00:00 | Not calibrated | WEAK 29/100 | EXTREME 88/100 | Do nothing | WATCH |
| 2 | ONDO/USD | 0.15797 | 56.468 | 44.617 | +0.73% | -0.63% | 4.66x | 10.1 | 2026-12-23T13:04:50.901970+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |
| 3 | ASTER/USD | 0.40791 | 33.066 | 35.525 | +1.10% | +0.70% | 0.41x | 9.1 | 2026-12-23T13:04:50.901970+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.7643 | 16.851 | 28.571 | +0.53% | -0.61% | 0.13x | 14.4 | 2026-12-23T13:04:50.901970+00:00 | Not calibrated | WEAK 8/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | XTEN/USD | 0.1676 | 2.427 | 19.151 | +0.36% | -1.46% | 0.06x | 29.6 | 2026-12-23T13:04:50.901970+00:00 | Not calibrated | WEAK 0/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 73.757 | 0.00857 | -0.12% | 0.54x |
| 2 | ONDO/USD | 44.617 | 0.15797 | -0.63% | 4.66x |
| 3 | ASTER/USD | 35.525 | 0.40791 | +0.70% | 0.41x |
| 4 | TRUMP/USD | 28.571 | 0.7643 | -0.61% | 0.13x |
| 5 | XTEN/USD | 19.151 | 0.1676 | -1.46% | 0.06x |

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

- Persisted scans: 5154; predictions: 49882; observations: 3112806.
- Matured sampled outcomes across 1/6/24/48h: 146801; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1054 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51338203924 · **Generation:** 5154 · **Legacy run:** 51338203924
**Main quote time:** 2026-12-23T13:04:57.103451+00:00 · **Legacy report time:** 2026-12-23T13:05:56.549949+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00857 | 68.55 | -0.12% | 0.54x | WEAK 29/100 | EXTREME 88/100 | Do nothing |
| 2 | ONDO/USD | 0.15797 | 56.47 | -0.63% | 4.66x | MODERATE 53/100 | HIGH 67/100 | Watch |
| 3 | ASTER/USD | 0.40791 | 33.07 | +0.70% | 0.41x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |
| 4 | TRUMP/USD | 0.7643 | 16.85 | -0.61% | 0.13x | WEAK 8/100 | EXTREME 87/100 | Do nothing |
| 5 | XTEN/USD | 0.1676 | 2.43 | -1.46% | 0.06x | WEAK 0/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 30.252 | 71.13 | +0.15% | 2.82x | 8673 | STRONG 81/100 | HIGH 55/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
