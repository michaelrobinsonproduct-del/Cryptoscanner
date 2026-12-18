# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T19:27:40.825370+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50370081045
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 13ae6a32810a8c3fdc3702de8eb6bb9031e0da5e (atomic ledger/results publication)
**Ledger generation:** 4613 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1497.33 | 94.252 | 85.153 | +4.31% | -0.30% | 2.06x | 0.1 | 2026-12-18T19:27:33.068011+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10744 | 92.350 | 86.310 | +5.27% | +1.52% | 0.84x | 11.2 | 2026-12-18T19:27:33.068011+00:00 | Not calibrated | STRONG 71/100 | HIGH 68/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.002762 | 90.873 | 79.053 | +9.60% | -0.04% | 2.20x | 7.2 | 2026-12-18T19:27:33.068011+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5872 | 89.279 | 90.779 | +5.23% | -0.44% | 1.07x | 1.7 | 2026-12-18T19:27:33.068011+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0475881 | 82.877 | 80.569 | +4.30% | -0.16% | 1.31x | 2.2 | 2026-12-18T19:27:33.068011+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 6 | MON/USD | 0.00865 | 82.513 | 83.662 | +8.53% | +0.58% | 0.59x | 23.2 | 2026-12-18T19:27:33.068011+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | VVV/USD | 27.506 | 79.358 | 88.012 | +5.44% | -0.05% | 0.16x | 10.2 | 2026-12-18T19:27:33.068011+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | LINK/USD | 7.74811 | 79.066 | 82.394 | +4.01% | -0.27% | 0.80x | 1.4 | 2026-12-18T19:27:33.068011+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 9 | HYPE/USD | 65.27 | 77.383 | 85.141 | +4.42% | -0.46% | 0.45x | 1.5 | 2026-12-18T19:27:33.068011+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.3369 | 76.637 | 86.694 | +4.80% | -0.37% | 0.18x | 3.9 | 2026-12-18T19:27:33.068011+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SOL/USD | 57.7 | 74.918 | 74.997 | +2.98% | -0.55% | 1.27x | 1.7 | 2026-12-18T19:27:33.068011+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 12 | VIRTUAL/USD | 0.2921 | 70.091 | 71.041 | +8.59% | -0.03% | 0.92x | 10.3 | 2026-12-18T19:27:33.068011+00:00 | Not calibrated | WEAK 35/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SUI/USD | 90.779 | 0.5872 | -0.44% | 1.07x |
| 2 | VVV/USD | 88.012 | 27.506 | -0.05% | 0.16x |
| 3 | NEAR/USD | 86.694 | 2.3369 | -0.37% | 0.18x |
| 4 | ALGO/USD | 86.310 | 0.10744 | +1.52% | 0.84x |
| 5 | ETH/USD | 85.153 | 1497.33 | -0.30% | 2.06x |
| 6 | HYPE/USD | 85.141 | 65.27 | -0.46% | 0.45x |
| 7 | MON/USD | 83.662 | 0.00865 | +0.58% | 0.59x |
| 8 | LINK/USD | 82.394 | 7.74811 | -0.27% | 0.80x |
| 9 | XDG/USD | 80.569 | 0.0475881 | -0.16% | 1.31x |
| 10 | PUMP/USD | 79.053 | 0.002762 | -0.04% | 2.20x |
| 11 | SOL/USD | 74.997 | 57.7 | -0.55% | 1.27x |
| 12 | VIRTUAL/USD | 71.041 | 0.2921 | -0.03% | 0.92x |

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

- Persisted scans: 4613; predictions: 45220; observations: 2787765.
- Matured sampled outcomes across 1/6/24/48h: 134772; gap abstentions: 42110. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50370081045 · **Generation:** 4613 · **Legacy run:** 50370081045
**Main quote time:** 2026-12-18T19:27:40.825370+00:00 · **Legacy report time:** 2026-12-18T19:28:07.184293+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1497.33 | 94.25 | -0.30% | 2.06x | STRONG 77/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD | 0.10744 | 92.35 | +1.52% | 0.84x | STRONG 71/100 | HIGH 68/100 | Watch |
| 3 | PUMP/USD | 0.002762 | 90.87 | -0.04% | 2.20x | STRONG 75/100 | HIGH 61/100 | Watch |
| 4 | SUI/USD | 0.5872 | 89.28 | -0.44% | 1.07x | MODERATE 55/100 | HIGH 68/100 | Watch |
| 5 | XDG/USD | 0.0475881 | 82.88 | -0.16% | 1.31x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 6 | MON/USD | 0.00865 | 82.51 | +0.58% | 0.59x | MODERATE 61/100 | VERY_HIGH 82/100 | Watch |
| 7 | VVV/USD | 27.506 | 79.36 | -0.05% | 0.16x | WEAK 40/100 | VERY_HIGH 82/100 | Watch |
| 8 | LINK/USD | 7.74811 | 79.07 | -0.27% | 0.80x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 9 | HYPE/USD | 65.27 | 77.38 | -0.46% | 0.45x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 10 | NEAR/USD | 2.3369 | 76.64 | -0.37% | 0.18x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 11 | SOL/USD | 57.7 | 74.92 | -0.55% | 1.27x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 12 | VIRTUAL/USD | 0.2921 | 70.09 | -0.03% | 0.92x | WEAK 35/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
