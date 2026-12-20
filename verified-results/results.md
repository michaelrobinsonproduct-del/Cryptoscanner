# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T18:10:08.652043+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50660093787
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 91d2a9d3ed8c305223d8b02695f62cb6bce396d1 (atomic ledger/results publication)
**Ledger generation:** 4805 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 30.68 | 96.673 | 92.644 | +7.37% | +1.15% | 0.83x | 14.7 | 2026-12-20T18:10:02.655205+00:00 | Not calibrated | STRONG 73/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.11319 | 93.629 | 85.227 | +8.34% | +0.65% | 1.52x | 9.7 | 2026-12-20T18:10:02.655205+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PROS/USD | 0.6571 | 88.768 | 69.083 | +9.44% | +0.94% | 2.79x | 16.8 | 2026-12-20T18:10:02.655205+00:00 | Not calibrated | STRONG 94/100 | HIGH 66/100 | Consider small entry | WATCH |
| 4 | PIEVERSE/USD | 3.9896 | 79.958 | 73.344 | +10.96% | -1.21% | 2.27x | 11.3 | 2026-12-20T18:10:02.655205+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | NIGHT/USD | 0.04116 | 75.088 | 79.904 | +5.51% | +0.00% | 0.52x | 2.4 | 2026-12-20T18:10:02.655205+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.4962 | 37.985 | 38.112 | +2.30% | +0.18% | 0.90x | 25.4 | 2026-12-20T18:10:02.655205+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 7 | MORPHO/USD | 1.75023 | 36.494 | 42.101 | +2.02% | +0.09% | 0.40x | 7.8 | 2026-12-20T18:10:02.655205+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | PONS/USD | 0.1561 | 27.199 | 36.168 | +1.50% | -1.14% | 0.67x | 12.8 | 2026-12-20T18:10:02.655205+00:00 | Not calibrated | WEAK 14/100 | EXTREME 91/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 92.644 | 30.68 | +1.15% | 0.83x |
| 2 | ALGO/USD | 85.227 | 0.11319 | +0.65% | 1.52x |
| 3 | NIGHT/USD | 79.904 | 0.04116 | +0.00% | 0.52x |
| 4 | PIEVERSE/USD | 73.344 | 3.9896 | -1.21% | 2.27x |
| 5 | PROS/USD | 69.083 | 0.6571 | +0.94% | 2.79x |
| 6 | MORPHO/USD | 42.101 | 1.75023 | +0.09% | 0.40x |
| 7 | PEARL/USD | 38.112 | 1.4962 | +0.18% | 0.90x |
| 8 | PONS/USD | 36.168 | 0.1561 | -1.14% | 0.67x |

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

- Persisted scans: 4805; predictions: 47262; observations: 2903361.
- Matured sampled outcomes across 1/6/24/48h: 139577; gap abstentions: 45942. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50660093787 · **Generation:** 4805 · **Legacy run:** 50660093787
**Main quote time:** 2026-12-20T18:10:08.652043+00:00 · **Legacy report time:** 2026-12-20T18:10:41.559408+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 30.68 | 96.67 | +1.15% | 0.83x | STRONG 73/100 | HIGH 68/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.11319 | 93.63 | +0.65% | 1.52x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PROS/USD ⭐ | 0.6571 | 88.77 | +0.94% | 2.79x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 4 | PIEVERSE/USD | 3.9896 | 79.96 | -1.21% | 2.27x | MODERATE 65/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | NIGHT/USD | 0.04116 | 75.09 | +0.00% | 0.52x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 6 | PEARL/USD | 1.4962 | 37.99 | +0.18% | 0.90x | WEAK 29/100 | VERY_HIGH 79/100 | Do nothing |
| 7 | MORPHO/USD | 1.75023 | 36.49 | +0.09% | 0.40x | WEAK 38/100 | VERY_HIGH 75/100 | Watch |
| 8 | PONS/USD | 0.1561 | 27.20 | -1.14% | 0.67x | WEAK 14/100 | EXTREME 91/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11319 | 83.06 | +0.65% | 1.52x | 7863 | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 2 | PROS/USD ⭐ | 0.6573 | 81.45 | +0.94% | 2.79x | 5731 | STRONG 96/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** ALGO/USD, PROS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
