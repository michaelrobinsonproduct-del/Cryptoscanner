# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T19:18:17.771513+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50527929476
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c6e4f36748509a2b31bd2b4d1d296d58a399a2e2 (atomic ledger/results publication)
**Ledger generation:** 4709 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1276 | 104.609 | 87.643 | +6.07% | +0.39% | 3.33x | 7.8 | 2026-12-19T19:18:09.282222+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 177.5855 | 98.214 | 99.997 | +8.14% | -0.25% | 0.95x | 0.0 | 2026-12-19T19:18:09.282222+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XBT/USD | 46910.9 | 89.328 | 73.535 | +2.65% | +0.16% | 3.11x | 0.0 | 2026-12-19T19:18:09.282222+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03833 | 88.165 | 88.078 | +6.83% | +0.05% | 0.98x | 5.2 | 2026-12-19T19:18:09.282222+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XMR/USD | 372.86 | 86.790 | 80.627 | +4.16% | +0.29% | 1.47x | 7.0 | 2026-12-19T19:18:09.282222+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PEPE/USD | 4.146e-06 | 86.017 | 85.648 | +4.72% | -0.14% | 1.11x | 4.8 | 2026-12-19T19:18:09.282222+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XRP/USD | 0.78975 | 85.739 | 72.781 | +2.56% | +0.13% | 2.23x | 0.3 | 2026-12-19T19:18:09.282222+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SOL/USD | 59.77 | 83.331 | 79.402 | +3.61% | +0.22% | 1.28x | 1.7 | 2026-12-19T19:18:09.282222+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0497201 | 80.957 | 75.280 | +3.82% | +0.25% | 1.44x | 0.4 | 2026-12-19T19:18:09.282222+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 10 | LTC/USD | 43.24 | 79.630 | 77.148 | +3.49% | -0.05% | 1.27x | 4.6 | 2026-12-19T19:18:09.282222+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ETH/USD | 1546.35 | 74.469 | 69.641 | +2.10% | +0.22% | 1.37x | 0.1 | 2026-12-19T19:18:09.282222+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 12 | WLD/USD | 0.2594 | 71.165 | 83.133 | +10.57% | -1.41% | 0.51x | 7.7 | 2026-12-19T19:18:09.282222+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 99.997 | 177.5855 | -0.25% | 0.95x |
| 2 | NIGHT/USD | 88.078 | 0.03833 | +0.05% | 0.98x |
| 3 | ENA/USD | 87.643 | 0.1276 | +0.39% | 3.33x |
| 4 | PEPE/USD | 85.648 | 4.146e-06 | -0.14% | 1.11x |
| 5 | WLD/USD | 83.133 | 0.2594 | -1.41% | 0.51x |
| 6 | XMR/USD | 80.627 | 372.86 | +0.29% | 1.47x |
| 7 | SOL/USD | 79.402 | 59.77 | +0.22% | 1.28x |
| 8 | LTC/USD | 77.148 | 43.24 | -0.05% | 1.27x |
| 9 | XDG/USD | 75.280 | 0.0497201 | +0.25% | 1.44x |
| 10 | XBT/USD | 73.535 | 46910.9 | +0.16% | 3.11x |
| 11 | XRP/USD | 72.781 | 0.78975 | +0.13% | 2.23x |
| 12 | ETH/USD | 69.641 | 1546.35 | +0.22% | 1.37x |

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

- Persisted scans: 4709; predictions: 46372; observations: 2845529.
- Matured sampled outcomes across 1/6/24/48h: 136690; gap abstentions: 44810. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50527929476 · **Generation:** 4709 · **Legacy run:** 50527929476
**Main quote time:** 2026-12-19T19:18:17.771513+00:00 · **Legacy report time:** 2026-12-19T19:18:48.240410+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1276 | 104.61 | +0.39% | 3.33x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD | 177.5855 | 98.21 | -0.25% | 0.95x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 3 | XBT/USD ⭐ | 46910.9 | 89.33 | +0.16% | 3.11x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | NIGHT/USD | 0.03833 | 88.17 | +0.05% | 0.98x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 5 | XMR/USD ⭐ | 372.86 | 86.79 | +0.29% | 1.47x | STRONG 98/100 | HIGH 55/100 | Watch |
| 6 | PEPE/USD | 4.146e-06 | 86.02 | -0.14% | 1.11x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 7 | XRP/USD ⭐ | 0.78975 | 85.74 | +0.13% | 2.23x | STRONG 98/100 | HIGH 55/100 | Watch |
| 8 | SOL/USD ⭐ | 59.77 | 83.33 | +0.22% | 1.28x | STRONG 87/100 | HIGH 55/100 | Watch |
| 9 | XDG/USD ⭐ | 0.0497201 | 80.96 | +0.25% | 1.44x | STRONG 95/100 | HIGH 55/100 | Watch |
| 10 | LTC/USD | 43.24 | 79.63 | -0.05% | 1.27x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 11 | ETH/USD ⭐ | 1546.35 | 74.47 | +0.22% | 1.37x | STRONG 92/100 | HIGH 55/100 | Watch |
| 12 | WLD/USD | 0.2594 | 71.16 | -1.41% | 0.51x | WEAK 41/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0497488 | 96.14 | +0.25% | 1.44x | 8874 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | SOL/USD ⭐ | 59.81 | 94.54 | +0.22% | 1.28x | 36877 | STRONG 92/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD ⭐ | 46945.1 | 93.12 | +0.16% | 3.11x | 146572 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | XMR/USD ⭐ | 372.86 | 91.48 | +0.29% | 1.47x | 10938 | STRONG 100/100 | HIGH 55/100 | Watch |
| 5 | ENA/USD ⭐ | 0.1277 | 90.64 | +0.39% | 3.33x | 6253 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XRP/USD ⭐ | 0.79005 | 88.22 | +0.13% | 2.23x | 28556 | STRONG 99/100 | HIGH 55/100 | Watch |
| 7 | SKY/USD | 0.04837 | 84.42 | +0.85% | 8.87x | 3624 | STRONG 97/100 | HIGH 60/100 | Consider small entry |
| 8 | ETH/USD ⭐ | 1547.14 | 79.80 | +0.22% | 1.37x | 48610 | STRONG 95/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ENA/USD, XBT/USD, XMR/USD, XRP/USD, SOL/USD, XDG/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
