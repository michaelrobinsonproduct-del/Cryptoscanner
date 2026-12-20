# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T21:37:45.013169+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50682418981
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5e0f72c238846aeac7d89ba943479890feb2ff5b (atomic ledger/results publication)
**Ledger generation:** 4820 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 390.82 | 87.124 | 71.983 | +2.76% | +0.03% | 2.69x | 4.6 | 2026-12-20T21:37:38.104954+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 2 | VVV/USD | 31.816 | 86.276 | 94.809 | +11.34% | +0.03% | 0.13x | 10.4 | 2026-12-20T21:37:38.104954+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.04118 | 85.078 | 79.242 | +5.56% | +0.12% | 1.52x | 4.9 | 2026-12-20T21:37:38.104954+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.11154 | 81.942 | 88.554 | +6.76% | -0.35% | 0.51x | 9.0 | 2026-12-20T21:37:38.104954+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 3.874 | 78.238 | 74.185 | +7.75% | +0.13% | 1.34x | 9.8 | 2026-12-20T21:37:38.104954+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 6 | PROS/USD | 0.6581 | 73.539 | 76.982 | +9.61% | -0.44% | 0.88x | 1.5 | 2026-12-20T21:37:38.104954+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | GEN/USD | 0.0249 | 68.025 | 41.941 | +3.97% | +2.22% | 5.97x | 36.1 | 2026-12-20T21:37:38.104954+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | HYPE/USD | 67.3 | 66.236 | 62.042 | +1.22% | -0.28% | 1.56x | 3.0 | 2026-12-20T21:37:38.104954+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.5255 | 56.306 | 63.708 | +4.31% | -0.08% | 0.30x | 0.7 | 2026-12-20T21:37:38.104954+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | LINK/USD | 7.92371 | 43.449 | 47.542 | +0.27% | -0.02% | 0.60x | 2.5 | 2026-12-20T21:37:38.104954+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | PONS/USD | 0.1551 | 29.082 | 34.647 | +0.85% | +0.06% | 0.41x | 6.5 | 2026-12-20T21:37:38.104954+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | VET/USD | 0.00462 | 21.074 | 25.389 | +1.27% | +0.74% | 0.20x | 32.4 | 2026-12-20T21:37:38.104954+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.809 | 31.816 | +0.03% | 0.13x |
| 2 | ALGO/USD | 88.554 | 0.11154 | -0.35% | 0.51x |
| 3 | NIGHT/USD | 79.242 | 0.04118 | +0.12% | 1.52x |
| 4 | PROS/USD | 76.982 | 0.6581 | -0.44% | 0.88x |
| 5 | PIEVERSE/USD | 74.185 | 3.874 | +0.13% | 1.34x |
| 6 | XMR/USD | 71.983 | 390.82 | +0.03% | 2.69x |
| 7 | PEARL/USD | 63.708 | 1.5255 | -0.08% | 0.30x |
| 8 | HYPE/USD | 62.042 | 67.3 | -0.28% | 1.56x |
| 9 | LINK/USD | 47.542 | 7.92371 | -0.02% | 0.60x |
| 10 | GEN/USD | 41.941 | 0.0249 | +2.22% | 5.97x |
| 11 | PONS/USD | 34.647 | 0.1551 | +0.06% | 0.41x |
| 12 | VET/USD | 25.389 | 0.00462 | +0.74% | 0.20x |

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

- Persisted scans: 4820; predictions: 47431; observations: 2912406.
- Matured sampled outcomes across 1/6/24/48h: 140103; gap abstentions: 46062. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50682418981 · **Generation:** 4820 · **Legacy run:** 50682418981
**Main quote time:** 2026-12-20T21:37:45.013169+00:00 · **Legacy report time:** 2026-12-20T21:38:25.954879+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 390.82 | 87.12 | +0.03% | 2.69x | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | VVV/USD | 31.816 | 86.28 | +0.03% | 0.13x | MODERATE 58/100 | VERY_HIGH 76/100 | Watch |
| 3 | NIGHT/USD ⭐ | 0.04118 | 85.08 | +0.12% | 1.52x | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | ALGO/USD | 0.11154 | 81.94 | -0.35% | 0.51x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 5 | PIEVERSE/USD ⭐ | 3.874 | 78.24 | +0.13% | 1.34x | STRONG 84/100 | HIGH 60/100 | Watch |
| 6 | PROS/USD | 0.6581 | 73.54 | -0.44% | 0.88x | WEAK 42/100 | VERY_HIGH 73/100 | Watch |
| 7 | GEN/USD ⭐ | 0.0249 | 68.03 | +2.22% | 5.97x | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 8 | HYPE/USD | 67.3 | 66.24 | -0.28% | 1.56x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 9 | PEARL/USD | 1.5255 | 56.31 | -0.08% | 0.30x | WEAK 33/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | LINK/USD | 7.92371 | 43.45 | -0.02% | 0.60x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | PONS/USD | 0.1551 | 29.08 | +0.06% | 0.41x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |
| 12 | VET/USD | 0.00462 | 21.07 | +0.74% | 0.20x | WEAK 31/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD ⭐ | 0.02503 | 85.98 | +2.22% | 5.97x | 2853 | STRONG 98/100 | VERY_HIGH 72/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.0408 | 80.34 | +0.12% | 1.52x | 17055 | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | PIEVERSE/USD ⭐ | 3.872 | 74.21 | +0.13% | 1.34x | 3288 | STRONG 77/100 | HIGH 66/100 | Watch |

**Same-run overlap:** NIGHT/USD, PIEVERSE/USD, GEN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
