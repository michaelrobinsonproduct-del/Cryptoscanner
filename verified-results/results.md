# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T08:49:09.047940+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49756337615
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7adc1c71dbc0368da48cd78b82d625057cc5ceb0 (atomic ledger/results publication)
**Ledger generation:** 4360 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 24.102 | 87.706 | 77.434 | +4.71% | -0.95% | 2.98x | 10.0 | 2026-12-16T08:49:01.631394+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TAO/USD | 151.3854 | 84.422 | 84.895 | +4.83% | +0.05% | 0.93x | 7.8 | 2026-12-16T08:49:01.631394+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.547e-06 | 76.460 | 60.475 | +2.60% | +0.20% | 5.70x | 2.8 | 2026-12-16T08:49:01.631394+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.8188 | 73.118 | 75.804 | +8.02% | +0.29% | 0.58x | 6.1 | 2026-12-16T08:49:01.631394+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | LTC/USD | 41.94 | 67.980 | 75.539 | +3.28% | -0.24% | 0.36x | 4.8 | 2026-12-16T08:49:01.631394+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ETH/USD | 1382.64 | 65.388 | 56.730 | +0.25% | -0.17% | 1.95x | 0.1 | 2026-12-16T08:49:01.631394+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 7 | HYPE/USD | 63.87 | 65.315 | 74.199 | +2.97% | -0.30% | 0.26x | 3.1 | 2026-12-16T08:49:01.631394+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | FARTCOIN/USD | 0.06032 | 61.969 | 60.663 | +3.71% | +0.48% | 0.89x | 11.6 | 2026-12-16T08:49:01.631394+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XMR/USD | 356.7 | 61.397 | 62.509 | +2.12% | -0.21% | 1.00x | 14.6 | 2026-12-16T08:49:01.631394+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 10 | SOL/USD | 55.53 | 60.123 | 63.166 | +1.30% | -0.16% | 0.78x | 1.8 | 2026-12-16T08:49:01.631394+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5449 | 56.339 | 48.390 | +2.12% | -0.44% | 2.01x | 3.7 | 2026-12-16T08:49:01.631394+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 12 | XBT/USD | 44351.1 | 48.189 | 56.767 | +0.25% | -0.25% | 0.27x | 0.0 | 2026-12-16T08:49:01.631394+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 84.895 | 151.3854 | +0.05% | 0.93x |
| 2 | VVV/USD | 77.434 | 24.102 | -0.95% | 2.98x |
| 3 | TRUMP/USD | 75.804 | 0.8188 | +0.29% | 0.58x |
| 4 | LTC/USD | 75.539 | 41.94 | -0.24% | 0.36x |
| 5 | HYPE/USD | 74.199 | 63.87 | -0.30% | 0.26x |
| 6 | SOL/USD | 63.166 | 55.53 | -0.16% | 0.78x |
| 7 | XMR/USD | 62.509 | 356.7 | -0.21% | 1.00x |
| 8 | FARTCOIN/USD | 60.663 | 0.06032 | +0.48% | 0.89x |
| 9 | PEPE/USD | 60.475 | 3.547e-06 | +0.20% | 5.70x |
| 10 | XBT/USD | 56.767 | 44351.1 | -0.25% | 0.27x |
| 11 | ETH/USD | 56.730 | 1382.64 | -0.17% | 1.95x |
| 12 | DOT/USD | 48.390 | 0.5449 | -0.44% | 2.01x |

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

- Persisted scans: 4360; predictions: 42214; observations: 2636035.
- Matured sampled outcomes across 1/6/24/48h: 124109; gap abstentions: 39553. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49756337615 · **Generation:** 4360 · **Legacy run:** 49756337615
**Main quote time:** 2026-12-16T08:49:09.047940+00:00 · **Legacy report time:** 2026-12-16T08:49:33.598507+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 24.102 | 87.71 | -0.95% | 2.98x | STRONG 74/100 | HIGH 61/100 | Watch |
| 2 | TAO/USD | 151.3854 | 84.42 | +0.05% | 0.93x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 3 | PEPE/USD ⭐ | 3.547e-06 | 76.46 | +0.20% | 5.70x | STRONG 93/100 | HIGH 55/100 | Watch |
| 4 | TRUMP/USD | 0.8188 | 73.12 | +0.29% | 0.58x | MODERATE 67/100 | VERY_HIGH 75/100 | Watch |
| 5 | LTC/USD | 41.94 | 67.98 | -0.24% | 0.36x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 6 | ETH/USD | 1382.64 | 65.39 | -0.17% | 1.95x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 7 | HYPE/USD | 63.87 | 65.32 | -0.30% | 0.26x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 8 | FARTCOIN/USD | 0.06032 | 61.97 | +0.48% | 0.89x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 9 | XMR/USD | 356.7 | 61.40 | -0.21% | 1.00x | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing |
| 10 | SOL/USD | 55.53 | 60.12 | -0.16% | 0.78x | WEAK 35/100 | HIGH 68/100 | Watch |
| 11 | DOT/USD | 0.5449 | 56.34 | -0.44% | 2.01x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 12 | XBT/USD | 44351.1 | 48.19 | -0.25% | 0.27x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.547e-06 | 73.75 | +0.20% | 5.70x | 5143 | STRONG 92/100 | HIGH 55/100 | Watch |
| 2 | CC/USD | 0.07512 | 73.36 | +0.43% | 8.43x | 6748 | STRONG 92/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
