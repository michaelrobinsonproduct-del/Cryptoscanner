# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T03:13:02.451843+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47740421463
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 19832286f7ebc636133b6f15e4a07efe91c55d5d (atomic ledger/results publication)
**Ledger generation:** 3333 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.5902 | 74.892 | 57.602 | +0.61% | +0.46% | 2.63x | 3.4 | 2026-12-07T03:12:53.038873+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XDG/USD | 0.0494547 | 69.972 | 61.520 | +0.93% | -0.07% | 1.88x | 0.0 | 2026-12-07T03:12:53.038873+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LTC/USD | 35.29 | 69.608 | 64.477 | +1.76% | +0.26% | 1.39x | 5.7 | 2026-12-07T03:12:53.038873+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XMR/USD | 306.17 | 68.752 | 66.937 | +2.66% | +0.72% | 0.82x | 13.4 | 2026-12-07T03:12:53.038873+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ETH/USD | 1461.96 | 68.364 | 69.645 | +2.18% | +0.21% | 0.76x | 1.3 | 2026-12-07T03:12:53.038873+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 6 | QNT/USD | 121.87 | 63.299 | 60.351 | +1.54% | +0.88% | 0.86x | 5.8 | 2026-12-07T03:12:53.038873+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XBT/USD | 46911 | 62.039 | 62.915 | +1.13% | -0.00% | 0.91x | 0.0 | 2026-12-07T03:12:53.038873+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.535e-06 | 61.003 | 57.354 | +0.74% | +0.20% | 1.27x | 5.7 | 2026-12-07T03:12:53.038873+00:00 | Not calibrated | MODERATE 56/100 | HIGH 55/100 | Watch | WATCH |
| 9 | SOL/USD | 61.4 | 60.485 | 57.047 | +0.41% | +0.07% | 1.31x | 1.6 | 2026-12-07T03:12:53.038873+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 10 | CC/USD | 0.07353 | 58.128 | 44.435 | +0.93% | +0.74% | 2.00x | 1.4 | 2026-12-07T03:12:53.038873+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 11 | NIGHT/USD | 0.04666 | 57.664 | 58.339 | +2.82% | +1.24% | 0.31x | 12.9 | 2026-12-07T03:12:53.038873+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XRP/USD | 0.77644 | 57.550 | 61.202 | +0.94% | -0.17% | 0.72x | 0.8 | 2026-12-07T03:12:53.038873+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 69.645 | 1461.96 | +0.21% | 0.76x |
| 2 | XMR/USD | 66.937 | 306.17 | +0.72% | 0.82x |
| 3 | LTC/USD | 64.477 | 35.29 | +0.26% | 1.39x |
| 4 | XBT/USD | 62.915 | 46911 | -0.00% | 0.91x |
| 5 | XDG/USD | 61.520 | 0.0494547 | -0.07% | 1.88x |
| 6 | XRP/USD | 61.202 | 0.77644 | -0.17% | 0.72x |
| 7 | QNT/USD | 60.351 | 121.87 | +0.88% | 0.86x |
| 8 | NIGHT/USD | 58.339 | 0.04666 | +1.24% | 0.31x |
| 9 | SUI/USD | 57.602 | 0.5902 | +0.46% | 2.63x |
| 10 | PEPE/USD | 57.354 | 3.535e-06 | +0.20% | 1.27x |
| 11 | SOL/USD | 57.047 | 61.4 | +0.07% | 1.31x |
| 12 | CC/USD | 44.435 | 0.07353 | +0.74% | 2.00x |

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

- Persisted scans: 3333; predictions: 30920; observations: 2021528.
- Matured sampled outcomes across 1/6/24/48h: 87286; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 605 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47740421463 · **Generation:** 3333 · **Legacy run:** 47740421463
**Main quote time:** 2026-12-07T03:13:02.451843+00:00 · **Legacy report time:** 2026-12-07T03:13:43.666429+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.5902 | 74.89 | +0.46% | 2.63x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD | 0.0494547 | 69.97 | -0.07% | 1.88x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 3 | LTC/USD ⭐ | 35.29 | 69.61 | +0.26% | 1.39x | STRONG 90/100 | HIGH 55/100 | Watch |
| 4 | XMR/USD | 306.17 | 68.75 | +0.72% | 0.82x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 5 | ETH/USD | 1461.96 | 68.36 | +0.21% | 0.76x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 6 | QNT/USD | 121.87 | 63.30 | +0.88% | 0.86x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 7 | XBT/USD | 46911 | 62.04 | -0.00% | 0.91x | WEAK 36/100 | HIGH 68/100 | Watch |
| 8 | PEPE/USD | 3.535e-06 | 61.00 | +0.20% | 1.27x | MODERATE 56/100 | HIGH 55/100 | Watch |
| 9 | SOL/USD ⭐ | 61.4 | 60.48 | +0.07% | 1.31x | STRONG 75/100 | HIGH 55/100 | Watch |
| 10 | CC/USD | 0.07353 | 58.13 | +0.74% | 2.00x | STRONG 74/100 | HIGH 55/100 | Watch |
| 11 | NIGHT/USD | 0.04666 | 57.66 | +1.24% | 0.31x | MODERATE 54/100 | VERY_HIGH 76/100 | Watch |
| 12 | XRP/USD | 0.77644 | 57.55 | -0.17% | 0.72x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XPL/USD | 0.02416 | 76.32 | +1.80% | 9.10x | 6310 | STRONG 88/100 | HIGH 66/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 35.34 | 71.48 | +0.26% | 1.39x | 20959 | STRONG 91/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD ⭐ | 0.5907 | 61.51 | +0.46% | 2.63x | 11385 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 4 | UNI/USD | 4.0652 | 56.38 | +0.11% | 1.15x | 10275 | MODERATE 53/100 | HIGH 62/100 | Watch |
| 5 | SOL/USD ⭐ | 61.41 | 52.03 | +0.07% | 1.31x | 54055 | STRONG 71/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SUI/USD, LTC/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
