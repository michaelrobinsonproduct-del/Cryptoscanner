# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T15:09:55.790053+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48575657365
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 50517d4ae32e50ea4f95f662319446e8e9b3b288 (atomic ledger/results publication)
**Ledger generation:** 3691 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 585; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.100092 | 98.136 | 89.254 | +7.47% | +1.29% | 1.24x | 3.5 | 2026-12-10T15:09:49.188167+00:00 | Not calibrated | STRONG 84/100 | HIGH 62/100 | Watch | WATCH |
| 2 | FET/USD | 0.0922 | 87.886 | 81.239 | +6.10% | -0.75% | 2.04x | 10.8 | 2026-12-10T15:09:49.188167+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 3 | BLESS/USD | 0.017516 | 70.819 | 69.845 | +6.62% | -0.14% | 1.17x | 35.5 | 2026-12-10T15:09:49.188167+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 4 | APE/USD | 0.05277 | 69.182 | 65.298 | +8.49% | +0.06% | 1.36x | 22.8 | 2026-12-10T15:09:49.188167+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | ANTS/USD | 0.3222 | 65.372 | 66.023 | +5.67% | +1.29% | 0.29x | 9.3 | 2026-12-10T15:09:49.188167+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | VVV/USD | 25.68 | 62.703 | 73.362 | +3.32% | -1.75% | 0.81x | 9.7 | 2026-12-10T15:09:49.188167+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 7 | GRASS/USD | 0.289 | 52.732 | 40.656 | +2.05% | -0.58% | 5.60x | 13.8 | 2026-12-10T15:09:49.188167+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | AAVE/USD | 93.67 | 50.050 | 52.234 | +1.09% | -1.04% | 1.30x | 5.3 | 2026-12-10T15:09:49.188167+00:00 | Not calibrated | MODERATE 45/100 | HIGH 65/100 | Watch | WATCH |
| 9 | WIF/USD | 0.1186 | 43.339 | 40.349 | +2.51% | -0.66% | 1.63x | 16.8 | 2026-12-10T15:09:49.188167+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 10 | TIA/USD | 0.2489 | 34.415 | 29.778 | +0.36% | -0.68% | 1.80x | 8.0 | 2026-12-10T15:09:49.188167+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | SYN/USD | 0.0713 | 31.355 | 55.486 | +9.86% | -10.31% | 1.09x | 42.1 | 2026-12-10T15:09:49.188167+00:00 | Not calibrated | WEAK 11/100 | EXTREME 100/100 | Do nothing | WATCH |
| 12 | MORPHO/USD | 1.2875 | 28.742 | 30.185 | +0.38% | -1.43% | 1.57x | 8.4 | 2026-12-10T15:09:49.188167+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 70/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 89.254 | 0.100092 | +1.29% | 1.24x |
| 2 | FET/USD | 81.239 | 0.0922 | -0.75% | 2.04x |
| 3 | VVV/USD | 73.362 | 25.68 | -1.75% | 0.81x |
| 4 | BLESS/USD | 69.845 | 0.017516 | -0.14% | 1.17x |
| 5 | ANTS/USD | 66.023 | 0.3222 | +1.29% | 0.29x |
| 6 | APE/USD | 65.298 | 0.05277 | +0.06% | 1.36x |
| 7 | SYN/USD | 55.486 | 0.0713 | -10.31% | 1.09x |
| 8 | AAVE/USD | 52.234 | 93.67 | -1.04% | 1.30x |
| 9 | GRASS/USD | 40.656 | 0.289 | -0.58% | 5.60x |
| 10 | WIF/USD | 40.349 | 0.1186 | -0.66% | 1.63x |
| 11 | MORPHO/USD | 30.185 | 1.2875 | -1.43% | 1.57x |
| 12 | TIA/USD | 29.778 | 0.2489 | -0.68% | 1.80x |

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

- Persisted scans: 3691; predictions: 34678; observations: 2235405.
- Matured sampled outcomes across 1/6/24/48h: 97806; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48575657365 · **Generation:** 3691 · **Legacy run:** 48575657365
**Main quote time:** 2026-12-10T15:09:55.790053+00:00 · **Legacy report time:** 2026-12-10T15:10:37.961950+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD | 0.100092 | 98.14 | +1.29% | 1.24x | STRONG 84/100 | HIGH 62/100 | Watch |
| 2 | FET/USD | 0.0922 | 87.89 | -0.75% | 2.04x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 3 | BLESS/USD | 0.017516 | 70.82 | -0.14% | 1.17x | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing |
| 4 | APE/USD | 0.05277 | 69.18 | +0.06% | 1.36x | MODERATE 60/100 | VERY_HIGH 72/100 | Watch |
| 5 | ANTS/USD | 0.3222 | 65.37 | +1.29% | 0.29x | MODERATE 63/100 | VERY_HIGH 82/100 | Watch |
| 6 | VVV/USD | 25.68 | 62.70 | -1.75% | 0.81x | WEAK 36/100 | VERY_HIGH 72/100 | Do nothing |
| 7 | GRASS/USD | 0.289 | 52.73 | -0.58% | 5.60x | MODERATE 51/100 | VERY_HIGH 72/100 | Watch |
| 8 | AAVE/USD | 93.67 | 50.05 | -1.04% | 1.30x | MODERATE 45/100 | HIGH 65/100 | Watch |
| 9 | WIF/USD | 0.1186 | 43.34 | -0.66% | 1.63x | WEAK 37/100 | VERY_HIGH 79/100 | Watch |
| 10 | TIA/USD | 0.2489 | 34.42 | -0.68% | 1.80x | WEAK 37/100 | VERY_HIGH 73/100 | Watch |
| 11 | SYN/USD | 0.0713 | 31.36 | -10.31% | 1.09x | WEAK 11/100 | EXTREME 100/100 | Do nothing |
| 12 | MORPHO/USD | 1.2875 | 28.74 | -1.43% | 1.57x | WEAK 34/100 | VERY_HIGH 70/100 | Do nothing |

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
