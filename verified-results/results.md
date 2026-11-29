# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T06:07:59.766542+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46231857252
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 5577c5ef5e9ad1c0094beb5cb5d15ba475eba114 (atomic ledger/results publication)
**Ledger generation:** 2262 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05555 | 103.205 | 90.716 | +5.49% | -0.50% | 2.54x | 5.4 | 2026-11-29T06:07:51.939048+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LINK/USD | 9.29897 | 80.804 | 61.035 | +2.87% | +0.95% | 4.67x | 4.9 | 2026-11-29T06:07:51.939048+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 63.26 | 78.888 | 60.236 | +0.86% | +0.73% | 10.43x | 1.6 | 2026-11-29T06:07:51.939048+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 70.88 | 74.752 | 58.267 | +0.57% | +0.30% | 3.47x | 1.4 | 2026-11-29T06:07:51.939048+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XBT/USD | 59500.8 | 72.633 | 57.087 | +0.30% | +0.11% | 2.72x | 0.0 | 2026-11-29T06:07:51.939048+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ZEC/USD | 729.2 | 61.953 | 63.400 | +1.39% | +0.44% | 0.63x | 2.6 | 2026-11-29T06:07:51.939048+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ETH/USD | 1650.18 | 59.573 | 56.722 | +0.25% | +0.09% | 1.24x | 0.1 | 2026-11-29T06:07:51.939048+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 8 | WLD/USD | 0.243 | 58.227 | 39.282 | +1.25% | +0.79% | 2.70x | 4.1 | 2026-11-29T06:07:51.939048+00:00 | Not calibrated | STRONG 84/100 | HIGH 60/100 | Watch | WATCH |
| 9 | SENT/USD | 0.025395 | 49.744 | 35.354 | +0.73% | -0.12% | 4.06x | 2.0 | 2026-11-29T06:07:51.939048+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | TRX/USD | 0.300394 | 29.419 | 37.957 | +0.31% | +0.01% | 0.14x | 0.8 | 2026-11-29T06:07:51.939048+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | ALGO/USD | 0.07777 | 29.341 | 31.644 | +0.28% | +0.09% | 0.72x | 3.9 | 2026-11-29T06:07:51.939048+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 90.716 | 0.05555 | -0.50% | 2.54x |
| 2 | ZEC/USD | 63.400 | 729.2 | +0.44% | 0.63x |
| 3 | LINK/USD | 61.035 | 9.29897 | +0.95% | 4.67x |
| 4 | HYPE/USD | 60.236 | 63.26 | +0.73% | 10.43x |
| 5 | SOL/USD | 58.267 | 70.88 | +0.30% | 3.47x |
| 6 | XBT/USD | 57.087 | 59500.8 | +0.11% | 2.72x |
| 7 | ETH/USD | 56.722 | 1650.18 | +0.09% | 1.24x |
| 8 | WLD/USD | 39.282 | 0.243 | +0.79% | 2.70x |
| 9 | TRX/USD | 37.957 | 0.300394 | +0.01% | 0.14x |
| 10 | SENT/USD | 35.354 | 0.025395 | -0.12% | 4.06x |
| 11 | ALGO/USD | 31.644 | 0.07777 | +0.09% | 0.72x |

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

- Persisted scans: 2262; predictions: 19857; observations: 1369972.
- Matured sampled outcomes across 1/6/24/48h: 49587; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46231857252 · **Generation:** 2262 · **Legacy run:** 46231857252
**Main quote time:** 2026-11-29T06:07:59.766542+00:00 · **Legacy report time:** 2026-11-29T06:08:42.220723+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05555 | 103.20 | -0.50% | 2.54x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | LINK/USD ⭐ | 9.29897 | 80.80 | +0.95% | 4.67x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 63.26 | 78.89 | +0.73% | 10.43x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 70.88 | 74.75 | +0.30% | 3.47x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 59500.8 | 72.63 | +0.11% | 2.72x | STRONG 91/100 | HIGH 55/100 | Watch |
| 6 | ZEC/USD | 729.2 | 61.95 | +0.44% | 0.63x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 7 | ETH/USD ⭐ | 1650.18 | 59.57 | +0.09% | 1.24x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 8 | WLD/USD | 0.243 | 58.23 | +0.79% | 2.70x | STRONG 84/100 | HIGH 60/100 | Watch |
| 9 | SENT/USD | 0.025395 | 49.74 | -0.12% | 4.06x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |
| 10 | TRX/USD | 0.300394 | 29.42 | +0.01% | 0.14x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |
| 11 | ALGO/USD | 0.07777 | 29.34 | +0.09% | 0.72x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 9.28879 | 79.13 | +0.95% | 4.67x | 4659 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 63.32 | 70.51 | +0.73% | 10.43x | 10363 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 70.88 | 64.88 | +0.30% | 3.47x | 29383 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 59494 | 62.65 | +0.11% | 2.72x | 109789 | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD ⭐ | 1650.32 | 56.21 | +0.09% | 1.24x | 27482 | MODERATE 63/100 | HIGH 62/100 | Watch |

**Same-run overlap:** LINK/USD, HYPE/USD, SOL/USD, XBT/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
