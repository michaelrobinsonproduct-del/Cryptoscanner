# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T07:40:57.120365+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52924438288
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a4b11f1f5095703543c6a37a46c7d4400e0e0730 (atomic ledger/results publication)
**Ledger generation:** 6029 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DASH/USD | 36.335 | 106.517 | 94.932 | +6.20% | +0.96% | 1.68x | 6.9 | 2026-12-31T07:40:49.333807+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.10437 | 101.041 | 99.041 | +7.23% | +0.44% | 0.98x | 1.9 | 2026-12-31T07:40:49.333807+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 3 | HYPE/USD | 70.02 | 100.723 | 95.014 | +5.82% | +0.00% | 1.57x | 1.4 | 2026-12-31T07:40:49.333807+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.6416 | 94.463 | 79.075 | +3.63% | +0.19% | 2.44x | 2.7 | 2026-12-31T07:40:49.333807+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 5 | STRK/USD | 0.08208 | 92.618 | 94.491 | +11.54% | -0.75% | 1.19x | 11.0 | 2026-12-31T07:40:49.333807+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | ZEC/USD | 1042.02 | 90.732 | 97.984 | +7.05% | +0.07% | 0.24x | 4.0 | 2026-12-31T07:40:49.333807+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.003617 | 89.753 | 73.727 | +3.88% | +0.61% | 2.30x | 8.3 | 2026-12-31T07:40:49.333807+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | SOL/USD | 61.13 | 77.836 | 63.229 | +1.29% | +0.33% | 2.30x | 1.6 | 2026-12-31T07:40:49.333807+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | ETH/USD | 1646.43 | 75.112 | 77.740 | +3.25% | +0.31% | 0.58x | 0.1 | 2026-12-31T07:40:49.333807+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | LTC/USD | 41.47 | 74.339 | 76.627 | +3.26% | +0.17% | 0.69x | 2.4 | 2026-12-31T07:40:49.333807+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XBT/USD | 51205 | 70.689 | 72.614 | +2.52% | +0.51% | 0.55x | 0.0 | 2026-12-31T07:40:49.333807+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5709 | 65.973 | 72.782 | +2.79% | +0.35% | 0.14x | 3.5 | 2026-12-31T07:40:49.333807+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 99.041 | 0.10437 | +0.44% | 0.98x |
| 2 | ZEC/USD | 97.984 | 1042.02 | +0.07% | 0.24x |
| 3 | HYPE/USD | 95.014 | 70.02 | +0.00% | 1.57x |
| 4 | DASH/USD | 94.932 | 36.335 | +0.96% | 1.68x |
| 5 | STRK/USD | 94.491 | 0.08208 | -0.75% | 1.19x |
| 6 | NEAR/USD | 79.075 | 2.6416 | +0.19% | 2.44x |
| 7 | ETH/USD | 77.740 | 1646.43 | +0.31% | 0.58x |
| 8 | LTC/USD | 76.627 | 41.47 | +0.17% | 0.69x |
| 9 | PUMP/USD | 73.727 | 0.003617 | +0.61% | 2.30x |
| 10 | SUI/USD | 72.782 | 0.5709 | +0.35% | 0.14x |
| 11 | XBT/USD | 72.614 | 51205 | +0.51% | 0.55x |
| 12 | SOL/USD | 63.229 | 61.13 | +0.33% | 2.30x |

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

- Persisted scans: 6029; predictions: 58368; observations: 3641089.
- Matured sampled outcomes across 1/6/24/48h: 179145; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1217 (sampled only; not a success-rate estimate).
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

**Writer:** 52924438288 · **Generation:** 6029 · **Legacy run:** 52924438288
**Main quote time:** 2026-12-31T07:40:57.120365+00:00 · **Legacy report time:** 2026-12-31T07:41:48.348943+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DASH/USD ⭐ | 36.335 | 106.52 | +0.96% | 1.68x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD | 0.10437 | 101.04 | +0.44% | 0.98x | STRONG 80/100 | HIGH 62/100 | Watch |
| 3 | HYPE/USD | 70.02 | 100.72 | +0.00% | 1.57x | STRONG 85/100 | HIGH 55/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.6416 | 94.46 | +0.19% | 2.44x | STRONG 100/100 | HIGH 55/100 | Watch |
| 5 | STRK/USD | 0.08208 | 92.62 | -0.75% | 1.19x | MODERATE 51/100 | VERY_HIGH 74/100 | Watch |
| 6 | ZEC/USD | 1042.02 | 90.73 | +0.07% | 0.24x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 7 | PUMP/USD ⭐ | 0.003617 | 89.75 | +0.61% | 2.30x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | SOL/USD | 61.13 | 77.84 | +0.33% | 2.30x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 9 | ETH/USD | 1646.43 | 75.11 | +0.31% | 0.58x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 10 | LTC/USD | 41.47 | 74.34 | +0.17% | 0.69x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 11 | XBT/USD | 51205 | 70.69 | +0.51% | 0.55x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 12 | SUI/USD | 0.5709 | 65.97 | +0.35% | 0.14x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.6422 | 94.61 | +0.19% | 2.44x | 31828 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | DASH/USD ⭐ | 36.361 | 91.83 | +0.96% | 1.68x | 8218 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PUMP/USD ⭐ | 0.003617 | 88.00 | +0.61% | 2.30x | 7057 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | BCH/USD | 192.06 | 82.24 | +0.63% | 1.41x | 3117 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** DASH/USD, NEAR/USD, PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
