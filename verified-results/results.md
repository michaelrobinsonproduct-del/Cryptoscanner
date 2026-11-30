# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T13:29:44.345038+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46428087659
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** b187403bb06ab4dc4df173d5fb9b88ba932e0c08 (atomic ledger/results publication)
**Ledger generation:** 2450 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SYRUP/USD | 0.07373 | 79.831 | 64.761 | +7.31% | +1.57% | 1.72x | 23.1 | 2026-11-30T13:29:35.325396+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | 2Z/USD | 0.01662 | 78.736 | 70.088 | +5.99% | +0.54% | 1.59x | 6.0 | 2026-11-30T13:29:35.325396+00:00 | Not calibrated | STRONG 84/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | USELESS/USD | 0.08077 | 65.480 | 65.567 | +11.78% | -0.71% | 1.34x | 29.8 | 2026-11-30T13:29:35.325396+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 4 | ZEC/USD | 766.24 | 63.403 | 69.235 | +2.11% | -0.30% | 0.57x | 1.0 | 2026-11-30T13:29:35.325396+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0582255 | 56.874 | 61.873 | +1.37% | +0.15% | 0.43x | 0.1 | 2026-11-30T13:29:35.325396+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SKY/USD | 0.04906 | 54.657 | 63.930 | +4.72% | -0.30% | 0.22x | 6.1 | 2026-11-30T13:29:35.325396+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 7 | NEAR/USD | 2.9803 | 50.152 | 59.196 | +0.89% | +0.10% | 0.05x | 4.0 | 2026-11-30T13:29:35.325396+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XRP/USD | 0.94014 | 48.667 | 56.252 | +0.25% | +0.11% | 0.19x | 1.1 | 2026-11-30T13:29:35.325396+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XLM/USD | 0.122962 | 42.695 | 50.725 | +0.78% | -0.21% | 0.30x | 0.1 | 2026-11-30T13:29:35.325396+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | PIEVERSE/USD | 3.8395 | 42.439 | 26.860 | +0.53% | +3.01% | 1.05x | 33.3 | 2026-11-30T13:29:35.325396+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 84/100 | Watch | WATCH |
| 11 | DOT/USD | 0.641 | 41.391 | 43.261 | +1.63% | +0.03% | 0.80x | 1.6 | 2026-11-30T13:29:35.325396+00:00 | Not calibrated | WEAK 41/100 | HIGH 67/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.503e-06 | 40.978 | 47.447 | +0.92% | +0.14% | 0.28x | 2.9 | 2026-11-30T13:29:35.325396+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | 2Z/USD | 70.088 | 0.01662 | +0.54% | 1.59x |
| 2 | ZEC/USD | 69.235 | 766.24 | -0.30% | 0.57x |
| 3 | USELESS/USD | 65.567 | 0.08077 | -0.71% | 1.34x |
| 4 | SYRUP/USD | 64.761 | 0.07373 | +1.57% | 1.72x |
| 5 | SKY/USD | 63.930 | 0.04906 | -0.30% | 0.22x |
| 6 | XDG/USD | 61.873 | 0.0582255 | +0.15% | 0.43x |
| 7 | NEAR/USD | 59.196 | 2.9803 | +0.10% | 0.05x |
| 8 | XRP/USD | 56.252 | 0.94014 | +0.11% | 0.19x |
| 9 | XLM/USD | 50.725 | 0.122962 | -0.21% | 0.30x |
| 10 | PEPE/USD | 47.447 | 3.503e-06 | +0.14% | 0.28x |
| 11 | DOT/USD | 43.261 | 0.641 | +0.03% | 0.80x |
| 12 | PIEVERSE/USD | 26.860 | 3.8395 | +3.01% | 1.05x |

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

- Persisted scans: 2450; predictions: 21743; observations: 1484456.
- Matured sampled outcomes across 1/6/24/48h: 56161; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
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

**Writer:** 46428087659 · **Generation:** 2450 · **Legacy run:** 46428087659
**Main quote time:** 2026-11-30T13:29:44.345038+00:00 · **Legacy report time:** 2026-11-30T13:30:49.860335+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SYRUP/USD ⭐ | 0.07373 | 79.83 | +1.57% | 1.72x | STRONG 85/100 | VERY_HIGH 79/100 | Watch |
| 2 | 2Z/USD | 0.01662 | 78.74 | +0.54% | 1.59x | STRONG 84/100 | HIGH 67/100 | Consider small entry |
| 3 | USELESS/USD | 0.08077 | 65.48 | -0.71% | 1.34x | WEAK 43/100 | VERY_HIGH 78/100 | Watch |
| 4 | ZEC/USD | 766.24 | 63.40 | -0.30% | 0.57x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 5 | XDG/USD | 0.0582255 | 56.87 | +0.15% | 0.43x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 6 | SKY/USD | 0.04906 | 54.66 | -0.30% | 0.22x | WEAK 32/100 | VERY_HIGH 81/100 | Do nothing |
| 7 | NEAR/USD | 2.9803 | 50.15 | +0.10% | 0.05x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 8 | XRP/USD | 0.94014 | 48.67 | +0.11% | 0.19x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 9 | XLM/USD | 0.122962 | 42.70 | -0.21% | 0.30x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | PIEVERSE/USD | 3.8395 | 42.44 | +3.01% | 1.05x | MODERATE 46/100 | VERY_HIGH 84/100 | Watch |
| 11 | DOT/USD ⭐ | 0.641 | 41.39 | +0.03% | 0.80x | MODERATE 51/100 | HIGH 67/100 | Watch |
| 12 | PEPE/USD | 3.503e-06 | 40.98 | +0.14% | 0.28x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SYRUP/USD ⭐ | 0.07373 | 73.92 | +0.53% | 4.69x | 1866 | STRONG 92/100 | VERY_HIGH 79/100 | Watch |
| 2 | DRV/USD | 0.383 | 67.35 | +0.86% | 1.34x | 4686 | STRONG 74/100 | HIGH 66/100 | Watch |
| 3 | DOT/USD ⭐ | 0.6404 | 54.65 | +0.19% | 1.05x | 8111 | MODERATE 62/100 | HIGH 67/100 | Watch |

**Same-run overlap:** SYRUP/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
