# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T09:35:13.629622+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48271266563
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cdaece09987a6738b487402483e76e755282e767 (atomic ledger/results publication)
**Ledger generation:** 3527 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 60.4 | 78.112 | 66.917 | +1.82% | -0.36% | 2.30x | 1.7 | 2026-12-09T09:35:04.905211+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XMR/USD | 349.5 | 67.419 | 60.242 | +0.77% | +0.38% | 1.53x | 0.3 | 2026-12-09T09:35:04.905211+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 3 | APE/USD | 0.04344 | 66.683 | 64.814 | +7.87% | +0.95% | 0.71x | 25.4 | 2026-12-09T09:35:04.905211+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | SYRUP/USD | 0.08059 | 65.116 | 69.285 | +7.48% | +0.21% | 0.48x | 14.8 | 2026-12-09T09:35:04.905211+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | XBT/USD | 48205.2 | 63.608 | 68.479 | +1.93% | -0.22% | 0.62x | 0.0 | 2026-12-09T09:35:04.905211+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | SOL/USD | 60.21 | 54.855 | 60.386 | +0.89% | -0.28% | 0.59x | 1.7 | 2026-12-09T09:35:04.905211+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | ETH/USD | 1438.06 | 54.057 | 59.709 | +0.68% | -0.06% | 0.47x | 0.1 | 2026-12-09T09:35:04.905211+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | XRP/USD | 0.79612 | 52.613 | 61.253 | +0.97% | -0.36% | 0.32x | 1.0 | 2026-12-09T09:35:04.905211+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | ICNT/USD | 0.2989 | 51.131 | 60.437 | +6.94% | -1.19% | 0.66x | 33.5 | 2026-12-09T09:35:04.905211+00:00 | Not calibrated | WEAK 21/100 | EXTREME 97/100 | Do nothing | WATCH |
| 10 | CAP/USD | 0.085262 | 44.804 | 45.458 | +2.26% | +0.42% | 0.72x | 2.6 | 2026-12-09T09:35:04.905211+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | CC/USD | 0.06822 | 43.437 | 35.271 | +0.55% | -0.63% | 2.13x | 5.9 | 2026-12-09T09:35:04.905211+00:00 | Not calibrated | MODERATE 52/100 | HIGH 66/100 | Watch | WATCH |
| 12 | BNB/USD | 447.3 | 40.327 | 37.767 | +0.30% | -0.18% | 1.35x | 2.2 | 2026-12-09T09:35:04.905211+00:00 | Not calibrated | WEAK 40/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SYRUP/USD | 69.285 | 0.08059 | +0.21% | 0.48x |
| 2 | XBT/USD | 68.479 | 48205.2 | -0.22% | 0.62x |
| 3 | HYPE/USD | 66.917 | 60.4 | -0.36% | 2.30x |
| 4 | APE/USD | 64.814 | 0.04344 | +0.95% | 0.71x |
| 5 | XRP/USD | 61.253 | 0.79612 | -0.36% | 0.32x |
| 6 | ICNT/USD | 60.437 | 0.2989 | -1.19% | 0.66x |
| 7 | SOL/USD | 60.386 | 60.21 | -0.28% | 0.59x |
| 8 | XMR/USD | 60.242 | 349.5 | +0.38% | 1.53x |
| 9 | ETH/USD | 59.709 | 1438.06 | -0.06% | 0.47x |
| 10 | CAP/USD | 45.458 | 0.085262 | +0.42% | 0.72x |
| 11 | BNB/USD | 37.767 | 447.3 | -0.18% | 1.35x |
| 12 | CC/USD | 35.271 | 0.06822 | -0.63% | 2.13x |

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

- Persisted scans: 3527; predictions: 33052; observations: 2137772.
- Matured sampled outcomes across 1/6/24/48h: 93211; gap abstentions: 35785. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48271266563 · **Generation:** 3527 · **Legacy run:** 48271266563
**Main quote time:** 2026-12-09T09:35:13.629622+00:00 · **Legacy report time:** 2026-12-09T09:35:41.357788+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 60.4 | 78.11 | -0.36% | 2.30x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | XMR/USD | 349.5 | 67.42 | +0.38% | 1.53x | STRONG 79/100 | HIGH 55/100 | Watch |
| 3 | APE/USD | 0.04344 | 66.68 | +0.95% | 0.71x | MODERATE 53/100 | EXTREME 87/100 | Do nothing |
| 4 | SYRUP/USD | 0.08059 | 65.12 | +0.21% | 0.48x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |
| 5 | XBT/USD | 48205.2 | 63.61 | -0.22% | 0.62x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 6 | SOL/USD | 60.21 | 54.85 | -0.28% | 0.59x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | ETH/USD | 1438.06 | 54.06 | -0.06% | 0.47x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | XRP/USD | 0.79612 | 52.61 | -0.36% | 0.32x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | ICNT/USD | 0.2989 | 51.13 | -1.19% | 0.66x | WEAK 21/100 | EXTREME 97/100 | Do nothing |
| 10 | CAP/USD | 0.085262 | 44.80 | +0.42% | 0.72x | MODERATE 52/100 | VERY_HIGH 82/100 | Watch |
| 11 | CC/USD | 0.06822 | 43.44 | -0.63% | 2.13x | MODERATE 52/100 | HIGH 66/100 | Watch |
| 12 | BNB/USD | 447.3 | 40.33 | -0.18% | 1.35x | WEAK 40/100 | HIGH 61/100 | Watch |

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
