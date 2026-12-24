# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T02:30:45.776967+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51491142126
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0e71b18ec89273ea63d3601775db3cb7058c249b (atomic ledger/results publication)
**Ledger generation:** 5224 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 47138.3 | 71.350 | 56.980 | +0.28% | -0.12% | 2.50x | 0.0 | 2026-12-24T02:30:39.960288+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | HYPE/USD | 68.39 | 67.288 | 56.940 | +0.38% | +0.01% | 2.03x | 1.5 | 2026-12-24T02:30:39.960288+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 3 | AVAX/USD | 5.861 | 54.133 | 39.048 | +0.31% | +0.02% | 4.96x | 5.1 | 2026-12-24T02:30:39.960288+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TAO/USD | 169.9435 | 53.660 | 57.241 | +0.70% | -0.22% | 0.75x | 5.3 | 2026-12-24T02:30:39.960288+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | ETH/USD | 1531.58 | 53.639 | 58.195 | +0.46% | -0.17% | 0.63x | 0.1 | 2026-12-24T02:30:39.960288+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | PEPE/USD | 3.896e-06 | 45.539 | 38.901 | +0.28% | +0.03% | 1.65x | 5.1 | 2026-12-24T02:30:39.960288+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |
| 7 | UNI/USD | 4.4201 | 41.943 | 41.852 | +1.42% | +0.23% | 0.90x | 6.8 | 2026-12-24T02:30:39.960288+00:00 | Not calibrated | MODERATE 51/100 | HIGH 67/100 | Watch | WATCH |
| 8 | LINK/USD | 7.78129 | 36.217 | 44.370 | +0.92% | -0.23% | 0.30x | 1.3 | 2026-12-24T02:30:39.960288+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PEARL/USD | 1.4414 | 34.752 | 37.833 | +0.64% | -0.20% | 0.79x | 5.6 | 2026-12-24T02:30:39.960288+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | ONDO/USD | 0.16212 | 31.857 | 36.297 | +0.33% | -0.46% | 0.79x | 9.3 | 2026-12-24T02:30:39.960288+00:00 | Not calibrated | WEAK 21/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 58.195 | 1531.58 | -0.17% | 0.63x |
| 2 | TAO/USD | 57.241 | 169.9435 | -0.22% | 0.75x |
| 3 | XBT/USD | 56.980 | 47138.3 | -0.12% | 2.50x |
| 4 | HYPE/USD | 56.940 | 68.39 | +0.01% | 2.03x |
| 5 | LINK/USD | 44.370 | 7.78129 | -0.23% | 0.30x |
| 6 | UNI/USD | 41.852 | 4.4201 | +0.23% | 0.90x |
| 7 | AVAX/USD | 39.048 | 5.861 | +0.02% | 4.96x |
| 8 | PEPE/USD | 38.901 | 3.896e-06 | +0.03% | 1.65x |
| 9 | PEARL/USD | 37.833 | 1.4414 | -0.20% | 0.79x |
| 10 | ONDO/USD | 36.297 | 0.16212 | -0.46% | 0.79x |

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

- Persisted scans: 5224; predictions: 50449; observations: 3154894.
- Matured sampled outcomes across 1/6/24/48h: 148922; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1076 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51491142126 · **Generation:** 5224 · **Legacy run:** 51491142126
**Main quote time:** 2026-12-24T02:30:45.776967+00:00 · **Legacy report time:** 2026-12-24T02:31:48.354818+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 47138.3 | 71.35 | -0.12% | 2.50x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD | 68.39 | 67.29 | +0.01% | 2.03x | STRONG 79/100 | HIGH 55/100 | Watch |
| 3 | AVAX/USD | 5.861 | 54.13 | +0.02% | 4.96x | STRONG 72/100 | HIGH 55/100 | Watch |
| 4 | TAO/USD | 169.9435 | 53.66 | -0.22% | 0.75x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | ETH/USD | 1531.58 | 53.64 | -0.17% | 0.63x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | PEPE/USD | 3.896e-06 | 45.54 | +0.03% | 1.65x | MODERATE 58/100 | HIGH 55/100 | Watch |
| 7 | UNI/USD | 4.4201 | 41.94 | +0.23% | 0.90x | MODERATE 51/100 | HIGH 67/100 | Watch |
| 8 | LINK/USD | 7.78129 | 36.22 | -0.23% | 0.30x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PEARL/USD | 1.4414 | 34.75 | -0.20% | 0.79x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | ONDO/USD | 0.16212 | 31.86 | -0.46% | 0.79x | WEAK 21/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
