# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T13:50:29.951408+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51597453139
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b0fa133e5c9be5582edcbb027f68298b7deb97bc (atomic ledger/results publication)
**Ledger generation:** 5278 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 758.54 | 103.113 | 96.969 | +6.58% | -0.19% | 1.71x | 6.1 | 2026-12-24T13:50:22.298789+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 34.107 | 98.822 | 87.475 | +5.27% | -0.73% | 3.62x | 8.8 | 2026-12-24T13:50:22.298789+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.002985 | 98.077 | 84.413 | +6.91% | -0.27% | 3.03x | 10.1 | 2026-12-24T13:50:22.298789+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 4 | XBT/USD | 48590.8 | 77.869 | 78.612 | +3.37% | +0.06% | 0.90x | 0.0 | 2026-12-24T13:50:22.298789+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 5 | SOL/USD | 60.42 | 74.649 | 69.081 | +2.13% | -0.43% | 1.77x | 1.7 | 2026-12-24T13:50:22.298789+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0502001 | 74.295 | 61.245 | +0.93% | -0.39% | 7.18x | 0.5 | 2026-12-24T13:50:22.298789+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1565.6 | 72.236 | 73.657 | +2.69% | -0.16% | 0.94x | 0.4 | 2026-12-24T13:50:22.298789+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 8 | STRK/USD | 0.06038 | 72.044 | 75.474 | +9.70% | +0.99% | 0.16x | 19.9 | 2026-12-24T13:50:22.298789+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XRP/USD | 0.79031 | 71.302 | 69.438 | +2.07% | -0.33% | 1.35x | 0.1 | 2026-12-24T13:50:22.298789+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ENA/USD | 0.1323 | 70.793 | 78.826 | +5.00% | -0.38% | 0.39x | 15.1 | 2026-12-24T13:50:22.298789+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5799 | 64.791 | 57.812 | +1.19% | -0.12% | 1.76x | 1.7 | 2026-12-24T13:50:22.298789+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 12 | INJ/USD | 5.279 | 62.465 | 68.916 | +5.66% | +0.17% | 0.27x | 11.4 | 2026-12-24T13:50:22.298789+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 96.969 | 758.54 | -0.19% | 1.71x |
| 2 | VVV/USD | 87.475 | 34.107 | -0.73% | 3.62x |
| 3 | PUMP/USD | 84.413 | 0.002985 | -0.27% | 3.03x |
| 4 | ENA/USD | 78.826 | 0.1323 | -0.38% | 0.39x |
| 5 | XBT/USD | 78.612 | 48590.8 | +0.06% | 0.90x |
| 6 | STRK/USD | 75.474 | 0.06038 | +0.99% | 0.16x |
| 7 | ETH/USD | 73.657 | 1565.6 | -0.16% | 0.94x |
| 8 | XRP/USD | 69.438 | 0.79031 | -0.33% | 1.35x |
| 9 | SOL/USD | 69.081 | 60.42 | -0.43% | 1.77x |
| 10 | INJ/USD | 68.916 | 5.279 | +0.17% | 0.27x |
| 11 | XDG/USD | 61.245 | 0.0502001 | -0.39% | 7.18x |
| 12 | SUI/USD | 57.812 | 0.5799 | -0.12% | 1.76x |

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

- Persisted scans: 5278; predictions: 51078; observations: 3187447.
- Matured sampled outcomes across 1/6/24/48h: 151078; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1115 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51597453139 · **Generation:** 5278 · **Legacy run:** 51597453139
**Main quote time:** 2026-12-24T13:50:29.951408+00:00 · **Legacy report time:** 2026-12-24T13:51:17.916660+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 758.54 | 103.11 | -0.19% | 1.71x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 34.107 | 98.82 | -0.73% | 3.62x | STRONG 79/100 | HIGH 61/100 | Watch |
| 3 | PUMP/USD | 0.002985 | 98.08 | -0.27% | 3.03x | STRONG 74/100 | HIGH 67/100 | Watch |
| 4 | XBT/USD | 48590.8 | 77.87 | +0.06% | 0.90x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 5 | SOL/USD | 60.42 | 74.65 | -0.43% | 1.77x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 6 | XDG/USD | 0.0502001 | 74.29 | -0.39% | 7.18x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD | 1565.6 | 72.24 | -0.16% | 0.94x | WEAK 41/100 | HIGH 68/100 | Watch |
| 8 | STRK/USD | 0.06038 | 72.04 | +0.99% | 0.16x | MODERATE 61/100 | VERY_HIGH 76/100 | Watch |
| 9 | XRP/USD | 0.79031 | 71.30 | -0.33% | 1.35x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 10 | ENA/USD | 0.1323 | 70.79 | -0.38% | 0.39x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |
| 11 | SUI/USD | 0.5799 | 64.79 | -0.12% | 1.76x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 12 | INJ/USD | 5.279 | 62.47 | +0.17% | 0.27x | MODERATE 46/100 | VERY_HIGH 81/100 | Watch |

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
