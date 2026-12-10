# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T13:09:37.423079+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48552273430
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4c48501650ddf0b581df861f7fafb7e5fc835398 (atomic ledger/results publication)
**Ledger generation:** 3680 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 583; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.704 | 102.444 | 95.130 | +7.44% | +1.16% | 1.15x | 9.7 | 2026-12-10T13:09:28.510751+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 2 | AAVE/USD | 94.62 | 82.785 | 63.173 | +2.12% | +0.92% | 2.91x | 6.3 | 2026-12-10T13:09:28.510751+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | FET/USD | 0.0932 | 74.094 | 73.071 | +7.25% | +0.65% | 0.78x | 32.2 | 2026-12-10T13:09:28.510751+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | TRUST/USD | 0.07919 | 55.471 | 48.599 | +2.98% | -0.48% | 1.93x | 19.0 | 2026-12-10T13:09:28.510751+00:00 | Not calibrated | WEAK 43/100 | HIGH 67/100 | Watch | WATCH |
| 5 | MORPHO/USD | 1.29745 | 54.654 | 33.425 | +1.16% | +1.25% | 3.53x | 13.3 | 2026-12-10T13:09:28.510751+00:00 | Not calibrated | STRONG 77/100 | HIGH 66/100 | Watch | WATCH |
| 6 | CAP/USD | 0.096259 | 49.507 | 46.104 | +3.35% | -0.42% | 1.55x | 40.6 | 2026-12-10T13:09:28.510751+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 7 | XDC/USD | 0.0243 | 48.896 | 35.623 | +1.55% | -0.25% | 2.45x | 16.5 | 2026-12-10T13:09:28.510751+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | APE/USD | 0.05017 | 42.916 | 42.544 | +3.15% | +0.97% | 0.55x | 22.0 | 2026-12-10T13:09:28.510751+00:00 | Not calibrated | WEAK 41/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | DOT/USD | 0.5424 | 42.641 | 48.187 | +0.72% | -0.31% | 0.60x | 3.7 | 2026-12-10T13:09:28.510751+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | PIEVERSE/USD | 4.3732 | 38.667 | 31.344 | +0.92% | -0.56% | 2.01x | 15.7 | 2026-12-10T13:09:28.510751+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 11 | TIA/USD | 0.2516 | 33.533 | 37.371 | +1.45% | +0.20% | 0.52x | 8.0 | 2026-12-10T13:09:28.510751+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.130 | 26.704 | +1.16% | 1.15x |
| 2 | FET/USD | 73.071 | 0.0932 | +0.65% | 0.78x |
| 3 | AAVE/USD | 63.173 | 94.62 | +0.92% | 2.91x |
| 4 | TRUST/USD | 48.599 | 0.07919 | -0.48% | 1.93x |
| 5 | DOT/USD | 48.187 | 0.5424 | -0.31% | 0.60x |
| 6 | CAP/USD | 46.104 | 0.096259 | -0.42% | 1.55x |
| 7 | APE/USD | 42.544 | 0.05017 | +0.97% | 0.55x |
| 8 | TIA/USD | 37.371 | 0.2516 | +0.20% | 0.52x |
| 9 | XDC/USD | 35.623 | 0.0243 | -0.25% | 2.45x |
| 10 | MORPHO/USD | 33.425 | 1.29745 | +1.25% | 3.53x |
| 11 | PIEVERSE/USD | 31.344 | 4.3732 | -0.56% | 2.01x |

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

- Persisted scans: 3680; predictions: 34547; observations: 2228978.
- Matured sampled outcomes across 1/6/24/48h: 97460; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48552273430 · **Generation:** 3680 · **Legacy run:** 48552273430
**Main quote time:** 2026-12-10T13:09:37.423079+00:00 · **Legacy report time:** 2026-12-10T13:10:10.559258+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.704 | 102.44 | +1.16% | 1.15x | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | AAVE/USD ⭐ | 94.62 | 82.79 | +0.92% | 2.91x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | FET/USD | 0.0932 | 74.09 | +0.65% | 0.78x | MODERATE 57/100 | VERY_HIGH 74/100 | Watch |
| 4 | TRUST/USD ⭐ | 0.07919 | 55.47 | -0.48% | 1.93x | MODERATE 53/100 | HIGH 67/100 | Watch |
| 5 | MORPHO/USD | 1.29745 | 54.65 | +1.25% | 3.53x | STRONG 77/100 | HIGH 66/100 | Watch |
| 6 | CAP/USD ⭐ | 0.096259 | 49.51 | -0.42% | 1.55x | WEAK 40/100 | VERY_HIGH 83/100 | Watch |
| 7 | XDC/USD | 0.0243 | 48.90 | -0.25% | 2.45x | MODERATE 49/100 | VERY_HIGH 72/100 | Watch |
| 8 | APE/USD | 0.05017 | 42.92 | +0.97% | 0.55x | WEAK 41/100 | EXTREME 94/100 | Do nothing |
| 9 | DOT/USD | 0.5424 | 42.64 | -0.31% | 0.60x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | PIEVERSE/USD | 4.3732 | 38.67 | -0.56% | 2.01x | WEAK 44/100 | VERY_HIGH 72/100 | Watch |
| 11 | TIA/USD | 0.2516 | 33.53 | +0.20% | 0.52x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.803 | 91.13 | +1.75% | 1.22x | 12297 | STRONG 86/100 | HIGH 68/100 | Watch |
| 2 | CAP/USD ⭐ | 0.096337 | 76.84 | +0.64% | 1.98x | 17552 | STRONG 88/100 | HIGH 61/100 | Consider small entry |
| 3 | AAVE/USD ⭐ | 94.75 | 67.30 | +0.17% | 2.14x | 7359 | STRONG 89/100 | HIGH 55/100 | Watch |
| 4 | TRUST/USD ⭐ | 0.07919 | 66.22 | +0.08% | 1.98x | 5890 | MODERATE 68/100 | HIGH 67/100 | Watch |

**Same-run overlap:** VVV/USD, AAVE/USD, TRUST/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
