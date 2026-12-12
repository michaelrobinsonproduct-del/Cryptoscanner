# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T05:50:48.856059+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48937830695
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 193b2f1de79aefa702780997778b40cf504af136 (atomic ledger/results publication)
**Ledger generation:** 3871 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PONS/USD | 0.1299 | 88.505 | 68.682 | +8.70% | +1.88% | 2.04x | 15.4 | 2026-12-12T05:50:42.636360+00:00 | Not calibrated | STRONG 94/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | XRP/USD | 0.78002 | 73.752 | 60.298 | +0.77% | -0.31% | 3.59x | 0.1 | 2026-12-12T05:50:42.636360+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.691e-06 | 72.055 | 54.878 | +2.56% | +0.44% | 4.62x | 2.7 | 2026-12-12T05:50:42.636360+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ZEC/USD | 738.59 | 62.580 | 75.056 | +3.02% | -0.62% | 0.06x | 2.2 | 2026-12-12T05:50:42.636360+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1007 | 61.246 | 68.593 | +4.57% | -0.40% | 0.46x | 19.9 | 2026-12-12T05:50:42.636360+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | XLM/USD | 0.123849 | 60.473 | 54.041 | +0.39% | -0.02% | 1.65x | 1.6 | 2026-12-12T05:50:42.636360+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SYRUP/USD | 0.07121 | 58.869 | 66.314 | +6.09% | -0.74% | 0.62x | 15.5 | 2026-12-12T05:50:42.636360+00:00 | Not calibrated | WEAK 29/100 | EXTREME 94/100 | Do nothing | WATCH |
| 8 | XBT/USD | 47498.2 | 58.329 | 63.424 | +1.20% | -0.01% | 0.50x | 0.0 | 2026-12-12T05:50:42.636360+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | SOL/USD | 57.79 | 57.685 | 60.244 | +0.87% | -0.43% | 0.96x | 1.7 | 2026-12-12T05:50:42.636360+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | ETH/USD | 1457.71 | 56.732 | 59.271 | +0.61% | -0.02% | 0.76x | 0.1 | 2026-12-12T05:50:42.636360+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | SUI/USD | 0.5846 | 56.361 | 63.119 | +1.28% | -0.27% | 0.46x | 1.7 | 2026-12-12T05:50:42.636360+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | AVAX/USD | 5.896 | 55.139 | 63.332 | +3.80% | -0.19% | 0.27x | 5.1 | 2026-12-12T05:50:42.636360+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 75.056 | 738.59 | -0.62% | 0.06x |
| 2 | PONS/USD | 68.682 | 0.1299 | +1.88% | 2.04x |
| 3 | ENA/USD | 68.593 | 0.1007 | -0.40% | 0.46x |
| 4 | SYRUP/USD | 66.314 | 0.07121 | -0.74% | 0.62x |
| 5 | XBT/USD | 63.424 | 47498.2 | -0.01% | 0.50x |
| 6 | AVAX/USD | 63.332 | 5.896 | -0.19% | 0.27x |
| 7 | SUI/USD | 63.119 | 0.5846 | -0.27% | 0.46x |
| 8 | XRP/USD | 60.298 | 0.78002 | -0.31% | 3.59x |
| 9 | SOL/USD | 60.244 | 57.79 | -0.43% | 0.96x |
| 10 | ETH/USD | 59.271 | 1457.71 | -0.02% | 0.76x |
| 11 | PEPE/USD | 54.878 | 3.691e-06 | +0.44% | 4.62x |
| 12 | XLM/USD | 54.041 | 0.123849 | -0.02% | 1.65x |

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

- Persisted scans: 3871; predictions: 36689; observations: 2342756.
- Matured sampled outcomes across 1/6/24/48h: 105923; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 775 (sampled only; not a success-rate estimate).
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

**Writer:** 48937830695 · **Generation:** 3871 · **Legacy run:** 48937830695
**Main quote time:** 2026-12-12T05:50:48.856059+00:00 · **Legacy report time:** 2026-12-12T05:51:38.811729+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1299 | 88.51 | +1.88% | 2.04x | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 2 | XRP/USD | 0.78002 | 73.75 | -0.31% | 3.59x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | PEPE/USD ⭐ | 3.691e-06 | 72.06 | +0.44% | 4.62x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ZEC/USD | 738.59 | 62.58 | -0.62% | 0.06x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 5 | ENA/USD | 0.1007 | 61.25 | -0.40% | 0.46x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | XLM/USD | 0.123849 | 60.47 | -0.02% | 1.65x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 7 | SYRUP/USD | 0.07121 | 58.87 | -0.74% | 0.62x | WEAK 29/100 | EXTREME 94/100 | Do nothing |
| 8 | XBT/USD | 47498.2 | 58.33 | -0.01% | 0.50x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | SOL/USD | 57.79 | 57.68 | -0.43% | 0.96x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 10 | ETH/USD | 1457.71 | 56.73 | -0.02% | 0.76x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 11 | SUI/USD | 0.5846 | 56.36 | -0.27% | 0.46x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | AVAX/USD | 5.896 | 55.14 | -0.19% | 0.27x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1297 | 80.65 | +1.88% | 2.04x | 4796 | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.699e-06 | 73.84 | +0.44% | 4.62x | 3489 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PONS/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
