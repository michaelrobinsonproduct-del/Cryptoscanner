# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T13:14:50.977581+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51340185498
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 488358f668b37727a71b1e3cb3861f87b84a621f (atomic ledger/results publication)
**Ledger generation:** 5155 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00851 | 69.811 | 73.787 | +6.51% | +0.23% | 0.49x | 23.5 | 2026-12-23T13:14:43.720816+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | VVV/USD | 30.283 | 68.282 | 65.299 | +2.44% | +0.37% | 1.11x | 8.3 | 2026-12-23T13:14:43.720816+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ASTER/USD | 0.40706 | 35.326 | 34.177 | +0.88% | +0.19% | 1.02x | 8.8 | 2026-12-23T13:14:43.720816+00:00 | Not calibrated | WEAK 43/100 | HIGH 67/100 | Watch | WATCH |
| 4 | WLFI/USD | 0.00672 | 33.319 | 49.674 | +4.51% | -1.90% | 0.31x | 29.8 | 2026-12-23T13:14:43.720816+00:00 | Not calibrated | WEAK 12/100 | EXTREME 97/100 | Do nothing | WATCH |
| 5 | TRUMP/USD | 0.7672 | 18.599 | 29.296 | +0.91% | -0.53% | 0.20x | 18.3 | 2026-12-23T13:14:43.720816+00:00 | Not calibrated | WEAK 9/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | XTEN/USD | 0.1679 | 5.605 | 23.224 | +0.54% | -1.75% | 0.11x | 23.9 | 2026-12-23T13:14:43.720816+00:00 | Not calibrated | WEAK 0/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 73.787 | 0.00851 | +0.23% | 0.49x |
| 2 | VVV/USD | 65.299 | 30.283 | +0.37% | 1.11x |
| 3 | WLFI/USD | 49.674 | 0.00672 | -1.90% | 0.31x |
| 4 | ASTER/USD | 34.177 | 0.40706 | +0.19% | 1.02x |
| 5 | TRUMP/USD | 29.296 | 0.7672 | -0.53% | 0.20x |
| 6 | XTEN/USD | 23.224 | 0.1679 | -1.75% | 0.11x |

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

- Persisted scans: 5155; predictions: 49888; observations: 3113407.
- Matured sampled outcomes across 1/6/24/48h: 146818; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1055 (sampled only; not a success-rate estimate).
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

**Writer:** 51340185498 · **Generation:** 5155 · **Legacy run:** 51340185498
**Main quote time:** 2026-12-23T13:14:50.977581+00:00 · **Legacy report time:** 2026-12-23T13:15:42.140346+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00851 | 69.81 | +0.23% | 0.49x | MODERATE 55/100 | VERY_HIGH 82/100 | Watch |
| 2 | VVV/USD ⭐ | 30.283 | 68.28 | +0.37% | 1.11x | STRONG 79/100 | HIGH 62/100 | Watch |
| 3 | ASTER/USD | 0.40706 | 35.33 | +0.19% | 1.02x | WEAK 43/100 | HIGH 67/100 | Watch |
| 4 | WLFI/USD | 0.00672 | 33.32 | -1.90% | 0.31x | WEAK 12/100 | EXTREME 97/100 | Do nothing |
| 5 | TRUMP/USD | 0.7672 | 18.60 | -0.53% | 0.20x | WEAK 9/100 | EXTREME 87/100 | Do nothing |
| 6 | XTEN/USD | 0.1679 | 5.61 | -1.75% | 0.11x | WEAK 0/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 30.307 | 74.66 | +0.45% | 2.13x | 8684 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
