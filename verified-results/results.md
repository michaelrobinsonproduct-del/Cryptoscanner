# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T23:00:48.342017+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47579498560
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 8a94b683b8ffcabb1051ffd6ee792ab34f8f16e6 (atomic ledger/results publication)
**Ledger generation:** 3174 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.113952 | 106.389 | 97.758 | +9.84% | -0.07% | 1.90x | 4.5 | 2026-12-05T23:00:39.656912+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PEPE/USD | 2.96e-06 | 105.463 | 96.617 | +6.44% | -0.03% | 1.90x | 6.8 | 2026-12-05T23:00:39.656912+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | VVV/USD | 23.264 | 102.058 | 94.409 | +7.61% | -0.83% | 2.18x | 11.2 | 2026-12-05T23:00:39.656912+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 4 | BILL/USD | 0.003508 | 73.679 | 69.861 | +10.31% | -1.66% | 2.21x | 14.3 | 2026-12-05T23:00:39.656912+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | SKY/USD | 0.04347 | 65.647 | 70.049 | +8.68% | -0.82% | 0.97x | 18.5 | 2026-12-05T23:00:39.656912+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 6 | TON/USD | 0.764 | 65.326 | 69.358 | +11.21% | -1.42% | 1.31x | 26.3 | 2026-12-05T23:00:39.656912+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 7 | TRUMP/USD | 0.7349 | 60.025 | 72.068 | +6.63% | -1.26% | 0.42x | 15.0 | 2026-12-05T23:00:39.656912+00:00 | Not calibrated | WEAK 30/100 | EXTREME 91/100 | Do nothing | WATCH |
| 8 | ENA/USD | 0.0875 | 55.666 | 64.120 | +2.94% | -1.35% | 0.83x | 22.9 | 2026-12-05T23:00:39.656912+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 9 | XDC/USD | 0.02381 | 51.704 | 35.863 | +0.80% | +0.17% | 12.48x | 12.6 | 2026-12-05T23:00:39.656912+00:00 | Not calibrated | MODERATE 66/100 | HIGH 66/100 | Watch | WATCH |
| 10 | SEI/USD | 0.02889 | 48.046 | 38.949 | +0.87% | -1.09% | 2.46x | 3.5 | 2026-12-05T23:00:39.656912+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | APT/USD | 0.3167 | 22.800 | 24.160 | +0.51% | -0.66% | 1.19x | 25.3 | 2026-12-05T23:00:39.656912+00:00 | Not calibrated | WEAK 11/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XLM/USD | 97.758 | 0.113952 | -0.07% | 1.90x |
| 2 | PEPE/USD | 96.617 | 2.96e-06 | -0.03% | 1.90x |
| 3 | VVV/USD | 94.409 | 23.264 | -0.83% | 2.18x |
| 4 | TRUMP/USD | 72.068 | 0.7349 | -1.26% | 0.42x |
| 5 | SKY/USD | 70.049 | 0.04347 | -0.82% | 0.97x |
| 6 | BILL/USD | 69.861 | 0.003508 | -1.66% | 2.21x |
| 7 | TON/USD | 69.358 | 0.764 | -1.42% | 1.31x |
| 8 | ENA/USD | 64.120 | 0.0875 | -1.35% | 0.83x |
| 9 | SEI/USD | 38.949 | 0.02889 | -1.09% | 2.46x |
| 10 | XDC/USD | 35.863 | 0.02381 | +0.17% | 12.48x |
| 11 | APT/USD | 24.160 | 0.3167 | -0.66% | 1.19x |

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

- Persisted scans: 3174; predictions: 29049; observations: 1924964.
- Matured sampled outcomes across 1/6/24/48h: 80935; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 436 (sampled only; not a success-rate estimate).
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

**Writer:** 47579498560 · **Generation:** 3174 · **Legacy run:** 47579498560
**Main quote time:** 2026-12-05T23:00:48.342017+00:00 · **Legacy report time:** 2026-12-05T23:01:18.542824+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD | 0.113952 | 106.39 | -0.07% | 1.90x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | PEPE/USD | 2.96e-06 | 105.46 | -0.03% | 1.90x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | VVV/USD | 23.264 | 102.06 | -0.83% | 2.18x | STRONG 75/100 | HIGH 67/100 | Watch |
| 4 | BILL/USD | 0.003508 | 73.68 | -1.66% | 2.21x | MODERATE 62/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | SKY/USD | 0.04347 | 65.65 | -0.82% | 0.97x | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing |
| 6 | TON/USD | 0.764 | 65.33 | -1.42% | 1.31x | WEAK 43/100 | VERY_HIGH 77/100 | Do nothing |
| 7 | TRUMP/USD | 0.7349 | 60.02 | -1.26% | 0.42x | WEAK 30/100 | EXTREME 91/100 | Do nothing |
| 8 | ENA/USD | 0.0875 | 55.67 | -1.35% | 0.83x | WEAK 23/100 | VERY_HIGH 84/100 | Do nothing |
| 9 | XDC/USD | 0.02381 | 51.70 | +0.17% | 12.48x | MODERATE 66/100 | HIGH 66/100 | Watch |
| 10 | SEI/USD | 0.02889 | 48.05 | -1.09% | 2.46x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 11 | APT/USD | 0.3167 | 22.80 | -0.66% | 1.19x | WEAK 11/100 | EXTREME 85/100 | Do nothing |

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
