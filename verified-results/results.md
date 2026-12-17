# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T17:06:21.930739+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50107914356
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e639c05c4dac6b1ea7da9caf1dbe7ed467f0c40b (atomic ledger/results publication)
**Ledger generation:** 4510 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1501.46 | 115.931 | 96.736 | +10.50% | +0.84% | 3.31x | 6.5 | 2026-12-17T17:06:15.377967+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | LINK/USD | 7.63927 | 114.197 | 96.511 | +9.82% | +0.54% | 7.61x | 7.0 | 2026-12-17T17:06:15.377967+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XRP/USD | 0.77694 | 112.827 | 96.399 | +6.03% | +0.29% | 2.68x | 1.7 | 2026-12-17T17:06:15.377967+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 58.2 | 107.887 | 98.282 | +7.48% | +0.43% | 1.74x | 3.4 | 2026-12-17T17:06:15.377967+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ADA/USD | 0.130682 | 103.542 | 96.597 | +8.49% | +0.41% | 1.49x | 6.8 | 2026-12-17T17:06:15.377967+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.0346 | 96.548 | 94.670 | +6.43% | -0.03% | 1.20x | 2.9 | 2026-12-17T17:06:15.377967+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XBT/USD | 46161.3 | 95.236 | 89.692 | +4.96% | +0.49% | 1.31x | 0.0 | 2026-12-17T17:06:15.377967+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XLM/USD | 0.120561 | 94.757 | 96.243 | +6.30% | +0.40% | 0.65x | 5.2 | 2026-12-17T17:06:15.377967+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5769 | 94.634 | 99.133 | +9.49% | +0.07% | 0.52x | 1.7 | 2026-12-17T17:06:15.377967+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | AAVE/USD | 93.89 | 94.199 | 90.883 | +8.79% | +0.32% | 1.17x | 5.3 | 2026-12-17T17:06:15.377967+00:00 | Not calibrated | STRONG 82/100 | HIGH 62/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.838e-06 | 90.078 | 89.844 | +5.64% | +0.37% | 0.84x | 7.8 | 2026-12-17T17:06:15.377967+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 12 | TAO/USD | 161.9262 | 89.123 | 96.064 | +7.08% | +0.15% | 0.23x | 7.9 | 2026-12-17T17:06:15.377967+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SUI/USD | 99.133 | 0.5769 | +0.07% | 0.52x |
| 2 | SOL/USD | 98.282 | 58.2 | +0.43% | 1.74x |
| 3 | ETH/USD | 96.736 | 1501.46 | +0.84% | 3.31x |
| 4 | ADA/USD | 96.597 | 0.130682 | +0.41% | 1.49x |
| 5 | LINK/USD | 96.511 | 7.63927 | +0.54% | 7.61x |
| 6 | XRP/USD | 96.399 | 0.77694 | +0.29% | 2.68x |
| 7 | XLM/USD | 96.243 | 0.120561 | +0.40% | 0.65x |
| 8 | TAO/USD | 96.064 | 161.9262 | +0.15% | 0.23x |
| 9 | NIGHT/USD | 94.670 | 0.0346 | -0.03% | 1.20x |
| 10 | AAVE/USD | 90.883 | 93.89 | +0.32% | 1.17x |
| 11 | PEPE/USD | 89.844 | 3.838e-06 | +0.37% | 0.84x |
| 12 | XBT/USD | 89.692 | 46161.3 | +0.49% | 1.31x |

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

- Persisted scans: 4510; predictions: 43992; observations: 2725997.
- Matured sampled outcomes across 1/6/24/48h: 130334; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 984 (sampled only; not a success-rate estimate).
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

**Writer:** 50107914356 · **Generation:** 4510 · **Legacy run:** 50107914356
**Main quote time:** 2026-12-17T17:06:21.930739+00:00 · **Legacy report time:** 2026-12-17T17:06:56.516336+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1501.46 | 115.93 | +0.84% | 3.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LINK/USD ⭐ | 7.63927 | 114.20 | +0.54% | 7.61x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.77694 | 112.83 | +0.29% | 2.68x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 58.2 | 107.89 | +0.43% | 1.74x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ADA/USD ⭐ | 0.130682 | 103.54 | +0.41% | 1.49x | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | NIGHT/USD | 0.0346 | 96.55 | -0.03% | 1.20x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 7 | XBT/USD ⭐ | 46161.3 | 95.24 | +0.49% | 1.31x | STRONG 100/100 | HIGH 55/100 | Watch |
| 8 | XLM/USD | 0.120561 | 94.76 | +0.40% | 0.65x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 9 | SUI/USD | 0.5769 | 94.63 | +0.07% | 0.52x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 10 | AAVE/USD | 93.89 | 94.20 | +0.32% | 1.17x | STRONG 82/100 | HIGH 62/100 | Watch |
| 11 | PEPE/USD | 3.838e-06 | 90.08 | +0.37% | 0.84x | STRONG 75/100 | HIGH 62/100 | Watch |
| 12 | TAO/USD | 161.9262 | 89.12 | +0.15% | 0.23x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1499.58 | 100.00 | +0.84% | 3.31x | 51629 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 58.18 | 100.00 | +0.43% | 1.74x | 30702 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 46156.7 | 100.00 | +0.49% | 1.31x | 180138 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | XRP/USD ⭐ | 0.77711 | 100.00 | +0.29% | 2.68x | 32701 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | LINK/USD ⭐ | 7.63072 | 97.71 | +0.54% | 7.61x | 8840 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ADA/USD ⭐ | 0.130654 | 89.87 | +0.41% | 1.49x | 10850 | STRONG 100/100 | HIGH 55/100 | Watch |
| 7 | CC/USD | 0.07508 | 88.66 | +0.13% | 1.50x | 5492 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD, LINK/USD, XRP/USD, SOL/USD, ADA/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
