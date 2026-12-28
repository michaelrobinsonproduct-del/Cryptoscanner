# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T22:33:06.676438+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52399390240
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ea3802c52933d904ae0bd34ecbd20f01afd03cbb (atomic ledger/results publication)
**Ledger generation:** 5719 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 35.68 | 94.521 | 95.795 | +10.85% | -0.90% | 1.32x | 8.4 | 2026-12-28T22:33:00.270842+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | MON/USD | 0.00914 | 69.008 | 62.232 | +4.10% | -0.76% | 2.06x | 11.0 | 2026-12-28T22:33:00.270842+00:00 | Not calibrated | MODERATE 60/100 | HIGH 67/100 | Watch | WATCH |
| 3 | LAPTOP/USD | 0.01079 | 65.528 | 65.574 | +6.31% | +0.86% | 0.57x | 18.6 | 2026-12-28T22:33:00.270842+00:00 | Not calibrated | MODERATE 58/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | ALGO/USD | 0.10566 | 58.421 | 60.879 | +3.38% | +0.20% | 0.65x | 8.5 | 2026-12-28T22:33:00.270842+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03994 | 56.739 | 54.009 | +1.94% | -0.32% | 1.43x | 5.0 | 2026-12-28T22:33:00.270842+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.7592 | 50.638 | 54.307 | +3.73% | +0.32% | 0.47x | 9.3 | 2026-12-28T22:33:00.270842+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | SKY/USD | 0.04446 | 50.485 | 37.579 | +0.93% | -0.02% | 2.30x | 4.5 | 2026-12-28T22:33:00.270842+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 8 | ZEC/USD | 800.4 | 50.475 | 57.497 | +0.67% | -0.23% | 0.41x | 4.4 | 2026-12-28T22:33:00.270842+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PEARL/USD | 1.3567 | 47.112 | 42.263 | +0.94% | -0.27% | 1.62x | 0.7 | 2026-12-28T22:33:00.270842+00:00 | Not calibrated | WEAK 44/100 | HIGH 66/100 | Watch | WATCH |
| 10 | DGAI/USD | 0.71854 | 45.184 | 44.854 | +0.79% | +0.19% | 0.94x | 8.5 | 2026-12-28T22:33:00.270842+00:00 | Not calibrated | WEAK 43/100 | HIGH 62/100 | Watch | WATCH |
| 11 | PUMP/USD | 0.003386 | 43.982 | 54.908 | +1.20% | -1.34% | 0.58x | 3.0 | 2026-12-28T22:33:00.270842+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 12 | FARTCOIN/USD | 0.06647 | 37.857 | 42.206 | +1.31% | +0.36% | 0.38x | 4.5 | 2026-12-28T22:33:00.270842+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.795 | 35.68 | -0.90% | 1.32x |
| 2 | LAPTOP/USD | 65.574 | 0.01079 | +0.86% | 0.57x |
| 3 | MON/USD | 62.232 | 0.00914 | -0.76% | 2.06x |
| 4 | ALGO/USD | 60.879 | 0.10566 | +0.20% | 0.65x |
| 5 | ZEC/USD | 57.497 | 800.4 | -0.23% | 0.41x |
| 6 | PUMP/USD | 54.908 | 0.003386 | -1.34% | 0.58x |
| 7 | TRUMP/USD | 54.307 | 0.7592 | +0.32% | 0.47x |
| 8 | NIGHT/USD | 54.009 | 0.03994 | -0.32% | 1.43x |
| 9 | DGAI/USD | 44.854 | 0.71854 | +0.19% | 0.94x |
| 10 | PEARL/USD | 42.263 | 1.3567 | -0.27% | 1.62x |
| 11 | FARTCOIN/USD | 42.206 | 0.06647 | +0.36% | 0.38x |
| 12 | SKY/USD | 37.579 | 0.04446 | -0.02% | 2.30x |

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

- Persisted scans: 5719; predictions: 54802; observations: 3453623.
- Matured sampled outcomes across 1/6/24/48h: 167302; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52399390240 · **Generation:** 5719 · **Legacy run:** 52399390240
**Main quote time:** 2026-12-28T22:33:06.676438+00:00 · **Legacy report time:** 2026-12-28T22:33:35.149247+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 35.68 | 94.52 | -0.90% | 1.32x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | MON/USD | 0.00914 | 69.01 | -0.76% | 2.06x | MODERATE 60/100 | HIGH 67/100 | Watch |
| 3 | LAPTOP/USD | 0.01079 | 65.53 | +0.86% | 0.57x | MODERATE 58/100 | EXTREME 88/100 | Do nothing |
| 4 | ALGO/USD | 0.10566 | 58.42 | +0.20% | 0.65x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 5 | NIGHT/USD | 0.03994 | 56.74 | -0.32% | 1.43x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 6 | TRUMP/USD | 0.7592 | 50.64 | +0.32% | 0.47x | MODERATE 55/100 | VERY_HIGH 75/100 | Watch |
| 7 | SKY/USD | 0.04446 | 50.49 | -0.02% | 2.30x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 8 | ZEC/USD | 800.4 | 50.47 | -0.23% | 0.41x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PEARL/USD | 1.3567 | 47.11 | -0.27% | 1.62x | WEAK 44/100 | HIGH 66/100 | Watch |
| 10 | DGAI/USD | 0.71854 | 45.18 | +0.19% | 0.94x | WEAK 43/100 | HIGH 62/100 | Watch |
| 11 | PUMP/USD | 0.003386 | 43.98 | -1.34% | 0.58x | WEAK 27/100 | VERY_HIGH 80/100 | Do nothing |
| 12 | FARTCOIN/USD | 0.06647 | 37.86 | +0.36% | 0.38x | MODERATE 49/100 | VERY_HIGH 75/100 | Watch |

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
