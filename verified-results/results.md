# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T20:52:33.642246+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50537562271
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4606bd3c64908dfebc6eab09cefdd897efd7f422 (atomic ledger/results publication)
**Ledger generation:** 4716 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 44.06 | 110.371 | 92.065 | +5.46% | +0.66% | 2.60x | 2.3 | 2026-12-19T20:52:25.709839+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XMR/USD | 378.5 | 106.226 | 90.386 | +5.74% | +1.25% | 1.96x | 9.5 | 2026-12-19T20:52:25.709839+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PUMP/USD | 0.002897 | 95.039 | 79.471 | +5.61% | +0.14% | 2.49x | 3.5 | 2026-12-19T20:52:25.709839+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TAO/USD | 176.5814 | 93.825 | 97.081 | +7.52% | -0.01% | 0.68x | 5.8 | 2026-12-19T20:52:25.709839+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03838 | 84.855 | 87.994 | +6.97% | +0.16% | 0.61x | 5.2 | 2026-12-19T20:52:25.709839+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1292 | 82.719 | 91.894 | +7.40% | -0.16% | 0.16x | 7.7 | 2026-12-19T20:52:25.709839+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | PEPE/USD | 4.131e-06 | 80.601 | 82.940 | +4.34% | -0.07% | 0.80x | 4.8 | 2026-12-19T20:52:25.709839+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XRP/USD | 0.79101 | 80.072 | 73.990 | +2.72% | +0.11% | 1.55x | 0.1 | 2026-12-19T20:52:25.709839+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 9 | SOL/USD | 59.9 | 74.457 | 80.981 | +3.83% | +0.17% | 0.26x | 1.7 | 2026-12-19T20:52:25.709839+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ZEC/USD | 676.9 | 74.313 | 54.963 | +0.30% | +0.95% | 2.46x | 4.3 | 2026-12-19T20:52:25.709839+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | PROS/USD | 0.5944 | 70.287 | 74.704 | +11.31% | -0.20% | 0.66x | 3.4 | 2026-12-19T20:52:25.709839+00:00 | Not calibrated | WEAK 40/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | XDG/USD | 0.0496574 | 70.063 | 73.428 | +3.69% | +0.04% | 0.65x | 1.2 | 2026-12-19T20:52:25.709839+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 97.081 | 176.5814 | -0.01% | 0.68x |
| 2 | LTC/USD | 92.065 | 44.06 | +0.66% | 2.60x |
| 3 | ENA/USD | 91.894 | 0.1292 | -0.16% | 0.16x |
| 4 | XMR/USD | 90.386 | 378.5 | +1.25% | 1.96x |
| 5 | NIGHT/USD | 87.994 | 0.03838 | +0.16% | 0.61x |
| 6 | PEPE/USD | 82.940 | 4.131e-06 | -0.07% | 0.80x |
| 7 | SOL/USD | 80.981 | 59.9 | +0.17% | 0.26x |
| 8 | PUMP/USD | 79.471 | 0.002897 | +0.14% | 2.49x |
| 9 | PROS/USD | 74.704 | 0.5944 | -0.20% | 0.66x |
| 10 | XRP/USD | 73.990 | 0.79101 | +0.11% | 1.55x |
| 11 | XDG/USD | 73.428 | 0.0496574 | +0.04% | 0.65x |
| 12 | ZEC/USD | 54.963 | 676.9 | +0.95% | 2.46x |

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

- Persisted scans: 4716; predictions: 46456; observations: 2849743.
- Matured sampled outcomes across 1/6/24/48h: 136870; gap abstentions: 44942. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50537562271 · **Generation:** 4716 · **Legacy run:** 50537562271
**Main quote time:** 2026-12-19T20:52:33.642246+00:00 · **Legacy report time:** 2026-12-19T20:53:09.634567+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 44.06 | 110.37 | +0.66% | 2.60x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 378.5 | 106.23 | +1.25% | 1.96x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PUMP/USD ⭐ | 0.002897 | 95.04 | +0.14% | 2.49x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | TAO/USD | 176.5814 | 93.83 | -0.01% | 0.68x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 5 | NIGHT/USD | 0.03838 | 84.85 | +0.16% | 0.61x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 6 | ENA/USD | 0.1292 | 82.72 | -0.16% | 0.16x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 7 | PEPE/USD | 4.131e-06 | 80.60 | -0.07% | 0.80x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 8 | XRP/USD ⭐ | 0.79101 | 80.07 | +0.11% | 1.55x | STRONG 85/100 | HIGH 55/100 | Watch |
| 9 | SOL/USD | 59.9 | 74.46 | +0.17% | 0.26x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 10 | ZEC/USD | 676.9 | 74.31 | +0.95% | 2.46x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 11 | PROS/USD | 0.5944 | 70.29 | -0.20% | 0.66x | WEAK 40/100 | EXTREME 88/100 | Do nothing |
| 12 | XDG/USD | 0.0496574 | 70.06 | +0.04% | 0.65x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 44.1 | 100.00 | +0.66% | 2.60x | 17723 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 378.55 | 92.58 | +1.25% | 1.96x | 11080 | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 3 | PUMP/USD ⭐ | 0.002897 | 91.60 | +0.14% | 2.49x | 5501 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | XRP/USD ⭐ | 0.79074 | 86.53 | +0.11% | 1.55x | 27056 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LTC/USD, XMR/USD, PUMP/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
