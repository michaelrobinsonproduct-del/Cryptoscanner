# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T11:35:45.723423+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48773550658
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6c2a2a4f77baaa3d2b2537933b5007b85f86b967 (atomic ledger/results publication)
**Ledger generation:** 3788 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GRASS/USD | 0.3169 | 87.629 | 61.317 | +4.28% | +2.26% | 5.04x | 15.8 | 2026-12-11T11:35:36.574539+00:00 | Not calibrated | STRONG 94/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | FIGHT/USD | 0.03452 | 79.427 | 62.085 | +10.15% | +0.47% | 2.79x | 35.0 | 2026-12-11T11:35:36.574539+00:00 | Not calibrated | STRONG 85/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | SUI/USD | 0.5777 | 77.219 | 63.342 | +1.32% | -0.22% | 8.37x | 1.7 | 2026-12-11T11:35:36.574539+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ETH/USD | 1458.34 | 72.208 | 59.847 | +0.70% | -0.53% | 3.67x | 0.1 | 2026-12-11T11:35:36.574539+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SENT/USD | 0.024675 | 67.174 | 71.047 | +6.31% | +0.27% | 0.48x | 8.5 | 2026-12-11T11:35:36.574539+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | LTC/USD | 36.86 | 64.867 | 68.412 | +2.30% | -0.46% | 0.88x | 5.4 | 2026-12-11T11:35:36.574539+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0473367 | 61.751 | 56.121 | +0.94% | -0.23% | 1.68x | 1.2 | 2026-12-11T11:35:36.574539+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XLM/USD | 0.120604 | 61.563 | 71.751 | +2.82% | -0.19% | 0.08x | 3.6 | 2026-12-11T11:35:36.574539+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XAUT/USD | 3712.8 | 60.156 | 45.587 | +1.52% | -0.09% | 68.34x | 0.5 | 2026-12-11T11:35:36.574539+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 10 | CAP/USD | 0.104548 | 59.276 | 66.282 | +4.23% | -0.85% | 0.73x | 6.1 | 2026-12-11T11:35:36.574539+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | GBP/USD | 1.29561 | 58.856 | 57.622 | +0.40% | -0.01% | 1.13x | 0.4 | 2026-12-11T11:35:36.574539+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 12 | AVAX/USD | 5.635 | 56.845 | 43.741 | +0.93% | -0.25% | 2.43x | 3.5 | 2026-12-11T11:35:36.574539+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XLM/USD | 71.751 | 0.120604 | -0.19% | 0.08x |
| 2 | SENT/USD | 71.047 | 0.024675 | +0.27% | 0.48x |
| 3 | LTC/USD | 68.412 | 36.86 | -0.46% | 0.88x |
| 4 | CAP/USD | 66.282 | 0.104548 | -0.85% | 0.73x |
| 5 | SUI/USD | 63.342 | 0.5777 | -0.22% | 8.37x |
| 6 | FIGHT/USD | 62.085 | 0.03452 | +0.47% | 2.79x |
| 7 | GRASS/USD | 61.317 | 0.3169 | +2.26% | 5.04x |
| 8 | ETH/USD | 59.847 | 1458.34 | -0.53% | 3.67x |
| 9 | GBP/USD | 57.622 | 1.29561 | -0.01% | 1.13x |
| 10 | XDG/USD | 56.121 | 0.0473367 | -0.23% | 1.68x |
| 11 | XAUT/USD | 45.587 | 3712.8 | -0.09% | 68.34x |
| 12 | AVAX/USD | 43.741 | 5.635 | -0.25% | 2.43x |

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

- Persisted scans: 3788; predictions: 35707; observations: 2292991.
- Matured sampled outcomes across 1/6/24/48h: 101972; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 701 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48773550658 · **Generation:** 3788 · **Legacy run:** 48773550658
**Main quote time:** 2026-12-11T11:35:45.723423+00:00 · **Legacy report time:** 2026-12-11T11:36:36.569003+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3169 | 87.63 | +2.26% | 5.04x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | FIGHT/USD ⭐ | 0.03452 | 79.43 | +0.47% | 2.79x | STRONG 95/100 | VERY_HIGH 72/100 | Watch |
| 3 | SUI/USD | 0.5777 | 77.22 | -0.22% | 8.37x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD | 1458.34 | 72.21 | -0.53% | 3.67x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | SENT/USD | 0.024675 | 67.17 | +0.27% | 0.48x | MODERATE 64/100 | VERY_HIGH 82/100 | Watch |
| 6 | LTC/USD | 36.86 | 64.87 | -0.46% | 0.88x | WEAK 37/100 | HIGH 68/100 | Watch |
| 7 | XDG/USD | 0.0473367 | 61.75 | -0.23% | 1.68x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 8 | XLM/USD | 0.120604 | 61.56 | -0.19% | 0.08x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | XAUT/USD | 3712.8 | 60.16 | -0.09% | 68.34x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 10 | CAP/USD | 0.104548 | 59.28 | -0.85% | 0.73x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 11 | GBP/USD | 1.29561 | 58.86 | -0.01% | 1.13x | WEAK 39/100 | HIGH 68/100 | Watch |
| 12 | AVAX/USD | 5.635 | 56.84 | -0.25% | 2.43x | MODERATE 58/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3169 | 90.35 | +2.26% | 5.04x | 2966 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | TRUST/USD | 0.08541 | 82.62 | +0.51% | 2.67x | 4401 | STRONG 91/100 | HIGH 61/100 | Consider small entry |
| 3 | FIGHT/USD ⭐ | 0.03452 | 81.31 | +0.47% | 2.79x | 3794 | STRONG 91/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** GRASS/USD, FIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
