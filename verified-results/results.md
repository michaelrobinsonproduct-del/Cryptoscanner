# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T05:53:06.197528+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50984456965
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9faaeed0aec09aede6feb8b5c4a0b07f4ae47d9a (atomic ledger/results publication)
**Ledger generation:** 4977 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.1497 | 67.734 | 58.898 | +1.37% | +0.54% | 1.61x | 11.4 | 2026-12-22T05:52:59.660947+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 2 | GRASS/USD | 0.314 | 63.750 | 70.219 | +6.98% | +0.16% | 0.27x | 12.8 | 2026-12-22T05:52:59.660947+00:00 | Not calibrated | MODERATE 47/100 | EXTREME 88/100 | Do nothing | WATCH |
| 3 | DGAI/USD | 0.72889 | 55.595 | 56.484 | +3.46% | +0.09% | 0.86x | 22.6 | 2026-12-22T05:52:59.660947+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | BCH/USD | 179.97 | 55.008 | 48.127 | +1.99% | +0.35% | 1.51x | 6.7 | 2026-12-22T05:52:59.660947+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 5 | FET/USD | 0.0798 | 44.164 | 29.791 | +1.01% | -0.13% | 8.35x | 25.1 | 2026-12-22T05:52:59.660947+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 6 | CC/USD | 0.08178 | 43.821 | 44.993 | +1.89% | +0.20% | 0.78x | 8.6 | 2026-12-22T05:52:59.660947+00:00 | Not calibrated | WEAK 42/100 | HIGH 67/100 | Watch | WATCH |
| 7 | DCR/USD | 7.418 | 32.534 | 40.323 | +1.62% | -0.24% | 0.34x | 5.4 | 2026-12-22T05:52:59.660947+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 8 | CAP/USD | 0.09586 | 22.761 | 27.407 | +0.37% | +0.05% | 0.51x | 13.5 | 2026-12-22T05:52:59.660947+00:00 | Not calibrated | WEAK 26/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | GEN/USD | 0.03161 | 19.680 | 43.765 | +3.37% | -6.59% | 1.09x | 31.7 | 2026-12-22T05:52:59.660947+00:00 | Not calibrated | WEAK 10/100 | EXTREME 89/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GRASS/USD | 70.219 | 0.314 | +0.16% | 0.27x |
| 2 | ONDO/USD | 58.898 | 0.1497 | +0.54% | 1.61x |
| 3 | DGAI/USD | 56.484 | 0.72889 | +0.09% | 0.86x |
| 4 | BCH/USD | 48.127 | 179.97 | +0.35% | 1.51x |
| 5 | CC/USD | 44.993 | 0.08178 | +0.20% | 0.78x |
| 6 | GEN/USD | 43.765 | 0.03161 | -6.59% | 1.09x |
| 7 | DCR/USD | 40.323 | 7.418 | -0.24% | 0.34x |
| 8 | FET/USD | 29.791 | 0.0798 | -0.13% | 8.35x |
| 9 | CAP/USD | 27.407 | 0.09586 | +0.05% | 0.51x |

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

- Persisted scans: 4977; predictions: 48425; observations: 3007222.
- Matured sampled outcomes across 1/6/24/48h: 142131; gap abstentions: 48637. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 995 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50984456965 · **Generation:** 4977 · **Legacy run:** 50984456965
**Main quote time:** 2026-12-22T05:53:06.197528+00:00 · **Legacy report time:** 2026-12-22T05:53:55.542285+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.1497 | 67.73 | +0.54% | 1.61x | STRONG 84/100 | HIGH 61/100 | Consider small entry |
| 2 | GRASS/USD | 0.314 | 63.75 | +0.16% | 0.27x | MODERATE 47/100 | EXTREME 88/100 | Do nothing |
| 3 | DGAI/USD | 0.72889 | 55.59 | +0.09% | 0.86x | WEAK 38/100 | VERY_HIGH 74/100 | Watch |
| 4 | BCH/USD ⭐ | 179.97 | 55.01 | +0.35% | 1.51x | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 5 | FET/USD | 0.0798 | 44.16 | -0.13% | 8.35x | WEAK 42/100 | VERY_HIGH 78/100 | Watch |
| 6 | CC/USD | 0.08178 | 43.82 | +0.20% | 0.78x | WEAK 42/100 | HIGH 67/100 | Watch |
| 7 | DCR/USD | 7.418 | 32.53 | -0.24% | 0.34x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 8 | CAP/USD | 0.09586 | 22.76 | +0.05% | 0.51x | WEAK 26/100 | EXTREME 88/100 | Do nothing |
| 9 | GEN/USD | 0.03161 | 19.68 | -6.59% | 1.09x | WEAK 10/100 | EXTREME 89/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.1497 | 57.49 | +0.54% | 1.61x | 28771 | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 2 | BCH/USD ⭐ | 179.71 | 54.53 | +0.35% | 1.51x | 2736 | STRONG 82/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ONDO/USD, BCH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
