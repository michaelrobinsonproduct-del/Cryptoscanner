# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T20:49:04.798778+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47199173500
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 416d992aa511ca62f4b6f7ea0a470b4a4c1c06a1 (atomic ledger/results publication)
**Ledger generation:** 2907 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05043 | 89.030 | 92.444 | +5.77% | -0.28% | 0.80x | 2.0 | 2026-12-03T20:48:59.341219+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.3283 | 84.728 | 89.561 | +5.95% | +0.40% | 0.32x | 14.1 | 2026-12-03T20:48:59.341219+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | INJ/USD | 6.175 | 79.082 | 70.927 | +2.51% | -0.23% | 1.93x | 3.2 | 2026-12-03T20:48:59.341219+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XAUT/USD | 3727.2 | 68.687 | 62.848 | +2.62% | +0.03% | 1.57x | 0.3 | 2026-12-03T20:48:59.341219+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PAXG/USD | 3727.34 | 67.992 | 73.120 | +2.70% | +0.03% | 0.47x | 1.6 | 2026-12-03T20:48:59.341219+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SHX/USD | 0.003355 | 57.763 | 62.870 | +4.84% | +0.09% | 0.44x | 6.0 | 2026-12-03T20:48:59.341219+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | TRIA/USD | 0.0026 | 54.037 | 62.427 | +8.06% | -1.15% | 0.73x | 26.9 | 2026-12-03T20:48:59.341219+00:00 | Not calibrated | WEAK 22/100 | EXTREME 100/100 | Do nothing | WATCH |
| 8 | TRUMP/USD | 0.8031 | 53.724 | 61.649 | +3.55% | -0.36% | 0.39x | 8.7 | 2026-12-03T20:48:59.341219+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PEARL/USD | 1.4939 | 43.165 | 57.146 | +2.08% | -1.87% | 0.54x | 11.4 | 2026-12-03T20:48:59.341219+00:00 | Not calibrated | WEAK 22/100 | EXTREME 86/100 | Do nothing | WATCH |
| 10 | XPL/USD | 0.04598 | 37.322 | 39.906 | +1.17% | +0.15% | 0.67x | 4.3 | 2026-12-03T20:48:59.341219+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 92.444 | 0.05043 | -0.28% | 0.80x |
| 2 | NEAR/USD | 89.561 | 3.3283 | +0.40% | 0.32x |
| 3 | PAXG/USD | 73.120 | 3727.34 | +0.03% | 0.47x |
| 4 | INJ/USD | 70.927 | 6.175 | -0.23% | 1.93x |
| 5 | SHX/USD | 62.870 | 0.003355 | +0.09% | 0.44x |
| 6 | XAUT/USD | 62.848 | 3727.2 | +0.03% | 1.57x |
| 7 | TRIA/USD | 62.427 | 0.0026 | -1.15% | 0.73x |
| 8 | TRUMP/USD | 61.649 | 0.8031 | -0.36% | 0.39x |
| 9 | PEARL/USD | 57.146 | 1.4939 | -1.87% | 0.54x |
| 10 | XPL/USD | 39.906 | 0.04598 | +0.15% | 0.67x |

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

- Persisted scans: 2907; predictions: 26565; observations: 1763324.
- Matured sampled outcomes across 1/6/24/48h: 73369; gap abstentions: 28299. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47199173500 · **Generation:** 2907 · **Legacy run:** 47199173500
**Main quote time:** 2026-12-03T20:49:04.798778+00:00 · **Legacy report time:** 2026-12-03T20:49:56.341267+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05043 | 89.03 | -0.28% | 0.80x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 2 | NEAR/USD | 3.3283 | 84.73 | +0.40% | 0.32x | MODERATE 67/100 | VERY_HIGH 76/100 | Watch |
| 3 | INJ/USD | 6.175 | 79.08 | -0.23% | 1.93x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 4 | XAUT/USD | 3727.2 | 68.69 | +0.03% | 1.57x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 5 | PAXG/USD | 3727.34 | 67.99 | +0.03% | 0.47x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 6 | SHX/USD | 0.003355 | 57.76 | +0.09% | 0.44x | MODERATE 49/100 | VERY_HIGH 75/100 | Watch |
| 7 | TRIA/USD | 0.0026 | 54.04 | -1.15% | 0.73x | WEAK 22/100 | EXTREME 100/100 | Do nothing |
| 8 | TRUMP/USD | 0.8031 | 53.72 | -0.36% | 0.39x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PEARL/USD | 1.4939 | 43.17 | -1.87% | 0.54x | WEAK 22/100 | EXTREME 86/100 | Do nothing |
| 10 | XPL/USD | 0.04598 | 37.32 | +0.15% | 0.67x | WEAK 39/100 | VERY_HIGH 75/100 | Watch |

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
