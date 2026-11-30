# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T01:09:19.735233+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46332663200
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** b5150a03dd80a13551ed52d182385000bb956f40 (atomic ledger/results publication)
**Ledger generation:** 2377 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 770.04 | 92.515 | 70.706 | +2.61% | +1.36% | 3.84x | 5.2 | 2026-11-30T01:09:10.919754+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1659.55 | 60.054 | 57.090 | +0.30% | +0.11% | 1.24x | 0.1 | 2026-11-30T01:09:10.919754+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.9786 | 54.988 | 58.458 | +0.83% | +0.23% | 0.54x | 4.7 | 2026-11-30T01:09:10.919754+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SOL/USD | 71.51 | 54.172 | 55.466 | +0.27% | +0.24% | 0.75x | 2.8 | 2026-11-30T01:09:10.919754+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XRP/USD | 0.94089 | 52.803 | 56.866 | +0.33% | +0.15% | 0.52x | 1.0 | 2026-11-30T01:09:10.919754+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SENT/USD | 0.024666 | 51.352 | 53.369 | +3.40% | +0.13% | 0.73x | 3.2 | 2026-11-30T01:09:10.919754+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.526e-06 | 50.723 | 54.428 | +1.58% | +0.83% | 0.21x | 8.5 | 2026-11-30T01:09:10.919754+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | WLD/USD | 0.2433 | 50.196 | 34.990 | +0.83% | +0.04% | 3.23x | 8.2 | 2026-11-30T01:09:10.919754+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 9 | XMR/USD | 412.81 | 46.316 | 53.039 | +1.24% | +0.02% | 0.32x | 21.3 | 2026-11-30T01:09:10.919754+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | 2Z/USD | 0.01573 | 44.550 | 27.043 | +0.32% | +0.83% | 2.33x | 12.7 | 2026-11-30T01:09:10.919754+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | XCN/USD | 0.00303 | 42.488 | 40.054 | +3.06% | +1.34% | 0.57x | 33.0 | 2026-11-30T01:09:10.919754+00:00 | Not calibrated | WEAK 41/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | QNT/USD | 136.9 | 37.822 | 39.353 | +0.63% | -0.04% | 0.87x | 5.1 | 2026-11-30T01:09:10.919754+00:00 | Not calibrated | WEAK 24/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 70.706 | 770.04 | +1.36% | 3.84x |
| 2 | NEAR/USD | 58.458 | 2.9786 | +0.23% | 0.54x |
| 3 | ETH/USD | 57.090 | 1659.55 | +0.11% | 1.24x |
| 4 | XRP/USD | 56.866 | 0.94089 | +0.15% | 0.52x |
| 5 | SOL/USD | 55.466 | 71.51 | +0.24% | 0.75x |
| 6 | PEPE/USD | 54.428 | 3.526e-06 | +0.83% | 0.21x |
| 7 | SENT/USD | 53.369 | 0.024666 | +0.13% | 0.73x |
| 8 | XMR/USD | 53.039 | 412.81 | +0.02% | 0.32x |
| 9 | XCN/USD | 40.054 | 0.00303 | +1.34% | 0.57x |
| 10 | QNT/USD | 39.353 | 136.9 | -0.04% | 0.87x |
| 11 | WLD/USD | 34.990 | 0.2433 | +0.04% | 3.23x |
| 12 | 2Z/USD | 27.043 | 0.01573 | +0.83% | 2.33x |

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

- Persisted scans: 2377; predictions: 20885; observations: 1440007.
- Matured sampled outcomes across 1/6/24/48h: 53487; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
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

**Writer:** 46332663200 · **Generation:** 2377 · **Legacy run:** 46332663200
**Main quote time:** 2026-11-30T01:09:19.735233+00:00 · **Legacy report time:** 2026-11-30T01:10:03.021645+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 770.04 | 92.52 | +1.36% | 3.84x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1659.55 | 60.05 | +0.11% | 1.24x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 3 | NEAR/USD | 2.9786 | 54.99 | +0.23% | 0.54x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 4 | SOL/USD | 71.51 | 54.17 | +0.24% | 0.75x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 5 | XRP/USD | 0.94089 | 52.80 | +0.15% | 0.52x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 6 | SENT/USD | 0.024666 | 51.35 | +0.13% | 0.73x | MODERATE 46/100 | VERY_HIGH 82/100 | Watch |
| 7 | PEPE/USD | 3.526e-06 | 50.72 | +0.83% | 0.21x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 8 | WLD/USD | 0.2433 | 50.20 | +0.04% | 3.23x | STRONG 70/100 | HIGH 60/100 | Watch |
| 9 | XMR/USD | 412.81 | 46.32 | +0.02% | 0.32x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | 2Z/USD | 0.01573 | 44.55 | +0.83% | 2.33x | STRONG 72/100 | VERY_HIGH 73/100 | Watch |
| 11 | XCN/USD | 0.00303 | 42.49 | +1.34% | 0.57x | WEAK 41/100 | EXTREME 87/100 | Do nothing |
| 12 | QNT/USD | 136.9 | 37.82 | -0.04% | 0.87x | WEAK 24/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 772.03 | 83.64 | +1.36% | 3.84x | 24364 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1660.83 | 57.73 | +0.11% | 1.24x | 39868 | MODERATE 64/100 | HIGH 62/100 | Watch |
| 3 | SUI/USD | 0.657 | 53.66 | +0.32% | 2.06x | 6151 | STRONG 82/100 | HIGH 55/100 | Watch |
| 4 | XLM/USD | 0.122402 | 41.72 | +0.39% | 1.15x | 8486 | MODERATE 56/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
