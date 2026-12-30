# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T15:05:41.437779+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52775608989
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9ed78a9b55a9f7e1f955c21d3a4f98a713d79523 (atomic ledger/results publication)
**Ledger generation:** 5954 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LIGHTER/USD | 2.314 | 104.549 | 76.888 | +5.23% | +2.53% | 3.44x | 8.7 | 2026-12-30T15:05:33.132846+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.4865 | 95.843 | 94.768 | +9.08% | +0.54% | 0.84x | 10.5 | 2026-12-30T15:05:33.132846+00:00 | Not calibrated | STRONG 73/100 | HIGH 68/100 | Watch | WATCH |
| 3 | PENGU/USD | 0.003514 | 90.891 | 90.259 | +7.23% | -0.82% | 1.47x | 8.5 | 2026-12-30T15:05:33.132846+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ZEC/USD | 963.74 | 90.268 | 97.042 | +11.44% | -0.07% | 0.36x | 5.9 | 2026-12-30T15:05:33.132846+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | UNI/USD | 4.8007 | 89.185 | 94.144 | +6.37% | -0.03% | 0.52x | 7.5 | 2026-12-30T15:05:33.132846+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | CC/USD | 0.09566 | 88.094 | 94.520 | +6.79% | -1.49% | 1.10x | 9.4 | 2026-12-30T15:05:33.132846+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 7 | AAVE/USD | 95.21 | 87.343 | 73.966 | +5.11% | -0.32% | 2.68x | 5.3 | 2026-12-30T15:05:33.132846+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.11913 | 82.027 | 84.199 | +4.83% | +0.17% | 0.70x | 9.2 | 2026-12-30T15:05:33.132846+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | OP/USD | 0.06577 | 76.828 | 74.475 | +7.54% | -0.03% | 1.25x | 6.1 | 2026-12-30T15:05:33.132846+00:00 | Not calibrated | MODERATE 48/100 | HIGH 66/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.04268 | 76.081 | 85.905 | +4.58% | -0.33% | 0.18x | 2.3 | 2026-12-30T15:05:33.132846+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | ENA/USD | 0.1253 | 75.973 | 80.173 | +7.28% | +0.24% | 0.46x | 8.0 | 2026-12-30T15:05:33.132846+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XBT/USD | 49074.2 | 71.697 | 70.312 | +2.19% | +0.44% | 0.92x | 0.0 | 2026-12-30T15:05:33.132846+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.042 | 963.74 | -0.07% | 0.36x |
| 2 | NEAR/USD | 94.768 | 2.4865 | +0.54% | 0.84x |
| 3 | CC/USD | 94.520 | 0.09566 | -1.49% | 1.10x |
| 4 | UNI/USD | 94.144 | 4.8007 | -0.03% | 0.52x |
| 5 | PENGU/USD | 90.259 | 0.003514 | -0.82% | 1.47x |
| 6 | NIGHT/USD | 85.905 | 0.04268 | -0.33% | 0.18x |
| 7 | ALGO/USD | 84.199 | 0.11913 | +0.17% | 0.70x |
| 8 | ENA/USD | 80.173 | 0.1253 | +0.24% | 0.46x |
| 9 | LIGHTER/USD | 76.888 | 2.314 | +2.53% | 3.44x |
| 10 | OP/USD | 74.475 | 0.06577 | -0.03% | 1.25x |
| 11 | AAVE/USD | 73.966 | 95.21 | -0.32% | 2.68x |
| 12 | XBT/USD | 70.312 | 49074.2 | +0.44% | 0.92x |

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

- Persisted scans: 5954; predictions: 57478; observations: 3595703.
- Matured sampled outcomes across 1/6/24/48h: 175277; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52775608989 · **Generation:** 5954 · **Legacy run:** 52775608989
**Main quote time:** 2026-12-30T15:05:41.437779+00:00 · **Legacy report time:** 2026-12-30T15:06:18.604089+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LIGHTER/USD ⭐ | 2.314 | 104.55 | +2.53% | 3.44x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD | 2.4865 | 95.84 | +0.54% | 0.84x | STRONG 73/100 | HIGH 68/100 | Watch |
| 3 | PENGU/USD | 0.003514 | 90.89 | -0.82% | 1.47x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 4 | ZEC/USD | 963.74 | 90.27 | -0.07% | 0.36x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 5 | UNI/USD | 4.8007 | 89.18 | -0.03% | 0.52x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 6 | CC/USD | 0.09566 | 88.09 | -1.49% | 1.10x | MODERATE 54/100 | VERY_HIGH 72/100 | Do nothing |
| 7 | AAVE/USD | 95.21 | 87.34 | -0.32% | 2.68x | STRONG 74/100 | HIGH 61/100 | Watch |
| 8 | ALGO/USD | 0.11913 | 82.03 | +0.17% | 0.70x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 9 | OP/USD | 0.06577 | 76.83 | -0.03% | 1.25x | MODERATE 48/100 | HIGH 66/100 | Watch |
| 10 | NIGHT/USD | 0.04268 | 76.08 | -0.33% | 0.18x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 11 | ENA/USD | 0.1253 | 75.97 | +0.24% | 0.46x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 12 | XBT/USD | 49074.2 | 71.70 | +0.44% | 0.92x | MODERATE 66/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LIGHTER/USD ⭐ | 2.307 | 94.34 | +2.53% | 3.44x | 7325 | STRONG 100/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** LIGHTER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
