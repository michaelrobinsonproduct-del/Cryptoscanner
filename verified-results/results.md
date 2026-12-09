# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T08:29:27.521121+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48260554268
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d49a93b9b5a1a248ae8d6552ce26971df765e957 (atomic ledger/results publication)
**Ledger generation:** 3521 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.23334 | 91.070 | 62.917 | +3.74% | +2.63% | 16.98x | 0.4 | 2026-12-09T08:29:20.105726+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | USELESS/USD | 0.0884 | 80.165 | 70.745 | +11.59% | -1.12% | 4.47x | 21.5 | 2026-12-09T08:29:20.105726+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | APE/USD | 0.04297 | 70.231 | 67.029 | +6.70% | +1.08% | 0.78x | 21.0 | 2026-12-09T08:29:20.105726+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | PONS/USD | 0.1198 | 66.115 | 72.091 | +10.82% | -0.33% | 0.57x | 8.3 | 2026-12-09T08:29:20.105726+00:00 | Not calibrated | WEAK 38/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | XBT/USD | 48000.4 | 63.868 | 65.448 | +1.49% | -0.34% | 1.01x | 0.0 | 2026-12-09T08:29:20.105726+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 6 | SOL/USD | 59.98 | 63.867 | 56.851 | +0.50% | -0.10% | 1.75x | 3.3 | 2026-12-09T08:29:20.105726+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XRP/USD | 0.79491 | 59.476 | 60.619 | +0.81% | -0.13% | 0.95x | 0.1 | 2026-12-09T08:29:20.105726+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 8 | HYPE/USD | 60.24 | 56.703 | 64.197 | +1.55% | -0.10% | 0.30x | 3.3 | 2026-12-09T08:29:20.105726+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | ETH/USD | 1433.35 | 53.645 | 57.401 | +0.35% | -0.03% | 0.64x | 0.1 | 2026-12-09T08:29:20.105726+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | INJ/USD | 5.113 | 52.375 | 38.741 | +0.93% | -0.27% | 4.87x | 9.8 | 2026-12-09T08:29:20.105726+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SENT/USD | 0.02386 | 50.856 | 34.694 | +1.02% | +0.23% | 11.73x | 6.3 | 2026-12-09T08:29:20.105726+00:00 | Not calibrated | STRONG 80/100 | HIGH 67/100 | Watch | WATCH |
| 12 | W/USD | 0.007129 | 50.703 | 38.535 | +1.21% | -0.07% | 2.25x | 1.4 | 2026-12-09T08:29:20.105726+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PONS/USD | 72.091 | 0.1198 | -0.33% | 0.57x |
| 2 | USELESS/USD | 70.745 | 0.0884 | -1.12% | 4.47x |
| 3 | APE/USD | 67.029 | 0.04297 | +1.08% | 0.78x |
| 4 | XBT/USD | 65.448 | 48000.4 | -0.34% | 1.01x |
| 5 | HYPE/USD | 64.197 | 60.24 | -0.10% | 0.30x |
| 6 | ONDO/USD | 62.917 | 0.23334 | +2.63% | 16.98x |
| 7 | XRP/USD | 60.619 | 0.79491 | -0.13% | 0.95x |
| 8 | ETH/USD | 57.401 | 1433.35 | -0.03% | 0.64x |
| 9 | SOL/USD | 56.851 | 59.98 | -0.10% | 1.75x |
| 10 | INJ/USD | 38.741 | 5.113 | -0.27% | 4.87x |
| 11 | W/USD | 38.535 | 0.007129 | -0.07% | 2.25x |
| 12 | SENT/USD | 34.694 | 0.02386 | +0.23% | 11.73x |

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

- Persisted scans: 3521; predictions: 32980; observations: 2134198.
- Matured sampled outcomes across 1/6/24/48h: 93111; gap abstentions: 35713. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48260554268 · **Generation:** 3521 · **Legacy run:** 48260554268
**Main quote time:** 2026-12-09T08:29:27.521121+00:00 · **Legacy report time:** 2026-12-09T08:30:01.495113+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.23334 | 91.07 | +2.63% | 16.98x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | USELESS/USD | 0.0884 | 80.16 | -1.12% | 4.47x | MODERATE 60/100 | VERY_HIGH 82/100 | Watch |
| 3 | APE/USD | 0.04297 | 70.23 | +1.08% | 0.78x | MODERATE 55/100 | VERY_HIGH 79/100 | Watch |
| 4 | PONS/USD | 0.1198 | 66.12 | -0.33% | 0.57x | WEAK 38/100 | EXTREME 88/100 | Do nothing |
| 5 | XBT/USD | 48000.4 | 63.87 | -0.34% | 1.01x | WEAK 42/100 | HIGH 68/100 | Watch |
| 6 | SOL/USD | 59.98 | 63.87 | -0.10% | 1.75x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 7 | XRP/USD | 0.79491 | 59.48 | -0.13% | 0.95x | WEAK 35/100 | HIGH 68/100 | Watch |
| 8 | HYPE/USD | 60.24 | 56.70 | -0.10% | 0.30x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | ETH/USD | 1433.35 | 53.64 | -0.03% | 0.64x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | INJ/USD | 5.113 | 52.37 | -0.27% | 4.87x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 11 | SENT/USD | 0.02386 | 50.86 | +0.23% | 11.73x | STRONG 80/100 | HIGH 67/100 | Watch |
| 12 | W/USD | 0.007129 | 50.70 | -0.07% | 2.25x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.2337 | 88.91 | +2.63% | 16.98x | 4108 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ONDO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
