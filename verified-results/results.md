# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T13:39:45.424409+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46429776430
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** f21da511f7607bb4caaf60c9cf473d5045e2954b (atomic ledger/results publication)
**Ledger generation:** 2451 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | 2Z/USD | 0.01669 | 76.893 | 73.135 | +6.44% | +0.84% | 0.95x | 6.0 | 2026-11-30T13:39:36.529297+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | SYRUP/USD | 0.07279 | 72.045 | 58.410 | +5.94% | -0.27% | 4.01x | 28.9 | 2026-11-30T13:39:36.529297+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 85/100 | Do nothing | WATCH |
| 3 | CAP/USD | 0.093103 | 67.087 | 42.551 | +2.01% | +1.91% | 16.43x | 6.1 | 2026-11-30T13:39:36.529297+00:00 | Not calibrated | STRONG 89/100 | HIGH 67/100 | Watch | WATCH |
| 4 | USELESS/USD | 0.07979 | 63.493 | 70.982 | +10.42% | -0.51% | 0.51x | 18.8 | 2026-11-30T13:39:36.529297+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | SKY/USD | 0.04902 | 58.993 | 59.246 | +4.63% | -0.53% | 1.24x | 14.3 | 2026-11-30T13:39:36.529297+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 6 | ZEC/USD | 765.77 | 58.622 | 66.773 | +2.05% | -0.13% | 0.25x | 5.1 | 2026-11-30T13:39:36.529297+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XDG/USD | 0.0579415 | 50.324 | 57.681 | +0.88% | -0.09% | 0.31x | 1.4 | 2026-11-30T13:39:36.529297+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | DRV/USD | 0.38059 | 49.647 | 45.437 | +2.55% | +0.55% | 1.14x | 14.7 | 2026-11-30T13:39:36.529297+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.9627 | 43.544 | 54.674 | +0.29% | -0.47% | 0.12x | 4.7 | 2026-11-30T13:39:36.529297+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XLM/USD | 0.122519 | 42.890 | 48.038 | +0.41% | -0.33% | 0.65x | 0.2 | 2026-11-30T13:39:36.529297+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | FUN/USD | 0.01165 | 42.026 | 46.477 | +3.19% | -0.26% | 0.68x | 17.2 | 2026-11-30T13:39:36.529297+00:00 | Not calibrated | WEAK 21/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | DOT/USD | 0.6376 | 37.174 | 38.640 | +1.09% | -0.14% | 0.92x | 3.1 | 2026-11-30T13:39:36.529297+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | 2Z/USD | 73.135 | 0.01669 | +0.84% | 0.95x |
| 2 | USELESS/USD | 70.982 | 0.07979 | -0.51% | 0.51x |
| 3 | ZEC/USD | 66.773 | 765.77 | -0.13% | 0.25x |
| 4 | SKY/USD | 59.246 | 0.04902 | -0.53% | 1.24x |
| 5 | SYRUP/USD | 58.410 | 0.07279 | -0.27% | 4.01x |
| 6 | XDG/USD | 57.681 | 0.0579415 | -0.09% | 0.31x |
| 7 | NEAR/USD | 54.674 | 2.9627 | -0.47% | 0.12x |
| 8 | XLM/USD | 48.038 | 0.122519 | -0.33% | 0.65x |
| 9 | FUN/USD | 46.477 | 0.01165 | -0.26% | 0.68x |
| 10 | DRV/USD | 45.437 | 0.38059 | +0.55% | 1.14x |
| 11 | CAP/USD | 42.551 | 0.093103 | +1.91% | 16.43x |
| 12 | DOT/USD | 38.640 | 0.6376 | -0.14% | 0.92x |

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

- Persisted scans: 2451; predictions: 21755; observations: 1485065.
- Matured sampled outcomes across 1/6/24/48h: 56194; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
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

**Writer:** 46429776430 · **Generation:** 2451 · **Legacy run:** 46429776430
**Main quote time:** 2026-11-30T13:39:45.424409+00:00 · **Legacy report time:** 2026-11-30T13:40:51.364916+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | 2Z/USD ⭐ | 0.01669 | 76.89 | +0.84% | 0.95x | STRONG 78/100 | VERY_HIGH 74/100 | Watch |
| 2 | SYRUP/USD | 0.07279 | 72.04 | -0.27% | 4.01x | MODERATE 56/100 | EXTREME 85/100 | Do nothing |
| 3 | CAP/USD ⭐ | 0.093103 | 67.09 | +1.91% | 16.43x | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 4 | USELESS/USD | 0.07979 | 63.49 | -0.51% | 0.51x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 5 | SKY/USD | 0.04902 | 58.99 | -0.53% | 1.24x | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing |
| 6 | ZEC/USD | 765.77 | 58.62 | -0.13% | 0.25x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XDG/USD | 0.0579415 | 50.32 | -0.09% | 0.31x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | DRV/USD ⭐ | 0.38059 | 49.65 | +0.55% | 1.14x | MODERATE 65/100 | VERY_HIGH 73/100 | Watch |
| 9 | NEAR/USD | 2.9627 | 43.54 | -0.47% | 0.12x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XLM/USD | 0.122519 | 42.89 | -0.33% | 0.65x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | FUN/USD | 0.01165 | 42.03 | -0.26% | 0.68x | WEAK 21/100 | EXTREME 87/100 | Do nothing |
| 12 | DOT/USD | 0.6376 | 37.17 | -0.14% | 0.92x | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ME/USD | 0.0335 | 69.29 | +0.60% | 1.03x | 2253 | MODERATE 60/100 | EXTREME 86/100 | Do nothing |
| 2 | 2Z/USD ⭐ | 0.01672 | 67.24 | +0.30% | 1.24x | 1639 | STRONG 79/100 | VERY_HIGH 74/100 | Watch |
| 3 | CAP/USD ⭐ | 0.092859 | 62.77 | +3.99% | 4.26x | 4187 | STRONG 96/100 | VERY_HIGH 77/100 | Watch |
| 4 | DRV/USD ⭐ | 0.38001 | 54.75 | +0.28% | 1.05x | 4712 | MODERATE 62/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** 2Z/USD, CAP/USD, DRV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
