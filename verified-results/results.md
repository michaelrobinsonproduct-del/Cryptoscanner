# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T06:39:35.945863+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48488464537
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** da12476e621904bae78bf79138efae1e7ccaf93a (atomic ledger/results publication)
**Ledger generation:** 3643 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRN/USD | 0.122762 | 97.590 | 90.527 | +7.78% | -1.59% | 5.12x | 5.1 | 2026-12-10T06:39:27.097001+00:00 | Not calibrated | STRONG 79/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | DOT/USD | 0.5487 | 78.226 | 60.469 | +1.89% | +0.55% | 9.21x | 1.8 | 2026-12-10T06:39:27.097001+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | TRUST/USD | 0.08007 | 63.563 | 59.960 | +4.12% | +2.08% | 0.32x | 21.3 | 2026-12-10T06:39:27.097001+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | TAO/USD | 152.4407 | 56.752 | 63.726 | +1.54% | +0.32% | 0.14x | 4.1 | 2026-12-10T06:39:27.097001+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | LTC/USD | 36.1 | 51.753 | 57.514 | +0.56% | +0.31% | 0.27x | 2.8 | 2026-12-10T06:39:27.097001+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | VVV/USD | 25.277 | 50.139 | 57.023 | +1.70% | -0.71% | 0.67x | 11.1 | 2026-12-10T06:39:27.097001+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 7 | XPL/USD | 0.02496 | 36.309 | 42.723 | +1.59% | -0.28% | 0.50x | 8.0 | 2026-12-10T06:39:27.097001+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 8 | HBAR/USD | 0.049 | 34.710 | 39.775 | +0.35% | +0.68% | 0.16x | 4.1 | 2026-12-10T06:39:27.097001+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TRUMP/USD | 0.7708 | 24.868 | 31.722 | +0.56% | -0.25% | 0.44x | 13.0 | 2026-12-10T06:39:27.097001+00:00 | Not calibrated | WEAK 12/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | XDC/USD | 0.02401 | 21.134 | 26.444 | +0.33% | +0.38% | 0.28x | 16.7 | 2026-12-10T06:39:27.097001+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRN/USD | 90.527 | 0.122762 | -1.59% | 5.12x |
| 2 | TAO/USD | 63.726 | 152.4407 | +0.32% | 0.14x |
| 3 | DOT/USD | 60.469 | 0.5487 | +0.55% | 9.21x |
| 4 | TRUST/USD | 59.960 | 0.08007 | +2.08% | 0.32x |
| 5 | LTC/USD | 57.514 | 36.1 | +0.31% | 0.27x |
| 6 | VVV/USD | 57.023 | 25.277 | -0.71% | 0.67x |
| 7 | XPL/USD | 42.723 | 0.02496 | -0.28% | 0.50x |
| 8 | HBAR/USD | 39.775 | 0.049 | +0.68% | 0.16x |
| 9 | TRUMP/USD | 31.722 | 0.7708 | -0.25% | 0.44x |
| 10 | XDC/USD | 26.444 | 0.02401 | +0.38% | 0.28x |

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

- Persisted scans: 3643; predictions: 34270; observations: 2207080.
- Matured sampled outcomes across 1/6/24/48h: 96517; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48488464537 · **Generation:** 3643 · **Legacy run:** 48488464537
**Main quote time:** 2026-12-10T06:39:35.945863+00:00 · **Legacy report time:** 2026-12-10T06:40:23.007847+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRN/USD | 0.122762 | 97.59 | -1.59% | 5.12x | STRONG 79/100 | HIGH 65/100 | Do nothing |
| 2 | DOT/USD ⭐ | 0.5487 | 78.23 | +0.55% | 9.21x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | TRUST/USD | 0.08007 | 63.56 | +2.08% | 0.32x | MODERATE 52/100 | VERY_HIGH 82/100 | Watch |
| 4 | TAO/USD | 152.4407 | 56.75 | +0.32% | 0.14x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 5 | LTC/USD | 36.1 | 51.75 | +0.31% | 0.27x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 6 | VVV/USD ⭐ | 25.277 | 50.14 | -0.71% | 0.67x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |
| 7 | XPL/USD | 0.02496 | 36.31 | -0.28% | 0.50x | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing |
| 8 | HBAR/USD | 0.049 | 34.71 | +0.68% | 0.16x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 9 | TRUMP/USD | 0.7708 | 24.87 | -0.25% | 0.44x | WEAK 12/100 | EXTREME 87/100 | Do nothing |
| 10 | XDC/USD | 0.02401 | 21.13 | +0.38% | 0.28x | WEAK 36/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DOT/USD ⭐ | 0.5483 | 76.54 | +0.83% | 10.15x | 11108 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 25.244 | 58.40 | +0.21% | 1.96x | 10951 | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 3 | PENGU/USD | 0.003409 | 51.56 | +0.18% | 3.44x | 2381 | STRONG 71/100 | HIGH 60/100 | Watch |

**Same-run overlap:** DOT/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
