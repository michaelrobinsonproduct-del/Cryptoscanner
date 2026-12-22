# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T03:34:42.463414+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50963538309
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 76d32c2e876bcb782d2dc81e2c86bc276a62b911 (atomic ledger/results publication)
**Ledger generation:** 4964 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.15441 | 93.334 | 81.715 | +4.56% | +0.79% | 1.77x | 10.4 | 2026-12-22T03:34:33.912872+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 30.005 | 70.477 | 72.575 | +3.08% | -0.11% | 0.85x | 8.0 | 2026-12-22T03:34:33.912872+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XBT/USD | 45595.9 | 67.259 | 64.293 | +1.33% | -0.12% | 1.36x | 0.0 | 2026-12-22T03:34:33.912872+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 4 | BCH/USD | 183.31 | 63.780 | 62.153 | +3.89% | +0.13% | 1.10x | 4.4 | 2026-12-22T03:34:33.912872+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ETH/USD | 1504.5 | 58.186 | 63.791 | +1.26% | -0.35% | 0.61x | 0.1 | 2026-12-22T03:34:33.912872+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | XDG/USD | 0.0479627 | 58.027 | 44.322 | +0.56% | -0.26% | 2.53x | 0.7 | 2026-12-22T03:34:33.912872+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ZEC/USD | 619.86 | 54.637 | 65.588 | +1.74% | -0.76% | 0.28x | 3.2 | 2026-12-22T03:34:33.912872+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | SUI/USD | 0.5613 | 51.374 | 55.845 | +0.38% | -0.23% | 0.67x | 3.6 | 2026-12-22T03:34:33.912872+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | LTC/USD | 41.88 | 51.319 | 55.175 | +0.53% | -0.14% | 0.69x | 2.4 | 2026-12-22T03:34:33.912872+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ALGO/USD | 0.09753 | 48.541 | 57.132 | +1.18% | -0.07% | 0.18x | 12.3 | 2026-12-22T03:34:33.912872+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | XLM/USD | 0.11179 | 47.554 | 48.781 | +0.35% | -0.26% | 1.01x | 3.3 | 2026-12-22T03:34:33.912872+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | BNB/USD | 445.81 | 40.167 | 42.165 | +1.09% | -0.40% | 1.00x | 2.2 | 2026-12-22T03:34:33.912872+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 81.715 | 0.15441 | +0.79% | 1.77x |
| 2 | VVV/USD | 72.575 | 30.005 | -0.11% | 0.85x |
| 3 | ZEC/USD | 65.588 | 619.86 | -0.76% | 0.28x |
| 4 | XBT/USD | 64.293 | 45595.9 | -0.12% | 1.36x |
| 5 | ETH/USD | 63.791 | 1504.5 | -0.35% | 0.61x |
| 6 | BCH/USD | 62.153 | 183.31 | +0.13% | 1.10x |
| 7 | ALGO/USD | 57.132 | 0.09753 | -0.07% | 0.18x |
| 8 | SUI/USD | 55.845 | 0.5613 | -0.23% | 0.67x |
| 9 | LTC/USD | 55.175 | 41.88 | -0.14% | 0.69x |
| 10 | XLM/USD | 48.781 | 0.11179 | -0.26% | 1.01x |
| 11 | XDG/USD | 44.322 | 0.0479627 | -0.26% | 2.53x |
| 12 | BNB/USD | 42.165 | 445.81 | -0.40% | 1.00x |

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

- Persisted scans: 4964; predictions: 48283; observations: 2999372.
- Matured sampled outcomes across 1/6/24/48h: 141861; gap abstentions: 48592. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 995 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50963538309 · **Generation:** 4964 · **Legacy run:** 50963538309
**Main quote time:** 2026-12-22T03:34:42.463414+00:00 · **Legacy report time:** 2026-12-22T03:35:29.552247+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.15441 | 93.33 | +0.79% | 1.77x | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 2 | VVV/USD | 30.005 | 70.48 | -0.11% | 0.85x | WEAK 40/100 | HIGH 68/100 | Watch |
| 3 | XBT/USD | 45595.9 | 67.26 | -0.12% | 1.36x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 4 | BCH/USD | 183.31 | 63.78 | +0.13% | 1.10x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 5 | ETH/USD | 1504.5 | 58.19 | -0.35% | 0.61x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | XDG/USD | 0.0479627 | 58.03 | -0.26% | 2.53x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 7 | ZEC/USD | 619.86 | 54.64 | -0.76% | 0.28x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | SUI/USD | 0.5613 | 51.37 | -0.23% | 0.67x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | LTC/USD | 41.88 | 51.32 | -0.14% | 0.69x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ALGO/USD | 0.09753 | 48.54 | -0.07% | 0.18x | WEAK 24/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | XLM/USD | 0.11179 | 47.55 | -0.26% | 1.01x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 12 | BNB/USD | 445.81 | 40.17 | -0.40% | 1.00x | WEAK 30/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.15448 | 90.85 | +0.61% | 2.00x | 27285 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | FET/USD | 0.0817 | 68.72 | +0.74% | 1.10x | 4238 | MODERATE 54/100 | VERY_HIGH 79/100 | Watch |
| 3 | DCR/USD | 7.467 | 62.69 | +0.12% | 2.91x | 3533 | STRONG 76/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ONDO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
