# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T17:30:21.343964+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48835909270
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3f33cb356b08b6b863a4cca065cd9e6dc3ce4bdc (atomic ledger/results publication)
**Ledger generation:** 3815 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 39.05 | 97.913 | 97.438 | +8.38% | -0.43% | 1.26x | 5.1 | 2026-12-11T17:30:13.093175+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XLM/USD | 0.122617 | 87.919 | 76.904 | +4.54% | +0.85% | 1.68x | 7.2 | 2026-12-11T17:30:13.093175+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SENT/USD | 0.025787 | 85.302 | 73.519 | +11.10% | +0.75% | 1.80x | 5.0 | 2026-12-11T17:30:13.093175+00:00 | Not calibrated | STRONG 88/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | TRUST/USD | 0.07973 | 83.341 | 77.997 | +6.55% | -1.39% | 2.23x | 10.1 | 2026-12-11T17:30:13.093175+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 5 | ALGO/USD | 0.10076 | 80.567 | 81.477 | +4.35% | -0.10% | 0.96x | 7.9 | 2026-12-11T17:30:13.093175+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 6 | PONS/USD | 0.1168 | 66.469 | 71.947 | +10.61% | -0.26% | 0.58x | 8.6 | 2026-12-11T17:30:13.093175+00:00 | Not calibrated | WEAK 38/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | GRASS/USD | 0.3185 | 65.491 | 62.554 | +4.80% | -1.42% | 2.01x | 22.0 | 2026-12-11T17:30:13.093175+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 8 | XAUT/USD | 3693.7 | 55.564 | 41.050 | +1.00% | -0.10% | 3.05x | 0.3 | 2026-12-11T17:30:13.093175+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5752 | 53.654 | 59.396 | +0.88% | -0.12% | 0.49x | 3.5 | 2026-12-11T17:30:13.093175+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ADA/USD | 0.124971 | 51.687 | 47.022 | +0.56% | -0.27% | 1.60x | 5.7 | 2026-12-11T17:30:13.093175+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5516 | 51.636 | 55.793 | +3.47% | +0.20% | 0.48x | 5.4 | 2026-12-11T17:30:13.093175+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | FUN/USD | 0.01046 | 51.082 | 58.911 | +4.70% | -0.29% | 0.36x | 9.6 | 2026-12-11T17:30:13.093175+00:00 | Not calibrated | WEAK 31/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 97.438 | 39.05 | -0.43% | 1.26x |
| 2 | ALGO/USD | 81.477 | 0.10076 | -0.10% | 0.96x |
| 3 | TRUST/USD | 77.997 | 0.07973 | -1.39% | 2.23x |
| 4 | XLM/USD | 76.904 | 0.122617 | +0.85% | 1.68x |
| 5 | SENT/USD | 73.519 | 0.025787 | +0.75% | 1.80x |
| 6 | PONS/USD | 71.947 | 0.1168 | -0.26% | 0.58x |
| 7 | GRASS/USD | 62.554 | 0.3185 | -1.42% | 2.01x |
| 8 | SUI/USD | 59.396 | 0.5752 | -0.12% | 0.49x |
| 9 | FUN/USD | 58.911 | 0.01046 | -0.29% | 0.36x |
| 10 | DOT/USD | 55.793 | 0.5516 | +0.20% | 0.48x |
| 11 | ADA/USD | 47.022 | 0.124971 | -0.27% | 1.60x |
| 12 | XAUT/USD | 41.050 | 3693.7 | -0.10% | 3.05x |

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

- Persisted scans: 3815; predictions: 36031; observations: 2309134.
- Matured sampled outcomes across 1/6/24/48h: 103278; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 708 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48835909270 · **Generation:** 3815 · **Legacy run:** 48835909270
**Main quote time:** 2026-12-11T17:30:21.343964+00:00 · **Legacy report time:** 2026-12-11T17:30:56.451947+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 39.05 | 97.91 | -0.43% | 1.26x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 2 | XLM/USD ⭐ | 0.122617 | 87.92 | +0.85% | 1.68x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | SENT/USD ⭐ | 0.025787 | 85.30 | +0.75% | 1.80x | STRONG 98/100 | HIGH 67/100 | Consider small entry |
| 4 | TRUST/USD | 0.07973 | 83.34 | -1.39% | 2.23x | MODERATE 67/100 | VERY_HIGH 71/100 | Do nothing |
| 5 | ALGO/USD | 0.10076 | 80.57 | -0.10% | 0.96x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 6 | PONS/USD | 0.1168 | 66.47 | -0.26% | 0.58x | WEAK 38/100 | EXTREME 88/100 | Do nothing |
| 7 | GRASS/USD | 0.3185 | 65.49 | -1.42% | 2.01x | MODERATE 53/100 | VERY_HIGH 77/100 | Do nothing |
| 8 | XAUT/USD | 3693.7 | 55.56 | -0.10% | 3.05x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 9 | SUI/USD | 0.5752 | 53.65 | -0.12% | 0.49x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ADA/USD | 0.124971 | 51.69 | -0.27% | 1.60x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 11 | DOT/USD | 0.5516 | 51.64 | +0.20% | 0.48x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |
| 12 | FUN/USD | 0.01046 | 51.08 | -0.29% | 0.36x | WEAK 31/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.12222 | 88.16 | +0.85% | 1.68x | 9245 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | SENT/USD ⭐ | 0.025787 | 76.09 | +0.75% | 1.80x | 5052 | STRONG 93/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** XLM/USD, SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
