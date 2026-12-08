# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T17:12:38.364549+00:00
**GitHub trigger:** authenticated on-demand scan request (verified event=push; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48114469384
**Source SHA:** 5bf8f01e20f595bd5143377dda019848183caa5d
**Previous ledger commit:** 5d226cf42fc4632d3811855c3bbd04ddf109f0a1 (atomic ledger/results publication)
**Ledger generation:** 3431 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 588; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 334.49 | 89.700 | 92.296 | +5.90% | -0.26% | 0.87x | 8.1 | 2026-12-08T17:12:31.775769+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 2 | AAVE/USD | 89.64 | 74.764 | 75.966 | +5.61% | -0.32% | 1.04x | 4.5 | 2026-12-08T17:12:31.775769+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 3 | HYPE/USD | 58 | 72.066 | 55.942 | +0.38% | +0.22% | 13.86x | 3.4 | 2026-12-08T17:12:31.775769+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | PEPE/USD | 3.7e-06 | 66.917 | 66.501 | +3.06% | +0.35% | 0.87x | 2.7 | 2026-12-08T17:12:31.775769+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 5 | BILL/USD | 0.004084 | 61.927 | 66.855 | +8.24% | -1.02% | 1.02x | 19.6 | 2026-12-08T17:12:31.775769+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 83/100 | Watch | WATCH |
| 6 | ENA/USD | 0.0923 | 61.556 | 63.972 | +4.77% | +0.44% | 0.54x | 21.8 | 2026-12-08T17:12:31.775769+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | APE/USD | 0.04121 | 57.346 | 63.471 | +5.94% | -1.64% | 1.21x | 21.9 | 2026-12-08T17:12:31.775769+00:00 | Not calibrated | WEAK 29/100 | EXTREME 89/100 | Do nothing | WATCH |
| 8 | LTC/USD | 35.2 | 51.803 | 56.976 | +0.49% | +0.11% | 0.43x | 2.8 | 2026-12-08T17:12:31.775769+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | AVAX/USD | 5.648 | 49.219 | 45.872 | +1.46% | -0.28% | 1.48x | 5.3 | 2026-12-08T17:12:31.775769+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ANTS/USD | 0.2999 | 46.674 | 59.163 | +8.86% | -1.90% | 0.70x | 36.8 | 2026-12-08T17:12:31.775769+00:00 | Not calibrated | WEAK 13/100 | EXTREME 97/100 | Do nothing | WATCH |
| 11 | SYRUP/USD | 0.07117 | 44.552 | 53.240 | +4.20% | -0.45% | 0.36x | 14.1 | 2026-12-08T17:12:31.775769+00:00 | Not calibrated | WEAK 22/100 | EXTREME 94/100 | Do nothing | WATCH |
| 12 | AZTEC/USD | 0.008923 | 40.186 | 38.334 | +1.13% | +0.44% | 0.97x | 1.1 | 2026-12-08T17:12:31.775769+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 92.296 | 334.49 | -0.26% | 0.87x |
| 2 | AAVE/USD | 75.966 | 89.64 | -0.32% | 1.04x |
| 3 | BILL/USD | 66.855 | 0.004084 | -1.02% | 1.02x |
| 4 | PEPE/USD | 66.501 | 3.7e-06 | +0.35% | 0.87x |
| 5 | ENA/USD | 63.972 | 0.0923 | +0.44% | 0.54x |
| 6 | APE/USD | 63.471 | 0.04121 | -1.64% | 1.21x |
| 7 | ANTS/USD | 59.163 | 0.2999 | -1.90% | 0.70x |
| 8 | LTC/USD | 56.976 | 35.2 | +0.11% | 0.43x |
| 9 | HYPE/USD | 55.942 | 58 | +0.22% | 13.86x |
| 10 | SYRUP/USD | 53.240 | 0.07117 | -0.45% | 0.36x |
| 11 | AVAX/USD | 45.872 | 5.648 | -0.28% | 1.48x |
| 12 | AZTEC/USD | 38.334 | 0.008923 | +0.44% | 0.97x |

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

- Persisted scans: 3431; predictions: 32092; observations: 2080795.
- Matured sampled outcomes across 1/6/24/48h: 91759; gap abstentions: 34422. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48114469384 · **Generation:** 3431 · **Legacy run:** 48114469384
**Main quote time:** 2026-12-08T17:12:38.364549+00:00 · **Legacy report time:** 2026-12-08T17:13:08.175277+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 334.49 | 89.70 | -0.26% | 0.87x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 2 | AAVE/USD | 89.64 | 74.76 | -0.32% | 1.04x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 3 | HYPE/USD | 58 | 72.07 | +0.22% | 13.86x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 4 | PEPE/USD | 3.7e-06 | 66.92 | +0.35% | 0.87x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 5 | BILL/USD | 0.004084 | 61.93 | -1.02% | 1.02x | WEAK 36/100 | VERY_HIGH 83/100 | Watch |
| 6 | ENA/USD | 0.0923 | 61.56 | +0.44% | 0.54x | MODERATE 51/100 | VERY_HIGH 82/100 | Watch |
| 7 | APE/USD | 0.04121 | 57.35 | -1.64% | 1.21x | WEAK 29/100 | EXTREME 89/100 | Do nothing |
| 8 | LTC/USD | 35.2 | 51.80 | +0.11% | 0.43x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 9 | AVAX/USD | 5.648 | 49.22 | -0.28% | 1.48x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 10 | ANTS/USD | 0.2999 | 46.67 | -1.90% | 0.70x | WEAK 13/100 | EXTREME 97/100 | Do nothing |
| 11 | SYRUP/USD | 0.07117 | 44.55 | -0.45% | 0.36x | WEAK 22/100 | EXTREME 94/100 | Do nothing |
| 12 | AZTEC/USD | 0.008923 | 40.19 | +0.44% | 0.97x | MODERATE 50/100 | VERY_HIGH 74/100 | Watch |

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
