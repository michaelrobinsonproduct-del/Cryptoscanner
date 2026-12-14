# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T14:14:35.139431+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49305350176
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e7b883c14dff409c72294a90a23b83fc5b2cec2f (atomic ledger/results publication)
**Ledger generation:** 4118 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 157.1 | 93.082 | 91.054 | +5.95% | -0.48% | 1.44x | 9.5 | 2026-12-14T14:14:27.038606+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | HYPE/USD | 62.24 | 75.958 | 62.393 | +1.29% | -0.29% | 7.03x | 3.2 | 2026-12-14T14:14:27.038606+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | CAP/USD | 0.13255 | 70.328 | 56.934 | +3.51% | +1.88% | 1.40x | 4.1 | 2026-12-14T14:14:27.038606+00:00 | Not calibrated | STRONG 80/100 | HIGH 60/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.8038 | 65.028 | 69.620 | +9.70% | +0.31% | 0.39x | 18.7 | 2026-12-14T14:14:27.038606+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | UNI/USD | 4.0167 | 60.330 | 47.189 | +1.54% | -0.37% | 16.80x | 5.0 | 2026-12-14T14:14:27.038606+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 6 | MON/USD | 0.00729 | 57.670 | 70.358 | +7.84% | -1.21% | 0.34x | 27.5 | 2026-12-14T14:14:27.038606+00:00 | Not calibrated | WEAK 24/100 | EXTREME 92/100 | Do nothing | WATCH |
| 7 | CC/USD | 0.07215 | 57.128 | 52.243 | +2.88% | +0.36% | 1.31x | 2.8 | 2026-12-14T14:14:27.038606+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5794 | 56.116 | 42.234 | +0.38% | -0.22% | 8.46x | 1.7 | 2026-12-14T14:14:27.038606+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SOL/USD | 57.62 | 55.899 | 56.449 | +0.33% | +0.03% | 0.93x | 1.7 | 2026-12-14T14:14:27.038606+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 10 | TRX/USD | 0.278224 | 49.068 | 40.486 | +0.73% | +0.01% | 1.85x | 0.4 | 2026-12-14T14:14:27.038606+00:00 | Not calibrated | MODERATE 60/100 | HIGH 60/100 | Watch | WATCH |
| 11 | DOT/USD | 0.562 | 43.756 | 39.002 | +1.02% | -0.21% | 1.58x | 1.8 | 2026-12-14T14:14:27.038606+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |
| 12 | ALGO/USD | 0.09336 | 27.972 | 37.487 | +0.44% | -0.22% | 0.16x | 10.7 | 2026-12-14T14:14:27.038606+00:00 | Not calibrated | WEAK 14/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 91.054 | 157.1 | -0.48% | 1.44x |
| 2 | MON/USD | 70.358 | 0.00729 | -1.21% | 0.34x |
| 3 | TRUMP/USD | 69.620 | 0.8038 | +0.31% | 0.39x |
| 4 | HYPE/USD | 62.393 | 62.24 | -0.29% | 7.03x |
| 5 | CAP/USD | 56.934 | 0.13255 | +1.88% | 1.40x |
| 6 | SOL/USD | 56.449 | 57.62 | +0.03% | 0.93x |
| 7 | CC/USD | 52.243 | 0.07215 | +0.36% | 1.31x |
| 8 | UNI/USD | 47.189 | 4.0167 | -0.37% | 16.80x |
| 9 | SUI/USD | 42.234 | 0.5794 | -0.22% | 8.46x |
| 10 | TRX/USD | 40.486 | 0.278224 | +0.01% | 1.85x |
| 11 | DOT/USD | 39.002 | 0.562 | -0.21% | 1.58x |
| 12 | ALGO/USD | 37.487 | 0.09336 | -0.22% | 0.16x |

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

- Persisted scans: 4118; predictions: 39589; observations: 2491392.
- Matured sampled outcomes across 1/6/24/48h: 117475; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49305350176 · **Generation:** 4118 · **Legacy run:** 49305350176
**Main quote time:** 2026-12-14T14:14:35.139431+00:00 · **Legacy report time:** 2026-12-14T14:15:32.384663+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 157.1 | 93.08 | -0.48% | 1.44x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD | 62.24 | 75.96 | -0.29% | 7.03x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | CAP/USD ⭐ | 0.13255 | 70.33 | +1.88% | 1.40x | STRONG 90/100 | HIGH 60/100 | Watch |
| 4 | TRUMP/USD | 0.8038 | 65.03 | +0.31% | 0.39x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |
| 5 | UNI/USD | 4.0167 | 60.33 | -0.37% | 16.80x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 6 | MON/USD | 0.00729 | 57.67 | -1.21% | 0.34x | WEAK 24/100 | EXTREME 92/100 | Do nothing |
| 7 | CC/USD ⭐ | 0.07215 | 57.13 | +0.36% | 1.31x | STRONG 84/100 | HIGH 60/100 | Watch |
| 8 | SUI/USD | 0.5794 | 56.12 | -0.22% | 8.46x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | SOL/USD | 57.62 | 55.90 | +0.03% | 0.93x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 10 | TRX/USD | 0.278224 | 49.07 | +0.01% | 1.85x | MODERATE 60/100 | HIGH 60/100 | Watch |
| 11 | DOT/USD | 0.562 | 43.76 | -0.21% | 1.58x | WEAK 42/100 | HIGH 66/100 | Watch |
| 12 | ALGO/USD | 0.09336 | 27.97 | -0.22% | 0.16x | WEAK 14/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SAPIEN/USD | 0.04116 | 77.82 | +1.47% | 1.56x | 3909 | STRONG 74/100 | VERY_HIGH 72/100 | Watch |
| 2 | CAP/USD ⭐ | 0.131838 | 65.26 | +1.18% | 1.41x | 6565 | STRONG 73/100 | VERY_HIGH 72/100 | Watch |
| 3 | CC/USD ⭐ | 0.07215 | 60.17 | +0.07% | 1.04x | 3074 | MODERATE 65/100 | HIGH 67/100 | Watch |

**Same-run overlap:** CAP/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
