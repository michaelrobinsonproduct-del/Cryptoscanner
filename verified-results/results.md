# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T05:49:33.397723+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52689062518
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 41a5221cce4ade081b51548b649f6e4480019905 (atomic ledger/results publication)
**Ledger generation:** 5902 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 934.17 | 114.017 | 96.418 | +8.02% | +1.43% | 2.04x | 7.2 | 2026-12-30T05:49:24.923569+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.04352 | 102.841 | 86.578 | +6.64% | +0.25% | 4.99x | 11.5 | 2026-12-30T05:49:24.923569+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | STRK/USD | 0.06522 | 98.147 | 82.332 | +11.15% | +2.67% | 1.25x | 21.5 | 2026-12-30T05:49:24.923569+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | PENGU/USD | 0.003507 | 93.689 | 87.881 | +7.02% | +0.75% | 1.21x | 5.7 | 2026-12-30T05:49:24.923569+00:00 | Not calibrated | STRONG 82/100 | HIGH 62/100 | Watch | WATCH |
| 5 | CC/USD | 0.09461 | 83.276 | 89.277 | +5.62% | -0.52% | 0.66x | 6.3 | 2026-12-30T05:49:24.923569+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | SOL/USD | 60.09 | 79.075 | 63.493 | +1.33% | +0.12% | 2.97x | 1.7 | 2026-12-30T05:49:24.923569+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XBT/USD | 48572.6 | 77.702 | 63.001 | +1.14% | -0.06% | 2.58x | 0.0 | 2026-12-30T05:49:24.923569+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5586 | 77.321 | 60.259 | +1.86% | +0.41% | 3.16x | 1.8 | 2026-12-30T05:49:24.923569+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | ETH/USD | 1570.61 | 75.009 | 70.652 | +2.24% | -0.17% | 1.52x | 0.1 | 2026-12-30T05:49:24.923569+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 10 | HYPE/USD | 65.86 | 72.894 | 65.911 | +1.67% | +0.02% | 1.69x | 1.5 | 2026-12-30T05:49:24.923569+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XRP/USD | 0.75625 | 69.730 | 60.993 | +0.88% | -0.19% | 1.97x | 0.4 | 2026-12-30T05:49:24.923569+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5303 | 64.071 | 49.541 | +2.32% | -0.09% | 3.95x | 1.9 | 2026-12-30T05:49:24.923569+00:00 | Not calibrated | MODERATE 62/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 96.418 | 934.17 | +1.43% | 2.04x |
| 2 | CC/USD | 89.277 | 0.09461 | -0.52% | 0.66x |
| 3 | PENGU/USD | 87.881 | 0.003507 | +0.75% | 1.21x |
| 4 | NIGHT/USD | 86.578 | 0.04352 | +0.25% | 4.99x |
| 5 | STRK/USD | 82.332 | 0.06522 | +2.67% | 1.25x |
| 6 | ETH/USD | 70.652 | 1570.61 | -0.17% | 1.52x |
| 7 | HYPE/USD | 65.911 | 65.86 | +0.02% | 1.69x |
| 8 | SOL/USD | 63.493 | 60.09 | +0.12% | 2.97x |
| 9 | XBT/USD | 63.001 | 48572.6 | -0.06% | 2.58x |
| 10 | XRP/USD | 60.993 | 0.75625 | -0.19% | 1.97x |
| 11 | SUI/USD | 60.259 | 0.5586 | +0.41% | 3.16x |
| 12 | DOT/USD | 49.541 | 0.5303 | -0.09% | 3.95x |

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

- Persisted scans: 5902; predictions: 56854; observations: 3564284.
- Matured sampled outcomes across 1/6/24/48h: 173282; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1163 (sampled only; not a success-rate estimate).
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

**Writer:** 52689062518 · **Generation:** 5902 · **Legacy run:** 52689062518
**Main quote time:** 2026-12-30T05:49:33.397723+00:00 · **Legacy report time:** 2026-12-30T05:50:18.346001+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 934.17 | 114.02 | +1.43% | 2.04x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD | 0.04352 | 102.84 | +0.25% | 4.99x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | STRK/USD | 0.06522 | 98.15 | +2.67% | 1.25x | STRONG 74/100 | VERY_HIGH 74/100 | Watch |
| 4 | PENGU/USD | 0.003507 | 93.69 | +0.75% | 1.21x | STRONG 82/100 | HIGH 62/100 | Watch |
| 5 | CC/USD | 0.09461 | 83.28 | -0.52% | 0.66x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 6 | SOL/USD | 60.09 | 79.08 | +0.12% | 2.97x | STRONG 85/100 | HIGH 55/100 | Watch |
| 7 | XBT/USD | 48572.6 | 77.70 | -0.06% | 2.58x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 8 | SUI/USD | 0.5586 | 77.32 | +0.41% | 3.16x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 9 | ETH/USD | 1570.61 | 75.01 | -0.17% | 1.52x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 10 | HYPE/USD | 65.86 | 72.89 | +0.02% | 1.69x | STRONG 71/100 | HIGH 55/100 | Watch |
| 11 | XRP/USD | 0.75625 | 69.73 | -0.19% | 1.97x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 12 | DOT/USD | 0.5303 | 64.07 | -0.09% | 3.95x | MODERATE 62/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.003518 | 77.49 | +0.43% | 6.36x | 6001 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 2 | INJ/USD | 5.093 | 76.87 | +0.06% | 2.75x | 3428 | STRONG 83/100 | HIGH 60/100 | Watch |
| 3 | DASH/USD | 30.72 | 74.53 | +2.01% | 1.67x | 1783 | STRONG 77/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
