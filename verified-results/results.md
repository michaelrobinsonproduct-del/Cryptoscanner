# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T05:59:11.258432+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48483126572
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 72826a7e0e0bab0bc176db0dc1aa0c0aba329c7d (atomic ledger/results publication)
**Ledger generation:** 3639 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.377 | 76.933 | 61.985 | +2.10% | +0.26% | 2.36x | 7.5 | 2026-12-10T05:59:03.581044+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TRUST/USD | 0.08117 | 71.940 | 68.061 | +5.55% | +2.46% | 0.16x | 27.1 | 2026-12-10T05:59:03.581044+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | DOT/USD | 0.5423 | 62.496 | 48.231 | +0.71% | -0.15% | 9.17x | 3.7 | 2026-12-10T05:59:03.581044+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XMR/USD | 359.4 | 56.066 | 55.337 | +0.60% | +0.68% | 0.73x | 7.8 | 2026-12-10T05:59:03.581044+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TAO/USD | 151.5206 | 49.566 | 58.450 | +0.93% | -0.22% | 0.22x | 6.1 | 2026-12-10T05:59:03.581044+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | TIA/USD | 0.249 | 43.167 | 30.241 | +0.40% | -0.28% | 2.43x | 8.0 | 2026-12-10T05:59:03.581044+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | SUSHI/USD | 0.1306 | 40.511 | 47.425 | +3.98% | -0.46% | 0.54x | 23.0 | 2026-12-10T05:59:03.581044+00:00 | Not calibrated | WEAK 15/100 | EXTREME 100/100 | Do nothing | WATCH |
| 8 | FET/USD | 0.0877 | 38.295 | 40.970 | +0.92% | -1.02% | 1.24x | 22.8 | 2026-12-10T05:59:03.581044+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 9 | TRUMP/USD | 0.7747 | 37.325 | 37.827 | +1.07% | +0.44% | 0.73x | 7.7 | 2026-12-10T05:59:03.581044+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | ZAMA/USD | 0.04142 | 32.045 | 39.188 | +1.89% | -1.00% | 0.79x | 9.7 | 2026-12-10T05:59:03.581044+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 11 | RENDER/USD | 1.131 | 26.515 | 30.643 | +0.35% | -0.27% | 0.72x | 17.7 | 2026-12-10T05:59:03.581044+00:00 | Not calibrated | WEAK 13/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 68.061 | 0.08117 | +2.46% | 0.16x |
| 2 | VVV/USD | 61.985 | 25.377 | +0.26% | 2.36x |
| 3 | TAO/USD | 58.450 | 151.5206 | -0.22% | 0.22x |
| 4 | XMR/USD | 55.337 | 359.4 | +0.68% | 0.73x |
| 5 | DOT/USD | 48.231 | 0.5423 | -0.15% | 9.17x |
| 6 | SUSHI/USD | 47.425 | 0.1306 | -0.46% | 0.54x |
| 7 | FET/USD | 40.970 | 0.0877 | -1.02% | 1.24x |
| 8 | ZAMA/USD | 39.188 | 0.04142 | -1.00% | 0.79x |
| 9 | TRUMP/USD | 37.827 | 0.7747 | +0.44% | 0.73x |
| 10 | RENDER/USD | 30.643 | 1.131 | -0.27% | 0.72x |
| 11 | TIA/USD | 30.241 | 0.249 | -0.28% | 2.43x |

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

- Persisted scans: 3639; predictions: 34227; observations: 2204688.
- Matured sampled outcomes across 1/6/24/48h: 96382; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 48483126572 · **Generation:** 3639 · **Legacy run:** 48483126572
**Main quote time:** 2026-12-10T05:59:11.258432+00:00 · **Legacy report time:** 2026-12-10T05:59:41.996018+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 25.377 | 76.93 | +0.26% | 2.36x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TRUST/USD | 0.08117 | 71.94 | +2.46% | 0.16x | MODERATE 56/100 | VERY_HIGH 82/100 | Watch |
| 3 | DOT/USD | 0.5423 | 62.50 | -0.15% | 9.17x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 4 | XMR/USD | 359.4 | 56.07 | +0.68% | 0.73x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 5 | TAO/USD | 151.5206 | 49.57 | -0.22% | 0.22x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | TIA/USD | 0.249 | 43.17 | -0.28% | 2.43x | MODERATE 52/100 | VERY_HIGH 73/100 | Watch |
| 7 | SUSHI/USD | 0.1306 | 40.51 | -0.46% | 0.54x | WEAK 15/100 | EXTREME 100/100 | Do nothing |
| 8 | FET/USD | 0.0877 | 38.30 | -1.02% | 1.24x | WEAK 19/100 | VERY_HIGH 84/100 | Do nothing |
| 9 | TRUMP/USD | 0.7747 | 37.32 | +0.44% | 0.73x | MODERATE 49/100 | VERY_HIGH 75/100 | Watch |
| 10 | ZAMA/USD | 0.04142 | 32.05 | -1.00% | 0.79x | WEAK 21/100 | VERY_HIGH 84/100 | Do nothing |
| 11 | RENDER/USD | 1.131 | 26.51 | -0.27% | 0.72x | WEAK 13/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 25.377 | 66.08 | +0.26% | 2.36x | 10886 | STRONG 98/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
