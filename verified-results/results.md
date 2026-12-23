# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T22:14:32.754414+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51449908533
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 40e0269dfc5500f6de01daf426d1ff1b56977c2e (atomic ledger/results publication)
**Ledger generation:** 5202 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 32.531 | 98.945 | 92.138 | +10.04% | +2.43% | 0.46x | 7.4 | 2026-12-23T22:14:24.956432+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | JTO/USD | 0.16021 | 97.255 | 76.188 | +8.73% | +1.21% | 13.21x | 3.1 | 2026-12-23T22:14:24.956432+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | ENA/USD | 0.1274 | 80.306 | 74.808 | +4.77% | +1.60% | 0.75x | 7.8 | 2026-12-23T22:14:24.956432+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 4 | VIRTUAL/USD | 0.3098 | 79.079 | 59.358 | +4.77% | +0.94% | 4.62x | 12.9 | 2026-12-23T22:14:24.956432+00:00 | Not calibrated | STRONG 90/100 | HIGH 66/100 | Consider small entry | WATCH |
| 5 | ONDO/USD | 0.16162 | 78.456 | 58.750 | +3.06% | +0.94% | 2.98x | 7.4 | 2026-12-23T22:14:24.956432+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | PUMP/USD | 0.002753 | 74.151 | 70.706 | +4.80% | +1.81% | 0.44x | 10.9 | 2026-12-23T22:14:24.956432+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | TAO/USD | 168.9258 | 73.943 | 57.436 | +0.96% | +0.73% | 2.29x | 8.6 | 2026-12-23T22:14:24.956432+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | XPL/USD | 0.02518 | 61.002 | 53.905 | +4.05% | +1.48% | 0.97x | 11.9 | 2026-12-23T22:14:24.956432+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 9 | MON/USD | 0.00841 | 58.328 | 63.246 | +5.26% | +0.00% | 0.51x | 23.8 | 2026-12-23T22:14:24.956432+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | TRX/USD | 0.284367 | 36.926 | 43.025 | +0.50% | +0.13% | 0.33x | 1.2 | 2026-12-23T22:14:24.956432+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | KAS/USD | 0.02279 | 34.816 | 39.503 | +2.24% | -0.13% | 0.60x | 17.6 | 2026-12-23T22:14:24.956432+00:00 | Not calibrated | WEAK 17/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | PONS/USD | 0.1357 | 32.520 | 31.706 | +1.12% | +1.79% | 0.19x | 14.7 | 2026-12-23T22:14:24.956432+00:00 | Not calibrated | WEAK 41/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 92.138 | 32.531 | +2.43% | 0.46x |
| 2 | JTO/USD | 76.188 | 0.16021 | +1.21% | 13.21x |
| 3 | ENA/USD | 74.808 | 0.1274 | +1.60% | 0.75x |
| 4 | PUMP/USD | 70.706 | 0.002753 | +1.81% | 0.44x |
| 5 | MON/USD | 63.246 | 0.00841 | +0.00% | 0.51x |
| 6 | VIRTUAL/USD | 59.358 | 0.3098 | +0.94% | 4.62x |
| 7 | ONDO/USD | 58.750 | 0.16162 | +0.94% | 2.98x |
| 8 | TAO/USD | 57.436 | 168.9258 | +0.73% | 2.29x |
| 9 | XPL/USD | 53.905 | 0.02518 | +1.48% | 0.97x |
| 10 | TRX/USD | 43.025 | 0.284367 | +0.13% | 0.33x |
| 11 | KAS/USD | 39.503 | 0.02279 | -0.13% | 0.60x |
| 12 | PONS/USD | 31.706 | 0.1357 | +1.79% | 0.19x |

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

- Persisted scans: 5202; predictions: 50265; observations: 3141654.
- Matured sampled outcomes across 1/6/24/48h: 148242; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1073 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51449908533 · **Generation:** 5202 · **Legacy run:** 51449908533
**Main quote time:** 2026-12-23T22:14:32.754414+00:00 · **Legacy report time:** 2026-12-23T22:15:18.769638+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 32.531 | 98.95 | +2.43% | 0.46x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 2 | JTO/USD | 0.16021 | 97.25 | +1.21% | 13.21x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | ENA/USD ⭐ | 0.1274 | 80.31 | +1.60% | 0.75x | STRONG 80/100 | HIGH 62/100 | Watch |
| 4 | VIRTUAL/USD ⭐ | 0.3098 | 79.08 | +0.94% | 4.62x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 5 | ONDO/USD ⭐ | 0.16162 | 78.46 | +0.94% | 2.98x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | PUMP/USD | 0.002753 | 74.15 | +1.81% | 0.44x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 7 | TAO/USD | 168.9258 | 73.94 | +0.73% | 2.29x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 8 | XPL/USD ⭐ | 0.02518 | 61.00 | +1.48% | 0.97x | MODERATE 66/100 | VERY_HIGH 80/100 | Watch |
| 9 | MON/USD | 0.00841 | 58.33 | +0.00% | 0.51x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |
| 10 | TRX/USD | 0.284367 | 36.93 | +0.13% | 0.33x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 11 | KAS/USD ⭐ | 0.02279 | 34.82 | -0.13% | 0.60x | WEAK 27/100 | EXTREME 87/100 | Do nothing |
| 12 | PONS/USD | 0.1357 | 32.52 | +1.79% | 0.19x | WEAK 41/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1277 | 83.45 | +1.11% | 1.22x | 5534 | STRONG 82/100 | HIGH 68/100 | Watch |
| 2 | XPL/USD ⭐ | 0.02518 | 79.41 | +0.48% | 2.77x | 3404 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | ONDO/USD ⭐ | 0.16162 | 72.95 | +0.67% | 2.40x | 9831 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | VIRTUAL/USD ⭐ | 0.3098 | 62.29 | +0.39% | 1.28x | 1263 | STRONG 71/100 | HIGH 66/100 | Watch |
| 5 | KAS/USD ⭐ | 0.02279 | 47.25 | +0.40% | 1.18x | 2028 | MODERATE 64/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** ENA/USD, VIRTUAL/USD, ONDO/USD, XPL/USD, KAS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
