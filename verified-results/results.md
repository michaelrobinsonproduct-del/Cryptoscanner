# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T13:39:58.819077+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48557805189
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8fdb06a52713fd2b50992fcfa182c72e1fc0d0ca (atomic ledger/results publication)
**Ledger generation:** 3683 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 583; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.614 | 102.615 | 94.557 | +7.08% | -0.32% | 1.97x | 10.9 | 2026-12-10T13:39:51.729951+00:00 | Not calibrated | MODERATE 65/100 | HIGH 67/100 | Watch | WATCH |
| 2 | CAP/USD | 0.099448 | 91.274 | 76.503 | +6.78% | +2.14% | 1.41x | 24.8 | 2026-12-10T13:39:51.729951+00:00 | Not calibrated | STRONG 81/100 | HIGH 67/100 | Watch | WATCH |
| 3 | FET/USD | 0.0935 | 81.813 | 78.379 | +7.59% | +0.87% | 0.91x | 21.4 | 2026-12-10T13:39:51.729951+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | TAO/USD | 150.7229 | 65.213 | 52.370 | +0.40% | -0.02% | 2.29x | 10.8 | 2026-12-10T13:39:51.729951+00:00 | Not calibrated | MODERATE 58/100 | HIGH 67/100 | Watch | WATCH |
| 5 | AAVE/USD | 94.41 | 64.992 | 61.848 | +1.89% | -0.80% | 1.72x | 5.3 | 2026-12-10T13:39:51.729951+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 6 | DOT/USD | 0.5421 | 62.616 | 47.912 | +0.67% | +0.22% | 2.36x | 3.7 | 2026-12-10T13:39:51.729951+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 7 | TIA/USD | 0.2519 | 49.730 | 38.301 | +1.57% | -0.71% | 14.05x | 7.9 | 2026-12-10T13:39:51.729951+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | ZAMA/USD | 0.04221 | 46.278 | 51.786 | +3.84% | +0.70% | 0.10x | 11.9 | 2026-12-10T13:39:51.729951+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | APE/USD | 0.0504 | 41.339 | 45.969 | +3.62% | -0.20% | 0.64x | 21.8 | 2026-12-10T13:39:51.729951+00:00 | Not calibrated | WEAK 16/100 | EXTREME 100/100 | Do nothing | WATCH |
| 10 | DGAI/USD | 0.76868 | 35.645 | 35.965 | +0.54% | -0.19% | 1.06x | 24.1 | 2026-12-10T13:39:51.729951+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | MORPHO/USD | 1.30022 | 33.106 | 35.582 | +1.37% | -0.28% | 0.89x | 12.0 | 2026-12-10T13:39:51.729951+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 12 | SENT/USD | 0.02392 | 20.593 | 28.974 | +0.31% | +0.05% | 0.14x | 7.9 | 2026-12-10T13:39:51.729951+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.557 | 26.614 | -0.32% | 1.97x |
| 2 | FET/USD | 78.379 | 0.0935 | +0.87% | 0.91x |
| 3 | CAP/USD | 76.503 | 0.099448 | +2.14% | 1.41x |
| 4 | AAVE/USD | 61.848 | 94.41 | -0.80% | 1.72x |
| 5 | TAO/USD | 52.370 | 150.7229 | -0.02% | 2.29x |
| 6 | ZAMA/USD | 51.786 | 0.04221 | +0.70% | 0.10x |
| 7 | DOT/USD | 47.912 | 0.5421 | +0.22% | 2.36x |
| 8 | APE/USD | 45.969 | 0.0504 | -0.20% | 0.64x |
| 9 | TIA/USD | 38.301 | 0.2519 | -0.71% | 14.05x |
| 10 | DGAI/USD | 35.965 | 0.76868 | -0.19% | 1.06x |
| 11 | MORPHO/USD | 35.582 | 1.30022 | -0.28% | 0.89x |
| 12 | SENT/USD | 28.974 | 0.02392 | +0.05% | 0.14x |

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

- Persisted scans: 3683; predictions: 34582; observations: 2230727.
- Matured sampled outcomes across 1/6/24/48h: 97529; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48557805189 · **Generation:** 3683 · **Legacy run:** 48557805189
**Main quote time:** 2026-12-10T13:39:58.819077+00:00 · **Legacy report time:** 2026-12-10T13:40:46.444818+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 26.614 | 102.61 | -0.32% | 1.97x | MODERATE 65/100 | HIGH 67/100 | Watch |
| 2 | CAP/USD | 0.099448 | 91.27 | +2.14% | 1.41x | STRONG 81/100 | HIGH 67/100 | Watch |
| 3 | FET/USD | 0.0935 | 81.81 | +0.87% | 0.91x | MODERATE 61/100 | VERY_HIGH 74/100 | Watch |
| 4 | TAO/USD | 150.7229 | 65.21 | -0.02% | 2.29x | MODERATE 58/100 | HIGH 67/100 | Watch |
| 5 | AAVE/USD | 94.41 | 64.99 | -0.80% | 1.72x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 6 | DOT/USD ⭐ | 0.5421 | 62.62 | +0.22% | 2.36x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 7 | TIA/USD ⭐ | 0.2519 | 49.73 | -0.71% | 14.05x | MODERATE 65/100 | VERY_HIGH 73/100 | Watch |
| 8 | ZAMA/USD | 0.04221 | 46.28 | +0.70% | 0.10x | MODERATE 48/100 | EXTREME 88/100 | Do nothing |
| 9 | APE/USD | 0.0504 | 41.34 | -0.20% | 0.64x | WEAK 16/100 | EXTREME 100/100 | Do nothing |
| 10 | DGAI/USD | 0.76868 | 35.64 | -0.19% | 1.06x | WEAK 18/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | MORPHO/USD | 1.30022 | 33.11 | -0.28% | 0.89x | WEAK 17/100 | VERY_HIGH 79/100 | Do nothing |
| 12 | SENT/USD | 0.02392 | 20.59 | +0.05% | 0.14x | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TIA/USD ⭐ | 0.2524 | 57.64 | +0.36% | 20.47x | 2334 | STRONG 94/100 | HIGH 67/100 | Consider small entry |
| 2 | DOT/USD ⭐ | 0.5424 | 56.46 | +0.52% | 2.88x | 9700 | STRONG 93/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** DOT/USD, TIA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
