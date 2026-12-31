# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T07:15:49.618021+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52921202680
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3ff5294f716ab61b79821bef474780b5cd742d80 (atomic ledger/results publication)
**Ledger generation:** 6027 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.10372 | 106.837 | 98.554 | +6.57% | +0.41% | 1.62x | 2.9 | 2026-12-31T07:15:42.174292+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | DASH/USD | 36.109 | 98.069 | 83.097 | +5.54% | -0.01% | 6.39x | 21.3 | 2026-12-31T07:15:42.174292+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | ZEC/USD | 1038.56 | 94.930 | 97.641 | +6.70% | +0.29% | 0.58x | 4.7 | 2026-12-31T07:15:42.174292+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | HYPE/USD | 69.85 | 94.216 | 93.215 | +5.56% | -0.40% | 1.30x | 1.4 | 2026-12-31T07:15:42.174292+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.638 | 89.380 | 73.916 | +3.49% | +0.51% | 2.29x | 11.0 | 2026-12-31T07:15:42.174292+00:00 | Not calibrated | STRONG 95/100 | HIGH 61/100 | Consider small entry | WATCH |
| 6 | SUI/USD | 0.5673 | 81.575 | 69.118 | +2.14% | -0.51% | 6.12x | 1.8 | 2026-12-31T07:15:42.174292+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XBT/USD | 50882.2 | 80.454 | 68.090 | +1.87% | -0.17% | 2.32x | 0.0 | 2026-12-31T07:15:42.174292+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 8 | LTC/USD | 41.44 | 80.157 | 76.104 | +3.19% | +0.07% | 1.37x | 2.4 | 2026-12-31T07:15:42.174292+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 9 | LIGHTER/USD | 2.511 | 71.260 | 72.772 | +4.36% | +0.44% | 0.63x | 8.0 | 2026-12-31T07:15:42.174292+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ETH/USD | 1638.5 | 71.231 | 74.259 | +2.76% | -0.18% | 0.79x | 0.1 | 2026-12-31T07:15:42.174292+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 11 | ATOM/USD | 0.9733 | 62.824 | 69.299 | +6.28% | -0.08% | 0.39x | 12.3 | 2026-12-31T07:15:42.174292+00:00 | Not calibrated | WEAK 31/100 | EXTREME 94/100 | Do nothing | WATCH |
| 12 | XRP/USD | 0.76183 | 57.845 | 59.567 | +0.70% | -0.34% | 1.00x | 0.7 | 2026-12-31T07:15:42.174292+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 98.554 | 0.10372 | +0.41% | 1.62x |
| 2 | ZEC/USD | 97.641 | 1038.56 | +0.29% | 0.58x |
| 3 | HYPE/USD | 93.215 | 69.85 | -0.40% | 1.30x |
| 4 | DASH/USD | 83.097 | 36.109 | -0.01% | 6.39x |
| 5 | LTC/USD | 76.104 | 41.44 | +0.07% | 1.37x |
| 6 | ETH/USD | 74.259 | 1638.5 | -0.18% | 0.79x |
| 7 | NEAR/USD | 73.916 | 2.638 | +0.51% | 2.29x |
| 8 | LIGHTER/USD | 72.772 | 2.511 | +0.44% | 0.63x |
| 9 | ATOM/USD | 69.299 | 0.9733 | -0.08% | 0.39x |
| 10 | SUI/USD | 69.118 | 0.5673 | -0.51% | 6.12x |
| 11 | XBT/USD | 68.090 | 50882.2 | -0.17% | 2.32x |
| 12 | XRP/USD | 59.567 | 0.76183 | -0.34% | 1.00x |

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

- Persisted scans: 6027; predictions: 58344; observations: 3639877.
- Matured sampled outcomes across 1/6/24/48h: 179049; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1211 (sampled only; not a success-rate estimate).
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

**Writer:** 52921202680 · **Generation:** 6027 · **Legacy run:** 52921202680
**Main quote time:** 2026-12-31T07:15:49.618021+00:00 · **Legacy report time:** 2026-12-31T07:16:32.077135+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.10372 | 106.84 | +0.41% | 1.62x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DASH/USD | 36.109 | 98.07 | -0.01% | 6.39x | MODERATE 69/100 | VERY_HIGH 73/100 | Watch |
| 3 | ZEC/USD | 1038.56 | 94.93 | +0.29% | 0.58x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 4 | HYPE/USD | 69.85 | 94.22 | -0.40% | 1.30x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 5 | NEAR/USD ⭐ | 2.638 | 89.38 | +0.51% | 2.29x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 6 | SUI/USD | 0.5673 | 81.57 | -0.51% | 6.12x | STRONG 71/100 | HIGH 61/100 | Watch |
| 7 | XBT/USD | 50882.2 | 80.45 | -0.17% | 2.32x | STRONG 70/100 | HIGH 61/100 | Watch |
| 8 | LTC/USD ⭐ | 41.44 | 80.16 | +0.07% | 1.37x | STRONG 85/100 | HIGH 55/100 | Watch |
| 9 | LIGHTER/USD | 2.511 | 71.26 | +0.44% | 0.63x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 10 | ETH/USD | 1638.5 | 71.23 | -0.18% | 0.79x | WEAK 41/100 | HIGH 68/100 | Watch |
| 11 | ATOM/USD | 0.9733 | 62.82 | -0.08% | 0.39x | WEAK 31/100 | EXTREME 94/100 | Do nothing |
| 12 | XRP/USD | 0.76183 | 57.84 | -0.34% | 1.00x | WEAK 34/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.6385 | 91.69 | +0.51% | 2.29x | 31870 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 41.51 | 89.22 | +0.07% | 1.37x | 19364 | STRONG 90/100 | HIGH 55/100 | Watch |
| 3 | CC/USD ⭐ | 0.10395 | 88.72 | +0.41% | 1.62x | 16666 | STRONG 94/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** CC/USD, NEAR/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
