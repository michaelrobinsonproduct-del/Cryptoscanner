# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T08:40:34.013737+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48952971824
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b0c8a4c77d00d006030cc09d53f319a3c83901af (atomic ledger/results publication)
**Ledger generation:** 3883 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 743 | 78.715 | 76.272 | +3.63% | -0.45% | 1.47x | 8.3 | 2026-12-12T08:40:28.208589+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 47432.4 | 76.551 | 62.443 | +1.06% | -0.18% | 3.08x | 0.0 | 2026-12-12T08:40:28.208589+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1326 | 74.414 | 72.633 | +10.96% | +0.61% | 0.87x | 7.5 | 2026-12-12T08:40:28.208589+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | ETH/USD | 1458.9 | 68.104 | 59.846 | +0.70% | -0.20% | 1.93x | 0.1 | 2026-12-12T08:40:28.208589+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5821 | 66.119 | 53.598 | +0.85% | -0.50% | 3.00x | 1.7 | 2026-12-12T08:40:28.208589+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.7779 | 61.434 | 58.060 | +0.49% | -0.28% | 1.48x | 0.8 | 2026-12-12T08:40:28.208589+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SYRUP/USD | 0.07023 | 57.606 | 57.384 | +4.63% | +0.11% | 0.97x | 12.8 | 2026-12-12T08:40:28.208589+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 8 | TRX/USD | 0.269887 | 51.601 | 46.893 | +0.83% | +0.01% | 1.47x | 1.1 | 2026-12-12T08:40:28.208589+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 9 | SOL/USD | 57.67 | 50.778 | 58.776 | +0.66% | -0.43% | 0.42x | 1.7 | 2026-12-12T08:40:28.208589+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | HBAR/USD | 0.04681 | 49.955 | 38.033 | +0.39% | -0.62% | 7.17x | 2.1 | 2026-12-12T08:40:28.208589+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 11 | VVV/USD | 22.254 | 48.265 | 54.166 | +1.77% | +0.09% | 0.36x | 7.7 | 2026-12-12T08:40:28.208589+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0476539 | 43.720 | 48.249 | +0.79% | -0.32% | 0.71x | 1.2 | 2026-12-12T08:40:28.208589+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 76.272 | 743 | -0.45% | 1.47x |
| 2 | PONS/USD | 72.633 | 0.1326 | +0.61% | 0.87x |
| 3 | XBT/USD | 62.443 | 47432.4 | -0.18% | 3.08x |
| 4 | ETH/USD | 59.846 | 1458.9 | -0.20% | 1.93x |
| 5 | SOL/USD | 58.776 | 57.67 | -0.43% | 0.42x |
| 6 | XRP/USD | 58.060 | 0.7779 | -0.28% | 1.48x |
| 7 | SYRUP/USD | 57.384 | 0.07023 | +0.11% | 0.97x |
| 8 | VVV/USD | 54.166 | 22.254 | +0.09% | 0.36x |
| 9 | SUI/USD | 53.598 | 0.5821 | -0.50% | 3.00x |
| 10 | XDG/USD | 48.249 | 0.0476539 | -0.32% | 0.71x |
| 11 | TRX/USD | 46.893 | 0.269887 | +0.01% | 1.47x |
| 12 | HBAR/USD | 38.033 | 0.04681 | -0.62% | 7.17x |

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

- Persisted scans: 3883; predictions: 36833; observations: 2349968.
- Matured sampled outcomes across 1/6/24/48h: 106516; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 797 (sampled only; not a success-rate estimate).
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

**Writer:** 48952971824 · **Generation:** 3883 · **Legacy run:** 48952971824
**Main quote time:** 2026-12-12T08:40:34.013737+00:00 · **Legacy report time:** 2026-12-12T08:41:11.854438+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 743 | 78.72 | -0.45% | 1.47x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD | 47432.4 | 76.55 | -0.18% | 3.08x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | PONS/USD | 0.1326 | 74.41 | +0.61% | 0.87x | MODERATE 67/100 | VERY_HIGH 74/100 | Watch |
| 4 | ETH/USD | 1458.9 | 68.10 | -0.20% | 1.93x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 5 | SUI/USD | 0.5821 | 66.12 | -0.50% | 3.00x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.7779 | 61.43 | -0.28% | 1.48x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 7 | SYRUP/USD | 0.07023 | 57.61 | +0.11% | 0.97x | WEAK 44/100 | VERY_HIGH 80/100 | Watch |
| 8 | TRX/USD | 0.269887 | 51.60 | +0.01% | 1.47x | MODERATE 61/100 | HIGH 55/100 | Watch |
| 9 | SOL/USD | 57.67 | 50.78 | -0.43% | 0.42x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | HBAR/USD | 0.04681 | 49.95 | -0.62% | 7.17x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 11 | VVV/USD | 22.254 | 48.27 | +0.09% | 0.36x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD | 0.0476539 | 43.72 | -0.32% | 0.71x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |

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
