# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T22:35:29.416585+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49921218902
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 48d059b1dd7b0385b4aff272a47f57ab3753b19a (atomic ledger/results publication)
**Ledger generation:** 4429 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 643.67 | 105.457 | 81.450 | +4.32% | +1.80% | 3.44x | 7.6 | 2026-12-16T22:35:23.282399+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 149.4282 | 94.811 | 79.320 | +3.47% | +0.34% | 2.38x | 0.0 | 2026-12-16T22:35:23.282399+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 24.681 | 93.959 | 88.701 | +7.22% | -0.21% | 1.63x | 10.6 | 2026-12-16T22:35:23.282399+00:00 | Not calibrated | MODERATE 62/100 | HIGH 67/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1008 | 81.682 | 72.003 | +4.56% | +0.50% | 1.72x | 10.0 | 2026-12-16T22:35:23.282399+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | FARTCOIN/USD | 0.06396 | 78.850 | 74.908 | +9.97% | +0.84% | 0.98x | 15.6 | 2026-12-16T22:35:23.282399+00:00 | Not calibrated | MODERATE 64/100 | HIGH 68/100 | Watch | WATCH |
| 6 | RIVER/USD | 0.8745 | 72.951 | 64.225 | +5.87% | +2.51% | 0.62x | 18.5 | 2026-12-16T22:35:23.282399+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.589e-06 | 71.007 | 66.988 | +3.82% | +0.20% | 1.30x | 8.4 | 2026-12-16T22:35:23.282399+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 8 | HYPE/USD | 62.84 | 60.553 | 63.346 | +1.31% | +0.45% | 0.50x | 1.6 | 2026-12-16T22:35:23.282399+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | AVAX/USD | 5.654 | 52.923 | 58.720 | +2.99% | -0.32% | 0.58x | 5.3 | 2026-12-16T22:35:23.282399+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.281008 | 43.305 | 45.788 | +0.81% | +0.04% | 0.73x | 2.8 | 2026-12-16T22:35:23.282399+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | PEARL/USD | 1.6103 | 37.331 | 32.021 | +0.35% | +0.01% | 1.53x | 16.2 | 2026-12-16T22:35:23.282399+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ADA/USD | 0.119808 | 35.807 | 42.184 | +0.30% | +0.08% | 0.32x | 6.7 | 2026-12-16T22:35:23.282399+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 88.701 | 24.681 | -0.21% | 1.63x |
| 2 | ZEC/USD | 81.450 | 643.67 | +1.80% | 3.44x |
| 3 | TAO/USD | 79.320 | 149.4282 | +0.34% | 2.38x |
| 4 | FARTCOIN/USD | 74.908 | 0.06396 | +0.84% | 0.98x |
| 5 | ENA/USD | 72.003 | 0.1008 | +0.50% | 1.72x |
| 6 | PEPE/USD | 66.988 | 3.589e-06 | +0.20% | 1.30x |
| 7 | RIVER/USD | 64.225 | 0.8745 | +2.51% | 0.62x |
| 8 | HYPE/USD | 63.346 | 62.84 | +0.45% | 0.50x |
| 9 | AVAX/USD | 58.720 | 5.654 | -0.32% | 0.58x |
| 10 | TRX/USD | 45.788 | 0.281008 | +0.04% | 0.73x |
| 11 | ADA/USD | 42.184 | 0.119808 | +0.08% | 0.32x |
| 12 | PEARL/USD | 32.021 | 1.6103 | +0.01% | 1.53x |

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

- Persisted scans: 4429; predictions: 43029; observations: 2677482.
- Matured sampled outcomes across 1/6/24/48h: 126691; gap abstentions: 40421. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49921218902 · **Generation:** 4429 · **Legacy run:** 49921218902
**Main quote time:** 2026-12-16T22:35:29.416585+00:00 · **Legacy report time:** 2026-12-16T22:36:07.404168+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 643.67 | 105.46 | +1.80% | 3.44x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 149.4282 | 94.81 | +0.34% | 2.38x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD | 24.681 | 93.96 | -0.21% | 1.63x | MODERATE 62/100 | HIGH 67/100 | Watch |
| 4 | ENA/USD ⭐ | 0.1008 | 81.68 | +0.50% | 1.72x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 5 | FARTCOIN/USD | 0.06396 | 78.85 | +0.84% | 0.98x | MODERATE 64/100 | HIGH 68/100 | Watch |
| 6 | RIVER/USD | 0.8745 | 72.95 | +2.51% | 0.62x | MODERATE 61/100 | VERY_HIGH 81/100 | Watch |
| 7 | PEPE/USD ⭐ | 3.589e-06 | 71.01 | +0.20% | 1.30x | STRONG 81/100 | HIGH 55/100 | Watch |
| 8 | HYPE/USD | 62.84 | 60.55 | +0.45% | 0.50x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 9 | AVAX/USD | 5.654 | 52.92 | -0.32% | 0.58x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TRX/USD | 0.281008 | 43.31 | +0.04% | 0.73x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 11 | PEARL/USD | 1.6103 | 37.33 | +0.01% | 1.53x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 12 | ADA/USD | 0.119808 | 35.81 | +0.08% | 0.32x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 149.408 | 100.00 | +0.34% | 2.38x | 8133 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 642.53 | 98.40 | +1.80% | 3.44x | 26803 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | ENA/USD ⭐ | 0.1006 | 83.37 | +0.50% | 1.72x | 5209 | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 4 | PEPE/USD ⭐ | 3.59e-06 | 82.49 | +0.20% | 1.30x | 4681 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, TAO/USD, ENA/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
