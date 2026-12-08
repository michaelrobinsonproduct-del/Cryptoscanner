# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T21:38:43.592411+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48166749142
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cdae7fc8a9ca6b6bbf3d60cf58b7b6cfc1d487e4 (atomic ledger/results publication)
**Ledger generation:** 3456 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 592; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 342.51 | 108.091 | 97.375 | +8.44% | +0.76% | 1.69x | 5.3 | 2026-12-08T21:38:37.145248+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 3.783e-06 | 97.925 | 82.262 | +5.38% | +0.13% | 3.10x | 5.3 | 2026-12-08T21:38:37.145248+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 3 | HYPE/USD | 59.45 | 88.887 | 74.391 | +2.89% | -0.10% | 5.40x | 1.7 | 2026-12-08T21:38:37.145248+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ANTS/USD | 0.2955 | 67.039 | 73.272 | +7.26% | -0.10% | 0.43x | 10.2 | 2026-12-08T21:38:37.145248+00:00 | Not calibrated | WEAK 34/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | ZEC/USD | 764.21 | 66.668 | 74.598 | +3.32% | -0.39% | 0.40x | 7.3 | 2026-12-08T21:38:37.145248+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0487616 | 56.871 | 57.991 | +0.46% | -0.51% | 1.14x | 0.4 | 2026-12-08T21:38:37.145248+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 7 | TRX/USD | 0.268826 | 56.277 | 43.398 | +1.11% | +0.01% | 2.28x | 2.4 | 2026-12-08T21:38:37.145248+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SOL/USD | 59.73 | 54.997 | 61.625 | +1.07% | -0.30% | 0.49x | 1.7 | 2026-12-08T21:38:37.145248+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | AVAX/USD | 5.695 | 54.584 | 52.132 | +2.30% | -0.33% | 1.41x | 5.3 | 2026-12-08T21:38:37.145248+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XRP/USD | 0.78945 | 48.156 | 57.041 | +0.34% | -0.10% | 0.16x | 0.6 | 2026-12-08T21:38:37.145248+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ONDO/USD | 0.22624 | 36.224 | 34.926 | +0.33% | -0.10% | 1.18x | 5.8 | 2026-12-08T21:38:37.145248+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | DOT/USD | 0.5302 | 32.307 | 35.724 | +0.57% | -0.09% | 0.71x | 1.9 | 2026-12-08T21:38:37.145248+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 97.375 | 342.51 | +0.76% | 1.69x |
| 2 | PEPE/USD | 82.262 | 3.783e-06 | +0.13% | 3.10x |
| 3 | ZEC/USD | 74.598 | 764.21 | -0.39% | 0.40x |
| 4 | HYPE/USD | 74.391 | 59.45 | -0.10% | 5.40x |
| 5 | ANTS/USD | 73.272 | 0.2955 | -0.10% | 0.43x |
| 6 | SOL/USD | 61.625 | 59.73 | -0.30% | 0.49x |
| 7 | XDG/USD | 57.991 | 0.0487616 | -0.51% | 1.14x |
| 8 | XRP/USD | 57.041 | 0.78945 | -0.10% | 0.16x |
| 9 | AVAX/USD | 52.132 | 5.695 | -0.33% | 1.41x |
| 10 | TRX/USD | 43.398 | 0.268826 | +0.01% | 2.28x |
| 11 | DOT/USD | 35.724 | 0.5302 | -0.09% | 0.71x |
| 12 | ONDO/USD | 34.926 | 0.22624 | -0.10% | 1.18x |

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

- Persisted scans: 3456; predictions: 32387; observations: 2095553.
- Matured sampled outcomes across 1/6/24/48h: 91939; gap abstentions: 34950. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48166749142 · **Generation:** 3456 · **Legacy run:** 48166749142
**Main quote time:** 2026-12-08T21:38:43.592411+00:00 · **Legacy report time:** 2026-12-08T21:39:12.334341+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 342.51 | 108.09 | +0.76% | 1.69x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.783e-06 | 97.93 | +0.13% | 3.10x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | HYPE/USD | 59.45 | 88.89 | -0.10% | 5.40x | STRONG 74/100 | HIGH 61/100 | Watch |
| 4 | ANTS/USD | 0.2955 | 67.04 | -0.10% | 0.43x | WEAK 34/100 | EXTREME 87/100 | Do nothing |
| 5 | ZEC/USD | 764.21 | 66.67 | -0.39% | 0.40x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 6 | XDG/USD | 0.0487616 | 56.87 | -0.51% | 1.14x | WEAK 38/100 | HIGH 68/100 | Watch |
| 7 | TRX/USD | 0.268826 | 56.28 | +0.01% | 2.28x | STRONG 73/100 | HIGH 55/100 | Watch |
| 8 | SOL/USD | 59.73 | 55.00 | -0.30% | 0.49x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | AVAX/USD | 5.695 | 54.58 | -0.33% | 1.41x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 10 | XRP/USD | 0.78945 | 48.16 | -0.10% | 0.16x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ONDO/USD | 0.22624 | 36.22 | -0.10% | 1.18x | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | DOT/USD | 0.5302 | 32.31 | -0.09% | 0.71x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 343.08 | 95.71 | +0.76% | 1.69x | 11395 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.78e-06 | 93.15 | +0.13% | 3.10x | 5658 | STRONG 100/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XMR/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
