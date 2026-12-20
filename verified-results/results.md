# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T10:32:38.415746+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50613073353
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 98291d62e0f9975a6ee6acfca8fca92ac592d47f (atomic ledger/results publication)
**Ledger generation:** 4773 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10984 | 74.197 | 74.008 | +5.13% | +0.60% | 0.72x | 7.3 | 2026-12-20T10:32:31.142279+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | VVV/USD | 29.833 | 73.213 | 75.541 | +4.40% | +1.08% | 0.23x | 10.1 | 2026-12-20T10:32:31.142279+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | PROS/USD | 0.6316 | 65.139 | 59.546 | +5.20% | +0.10% | 1.51x | 17.4 | 2026-12-20T10:32:31.142279+00:00 | Not calibrated | MODERATE 63/100 | HIGH 66/100 | Watch | WATCH |
| 4 | USELESS/USD | 0.11812 | 63.705 | 53.542 | +4.20% | +0.43% | 1.80x | 21.3 | 2026-12-20T10:32:31.142279+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 3.6864 | 53.736 | 44.369 | +2.53% | +2.71% | 0.58x | 14.4 | 2026-12-20T10:32:31.142279+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | MORPHO/USD | 1.76145 | 46.426 | 47.064 | +2.67% | -0.21% | 1.04x | 7.4 | 2026-12-20T10:32:31.142279+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 7 | NIGHT/USD | 0.03928 | 40.184 | 42.406 | +0.69% | -0.10% | 0.83x | 2.5 | 2026-12-20T10:32:31.142279+00:00 | Not calibrated | WEAK 25/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | PEARL/USD | 1.4768 | 36.896 | 38.648 | +0.98% | +0.33% | 0.66x | 8.8 | 2026-12-20T10:32:31.142279+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | PONS/USD | 0.1567 | 35.665 | 37.871 | +1.89% | -0.19% | 0.88x | 12.8 | 2026-12-20T10:32:31.142279+00:00 | Not calibrated | WEAK 18/100 | EXTREME 86/100 | Do nothing | WATCH |
| 10 | TRUST/USD | 0.08215 | 33.809 | 43.071 | +2.61% | -0.33% | 0.24x | 23.2 | 2026-12-20T10:32:31.142279+00:00 | Not calibrated | WEAK 12/100 | EXTREME 93/100 | Do nothing | WATCH |
| 11 | RIVER/USD | 1.2383 | 30.801 | 34.673 | +3.40% | -0.80% | 1.01x | 43.6 | 2026-12-20T10:32:31.142279+00:00 | Not calibrated | WEAK 10/100 | EXTREME 95/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 75.541 | 29.833 | +1.08% | 0.23x |
| 2 | ALGO/USD | 74.008 | 0.10984 | +0.60% | 0.72x |
| 3 | PROS/USD | 59.546 | 0.6316 | +0.10% | 1.51x |
| 4 | USELESS/USD | 53.542 | 0.11812 | +0.43% | 1.80x |
| 5 | MORPHO/USD | 47.064 | 1.76145 | -0.21% | 1.04x |
| 6 | PIEVERSE/USD | 44.369 | 3.6864 | +2.71% | 0.58x |
| 7 | TRUST/USD | 43.071 | 0.08215 | -0.33% | 0.24x |
| 8 | NIGHT/USD | 42.406 | 0.03928 | -0.10% | 0.83x |
| 9 | PEARL/USD | 38.648 | 1.4768 | +0.33% | 0.66x |
| 10 | PONS/USD | 37.871 | 0.1567 | -0.19% | 0.88x |
| 11 | RIVER/USD | 34.673 | 1.2383 | -0.80% | 1.01x |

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

- Persisted scans: 4773; predictions: 46935; observations: 2884065.
- Matured sampled outcomes across 1/6/24/48h: 138632; gap abstentions: 45623. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50613073353 · **Generation:** 4773 · **Legacy run:** 50613073353
**Main quote time:** 2026-12-20T10:32:38.415746+00:00 · **Legacy report time:** 2026-12-20T10:33:18.343004+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10984 | 74.20 | +0.60% | 0.72x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 2 | VVV/USD | 29.833 | 73.21 | +1.08% | 0.23x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 3 | PROS/USD ⭐ | 0.6316 | 65.14 | +0.10% | 1.51x | STRONG 73/100 | HIGH 66/100 | Watch |
| 4 | USELESS/USD ⭐ | 0.11812 | 63.71 | +0.43% | 1.80x | STRONG 77/100 | VERY_HIGH 72/100 | Watch |
| 5 | PIEVERSE/USD | 3.6864 | 53.74 | +2.71% | 0.58x | MODERATE 52/100 | VERY_HIGH 81/100 | Watch |
| 6 | MORPHO/USD | 1.76145 | 46.43 | -0.21% | 1.04x | WEAK 33/100 | VERY_HIGH 73/100 | Do nothing |
| 7 | NIGHT/USD | 0.03928 | 40.18 | -0.10% | 0.83x | WEAK 25/100 | HIGH 68/100 | Do nothing |
| 8 | PEARL/USD | 1.4768 | 36.90 | +0.33% | 0.66x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |
| 9 | PONS/USD | 0.1567 | 35.66 | -0.19% | 0.88x | WEAK 18/100 | EXTREME 86/100 | Do nothing |
| 10 | TRUST/USD | 0.08215 | 33.81 | -0.33% | 0.24x | WEAK 12/100 | EXTREME 93/100 | Do nothing |
| 11 | RIVER/USD | 1.2383 | 30.80 | -0.80% | 1.01x | WEAK 10/100 | EXTREME 95/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.05101 | 91.03 | +1.73% | 24.43x | 5804 | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 2 | USELESS/USD ⭐ | 0.11782 | 76.58 | +0.43% | 1.80x | 4330 | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 3 | PROS/USD ⭐ | 0.6324 | 73.46 | +0.10% | 1.51x | 4336 | STRONG 72/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** PROS/USD, USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
