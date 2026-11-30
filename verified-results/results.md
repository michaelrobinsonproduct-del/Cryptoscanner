# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T11:39:13.918703+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46410582310
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 554c7f86bc11c5be81c75d6d70e4331cabfad90f (atomic ledger/results publication)
**Ledger generation:** 2439 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0581286 | 75.227 | 62.995 | +1.20% | -0.55% | 2.99x | 0.9 | 2026-11-30T11:39:05.773390+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.9867 | 73.715 | 60.883 | +1.10% | -0.43% | 8.79x | 3.7 | 2026-11-30T11:39:05.773390+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1660.38 | 66.975 | 57.441 | +0.35% | -0.12% | 2.01x | 0.1 | 2026-11-30T11:39:05.773390+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SKY/USD | 0.04914 | 60.673 | 64.928 | +4.89% | -0.95% | 1.05x | 6.1 | 2026-11-30T11:39:05.773390+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | ZEC/USD | 766.66 | 58.458 | 69.497 | +2.16% | -0.87% | 0.33x | 1.3 | 2026-11-30T11:39:05.773390+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | PEPE/USD | 3.485e-06 | 52.801 | 44.593 | +0.40% | -0.40% | 2.02x | 2.9 | 2026-11-30T11:39:05.773390+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PONS/USD | 0.121 | 52.173 | 36.342 | +1.17% | +0.17% | 5.91x | 8.3 | 2026-11-30T11:39:05.773390+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 8 | XLM/USD | 0.122792 | 45.988 | 48.870 | +0.64% | -0.42% | 0.92x | 2.4 | 2026-11-30T11:39:05.773390+00:00 | Not calibrated | WEAK 28/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | AAVE/USD | 92.66 | 44.578 | 41.772 | +1.15% | -0.09% | 1.32x | 4.3 | 2026-11-30T11:39:05.773390+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |
| 10 | SHIB/USD | 3.658e-06 | 42.003 | 44.126 | +1.92% | -0.52% | 1.05x | 5.5 | 2026-11-30T11:39:05.773390+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 11 | DOT/USD | 0.6407 | 40.765 | 42.863 | +1.59% | -0.45% | 1.02x | 1.6 | 2026-11-30T11:39:05.773390+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | AVAX/USD | 6.421 | 37.617 | 41.446 | +0.55% | -0.23% | 0.73x | 4.7 | 2026-11-30T11:39:05.773390+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 69.497 | 766.66 | -0.87% | 0.33x |
| 2 | SKY/USD | 64.928 | 0.04914 | -0.95% | 1.05x |
| 3 | XDG/USD | 62.995 | 0.0581286 | -0.55% | 2.99x |
| 4 | NEAR/USD | 60.883 | 2.9867 | -0.43% | 8.79x |
| 5 | ETH/USD | 57.441 | 1660.38 | -0.12% | 2.01x |
| 6 | XLM/USD | 48.870 | 0.122792 | -0.42% | 0.92x |
| 7 | PEPE/USD | 44.593 | 3.485e-06 | -0.40% | 2.02x |
| 8 | SHIB/USD | 44.126 | 3.658e-06 | -0.52% | 1.05x |
| 9 | DOT/USD | 42.863 | 0.6407 | -0.45% | 1.02x |
| 10 | AAVE/USD | 41.772 | 92.66 | -0.09% | 1.32x |
| 11 | AVAX/USD | 41.446 | 6.421 | -0.23% | 0.73x |
| 12 | PONS/USD | 36.342 | 0.121 | +0.17% | 5.91x |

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

- Persisted scans: 2439; predictions: 21614; observations: 1477758.
- Matured sampled outcomes across 1/6/24/48h: 55774; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46410582310 · **Generation:** 2439 · **Legacy run:** 46410582310
**Main quote time:** 2026-11-30T11:39:13.918703+00:00 · **Legacy report time:** 2026-11-30T11:40:06.501712+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD | 0.0581286 | 75.23 | -0.55% | 2.99x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | NEAR/USD | 2.9867 | 73.71 | -0.43% | 8.79x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1660.38 | 66.97 | -0.12% | 2.01x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 4 | SKY/USD | 0.04914 | 60.67 | -0.95% | 1.05x | WEAK 40/100 | VERY_HIGH 73/100 | Watch |
| 5 | ZEC/USD | 766.66 | 58.46 | -0.87% | 0.33x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | PEPE/USD | 3.485e-06 | 52.80 | -0.40% | 2.02x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 7 | PONS/USD | 0.121 | 52.17 | +0.17% | 5.91x | STRONG 71/100 | HIGH 60/100 | Watch |
| 8 | XLM/USD | 0.122792 | 45.99 | -0.42% | 0.92x | WEAK 28/100 | HIGH 68/100 | Do nothing |
| 9 | AAVE/USD | 92.66 | 44.58 | -0.09% | 1.32x | WEAK 42/100 | HIGH 66/100 | Watch |
| 10 | SHIB/USD | 3.658e-06 | 42.00 | -0.52% | 1.05x | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing |
| 11 | DOT/USD | 0.6407 | 40.77 | -0.45% | 1.02x | WEAK 30/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | AVAX/USD | 6.421 | 37.62 | -0.23% | 0.73x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |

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
