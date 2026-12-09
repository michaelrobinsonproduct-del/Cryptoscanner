# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T16:50:03.208472+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48352875416
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 45e17f2d4949f048e29d3943df2a9fe6ac6a042b (atomic ledger/results publication)
**Ledger generation:** 3566 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1513.49 | 110.398 | 95.619 | +5.96% | -0.04% | 2.58x | 2.2 | 2026-12-09T16:49:55.435394+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 50802 | 104.515 | 99.990 | +7.42% | +0.13% | 1.39x | 0.0 | 2026-12-09T16:49:55.435394+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SOL/USD | 62.29 | 94.487 | 84.810 | +4.37% | -0.02% | 1.98x | 1.6 | 2026-12-09T16:49:55.435394+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 63.44 | 90.418 | 99.212 | +6.95% | -0.14% | 0.19x | 1.6 | 2026-12-09T16:49:55.435394+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.78359 | 84.831 | 76.504 | +6.23% | +1.57% | 1.05x | 25.1 | 2026-12-09T16:49:55.435394+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | XRP/USD | 0.81489 | 81.063 | 78.358 | +3.35% | -0.20% | 1.37x | 0.1 | 2026-12-09T16:49:55.435394+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ADA/USD | 0.131306 | 80.789 | 73.638 | +2.97% | +0.22% | 1.60x | 4.3 | 2026-12-09T16:49:55.435394+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | TRUST/USD | 0.07529 | 76.549 | 78.942 | +7.02% | -0.54% | 1.03x | 25.3 | 2026-12-09T16:49:55.435394+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 9 | LINK/USD | 7.53638 | 76.069 | 78.317 | +3.72% | +0.02% | 0.77x | 5.5 | 2026-12-09T16:49:55.435394+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 10 | DOT/USD | 0.54 | 74.900 | 58.786 | +2.90% | +0.22% | 7.71x | 1.9 | 2026-12-09T16:49:55.435394+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | LTC/USD | 36.38 | 74.689 | 81.098 | +4.12% | -0.03% | 0.37x | 5.5 | 2026-12-09T16:49:55.435394+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0497929 | 74.455 | 73.107 | +2.61% | +0.00% | 1.13x | 0.4 | 2026-12-09T16:49:55.435394+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.990 | 50802 | +0.13% | 1.39x |
| 2 | HYPE/USD | 99.212 | 63.44 | -0.14% | 0.19x |
| 3 | ETH/USD | 95.619 | 1513.49 | -0.04% | 2.58x |
| 4 | SOL/USD | 84.810 | 62.29 | -0.02% | 1.98x |
| 5 | LTC/USD | 81.098 | 36.38 | -0.03% | 0.37x |
| 6 | TRUST/USD | 78.942 | 0.07529 | -0.54% | 1.03x |
| 7 | XRP/USD | 78.358 | 0.81489 | -0.20% | 1.37x |
| 8 | LINK/USD | 78.317 | 7.53638 | +0.02% | 0.77x |
| 9 | DGAI/USD | 76.504 | 0.78359 | +1.57% | 1.05x |
| 10 | ADA/USD | 73.638 | 0.131306 | +0.22% | 1.60x |
| 11 | XDG/USD | 73.107 | 0.0497929 | +0.00% | 1.13x |
| 12 | DOT/USD | 58.786 | 0.54 | +0.22% | 7.71x |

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

- Persisted scans: 3566; predictions: 33520; observations: 2161037.
- Matured sampled outcomes across 1/6/24/48h: 94075; gap abstentions: 36313. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48352875416 · **Generation:** 3566 · **Legacy run:** 48352875416
**Main quote time:** 2026-12-09T16:50:03.208472+00:00 · **Legacy report time:** 2026-12-09T16:50:34.510430+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1513.49 | 110.40 | -0.04% | 2.58x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD ⭐ | 50802 | 104.51 | +0.13% | 1.39x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD | 62.29 | 94.49 | -0.02% | 1.98x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 63.44 | 90.42 | -0.14% | 0.19x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 5 | DGAI/USD | 0.78359 | 84.83 | +1.57% | 1.05x | MODERATE 67/100 | VERY_HIGH 74/100 | Watch |
| 6 | XRP/USD | 0.81489 | 81.06 | -0.20% | 1.37x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 7 | ADA/USD ⭐ | 0.131306 | 80.79 | +0.22% | 1.60x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 8 | TRUST/USD | 0.07529 | 76.55 | -0.54% | 1.03x | WEAK 38/100 | VERY_HIGH 80/100 | Watch |
| 9 | LINK/USD ⭐ | 7.53638 | 76.07 | +0.02% | 0.77x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 10 | DOT/USD | 0.54 | 74.90 | +0.22% | 7.71x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 11 | LTC/USD | 36.38 | 74.69 | -0.03% | 0.37x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 12 | XDG/USD | 0.0497929 | 74.45 | +0.00% | 1.13x | MODERATE 62/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 50906.3 | 100.00 | +0.23% | 1.76x | 155510 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LINK/USD ⭐ | 7.53638 | 99.71 | +0.13% | 5.11x | 7596 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | ADA/USD ⭐ | 0.131306 | 80.07 | +0.13% | 1.30x | 8907 | STRONG 75/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD, ADA/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
