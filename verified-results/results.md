# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T08:03:07.436507+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50462253599
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4a63f647712c756186d7a908bbd5a8f84a09cd27 (atomic ledger/results publication)
**Ledger generation:** 4662 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 4.246e-06 | 113.694 | 94.294 | +7.25% | +0.88% | 2.60x | 7.1 | 2026-12-19T08:02:59.976396+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 175.9226 | 95.610 | 98.373 | +7.12% | -0.35% | 0.90x | 3.3 | 2026-12-19T08:02:59.976396+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XBT/USD | 47260 | 93.495 | 78.883 | +3.41% | +0.32% | 2.30x | 0.0 | 2026-12-19T08:02:59.976396+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XRP/USD | 0.79889 | 90.785 | 81.029 | +3.75% | +0.38% | 1.79x | 0.4 | 2026-12-19T08:02:59.976396+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | NIGHT/USD | 0.03936 | 88.171 | 95.678 | +9.70% | -0.20% | 0.35x | 2.5 | 2026-12-19T08:02:59.976396+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | SUI/USD | 0.6168 | 87.334 | 85.243 | +4.44% | -0.05% | 1.23x | 1.6 | 2026-12-19T08:02:59.976396+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ETH/USD | 1575.72 | 82.723 | 83.216 | +4.04% | +0.37% | 0.77x | 0.1 | 2026-12-19T08:02:59.976396+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SOL/USD | 60.22 | 82.366 | 84.038 | +4.39% | -0.13% | 0.90x | 3.3 | 2026-12-19T08:02:59.976396+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 9 | BNB/USD | 456.13 | 78.690 | 63.086 | +3.12% | +0.12% | 27.27x | 2.2 | 2026-12-19T08:02:59.976396+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.4375 | 77.274 | 78.188 | +3.55% | -0.09% | 0.95x | 3.3 | 2026-12-19T08:02:59.976396+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 11 | ADA/USD | 0.135167 | 74.131 | 71.479 | +3.10% | -0.13% | 1.33x | 2.9 | 2026-12-19T08:02:59.976396+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0500261 | 72.054 | 77.499 | +4.46% | +0.17% | 0.37x | 2.6 | 2026-12-19T08:02:59.976396+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 98.373 | 175.9226 | -0.35% | 0.90x |
| 2 | NIGHT/USD | 95.678 | 0.03936 | -0.20% | 0.35x |
| 3 | PEPE/USD | 94.294 | 4.246e-06 | +0.88% | 2.60x |
| 4 | SUI/USD | 85.243 | 0.6168 | -0.05% | 1.23x |
| 5 | SOL/USD | 84.038 | 60.22 | -0.13% | 0.90x |
| 6 | ETH/USD | 83.216 | 1575.72 | +0.37% | 0.77x |
| 7 | XRP/USD | 81.029 | 0.79889 | +0.38% | 1.79x |
| 8 | XBT/USD | 78.883 | 47260 | +0.32% | 2.30x |
| 9 | NEAR/USD | 78.188 | 2.4375 | -0.09% | 0.95x |
| 10 | XDG/USD | 77.499 | 0.0500261 | +0.17% | 0.37x |
| 11 | ADA/USD | 71.479 | 0.135167 | -0.13% | 1.33x |
| 12 | BNB/USD | 63.086 | 456.13 | +0.12% | 27.27x |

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

- Persisted scans: 4662; predictions: 45808; observations: 2817263.
- Matured sampled outcomes across 1/6/24/48h: 135586; gap abstentions: 43759. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50462253599 · **Generation:** 4662 · **Legacy run:** 50462253599
**Main quote time:** 2026-12-19T08:03:07.436507+00:00 · **Legacy report time:** 2026-12-19T08:03:45.938181+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 4.246e-06 | 113.69 | +0.88% | 2.60x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD | 175.9226 | 95.61 | -0.35% | 0.90x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 3 | XBT/USD ⭐ | 47260 | 93.50 | +0.32% | 2.30x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.79889 | 90.78 | +0.38% | 1.79x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | NIGHT/USD | 0.03936 | 88.17 | -0.20% | 0.35x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 6 | SUI/USD | 0.6168 | 87.33 | -0.05% | 1.23x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 7 | ETH/USD | 1575.72 | 82.72 | +0.37% | 0.77x | STRONG 71/100 | HIGH 62/100 | Watch |
| 8 | SOL/USD | 60.22 | 82.37 | -0.13% | 0.90x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 9 | BNB/USD | 456.13 | 78.69 | +0.12% | 27.27x | STRONG 84/100 | HIGH 55/100 | Watch |
| 10 | NEAR/USD | 2.4375 | 77.27 | -0.09% | 0.95x | WEAK 44/100 | HIGH 68/100 | Watch |
| 11 | ADA/USD | 0.135167 | 74.13 | -0.13% | 1.33x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 12 | XDG/USD | 0.0500261 | 72.05 | +0.17% | 0.37x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.79854 | 100.00 | +0.38% | 1.79x | 45219 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 47286.1 | 99.77 | +0.32% | 2.30x | 177110 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PEPE/USD ⭐ | 4.244e-06 | 98.30 | +0.88% | 2.60x | 9179 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PEPE/USD, XBT/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
