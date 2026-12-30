# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T20:20:45.645895+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52831394529
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 73327e4ec55ac317cf33e67830ab7f51f0dfe942 (atomic ledger/results publication)
**Ledger generation:** 5979 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 951.79 | 112.789 | 96.951 | +10.05% | +0.17% | 3.42x | 6.1 | 2026-12-30T20:20:38.945711+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LIGHTER/USD | 2.394 | 98.003 | 83.003 | +8.87% | +0.00% | 2.89x | 8.4 | 2026-12-30T20:20:38.945711+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.5053 | 94.150 | 95.198 | +9.91% | -1.07% | 1.43x | 9.6 | 2026-12-30T20:20:38.945711+00:00 | Not calibrated | MODERATE 67/100 | HIGH 65/100 | Watch | WATCH |
| 4 | CC/USD | 0.09347 | 90.676 | 84.862 | +4.34% | -1.84% | 8.13x | 1.1 | 2026-12-30T20:20:38.945711+00:00 | Not calibrated | STRONG 75/100 | HIGH 65/100 | Do nothing | WATCH |
| 5 | UNI/USD | 4.756 | 85.916 | 89.835 | +5.38% | +0.12% | 0.55x | 5.7 | 2026-12-30T20:20:38.945711+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XBT/USD | 48347.7 | 72.381 | 59.723 | +0.68% | +0.04% | 2.24x | 0.0 | 2026-12-30T20:20:38.945711+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1562.74 | 70.397 | 66.554 | +1.73% | +0.32% | 1.23x | 1.1 | 2026-12-30T20:20:38.945711+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 8 | POPCAT/USD | 0.02559 | 67.852 | 66.627 | +10.30% | +0.67% | 0.79x | 19.6 | 2026-12-30T20:20:38.945711+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.04216 | 67.711 | 75.784 | +3.31% | -0.26% | 0.32x | 4.7 | 2026-12-30T20:20:38.945711+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | ALGO/USD | 0.11605 | 55.657 | 65.114 | +2.12% | -0.22% | 0.17x | 9.5 | 2026-12-30T20:20:38.945711+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | HYPE/USD | 64.96 | 48.571 | 56.175 | +0.28% | -0.03% | 0.26x | 1.5 | 2026-12-30T20:20:38.945711+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TIA/USD | 0.2394 | 45.190 | 38.090 | +1.31% | -0.04% | 1.73x | 4.2 | 2026-12-30T20:20:38.945711+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 96.951 | 951.79 | +0.17% | 3.42x |
| 2 | NEAR/USD | 95.198 | 2.5053 | -1.07% | 1.43x |
| 3 | UNI/USD | 89.835 | 4.756 | +0.12% | 0.55x |
| 4 | CC/USD | 84.862 | 0.09347 | -1.84% | 8.13x |
| 5 | LIGHTER/USD | 83.003 | 2.394 | +0.00% | 2.89x |
| 6 | NIGHT/USD | 75.784 | 0.04216 | -0.26% | 0.32x |
| 7 | POPCAT/USD | 66.627 | 0.02559 | +0.67% | 0.79x |
| 8 | ETH/USD | 66.554 | 1562.74 | +0.32% | 1.23x |
| 9 | ALGO/USD | 65.114 | 0.11605 | -0.22% | 0.17x |
| 10 | XBT/USD | 59.723 | 48347.7 | +0.04% | 2.24x |
| 11 | HYPE/USD | 56.175 | 64.96 | -0.03% | 0.26x |
| 12 | TIA/USD | 38.090 | 0.2394 | -0.04% | 1.73x |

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

- Persisted scans: 5979; predictions: 57777; observations: 3610814.
- Matured sampled outcomes across 1/6/24/48h: 176484; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1178 (sampled only; not a success-rate estimate).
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

**Writer:** 52831394529 · **Generation:** 5979 · **Legacy run:** 52831394529
**Main quote time:** 2026-12-30T20:20:45.645895+00:00 · **Legacy report time:** 2026-12-30T20:21:34.951041+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 951.79 | 112.79 | +0.17% | 3.42x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | LIGHTER/USD | 2.394 | 98.00 | +0.00% | 2.89x | STRONG 94/100 | HIGH 55/100 | Watch |
| 3 | NEAR/USD | 2.5053 | 94.15 | -1.07% | 1.43x | MODERATE 67/100 | HIGH 65/100 | Watch |
| 4 | CC/USD | 0.09347 | 90.68 | -1.84% | 8.13x | STRONG 75/100 | HIGH 65/100 | Do nothing |
| 5 | UNI/USD | 4.756 | 85.92 | +0.12% | 0.55x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 6 | XBT/USD | 48347.7 | 72.38 | +0.04% | 2.24x | STRONG 81/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD ⭐ | 1562.74 | 70.40 | +0.32% | 1.23x | STRONG 80/100 | HIGH 62/100 | Watch |
| 8 | POPCAT/USD | 0.02559 | 67.85 | +0.67% | 0.79x | MODERATE 59/100 | VERY_HIGH 80/100 | Watch |
| 9 | NIGHT/USD | 0.04216 | 67.71 | -0.26% | 0.32x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 10 | ALGO/USD | 0.11605 | 55.66 | -0.22% | 0.17x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | HYPE/USD | 64.96 | 48.57 | -0.03% | 0.26x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TIA/USD | 0.2394 | 45.19 | -0.04% | 1.73x | WEAK 43/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 952.92 | 98.00 | +0.17% | 3.42x | 46959 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1565.21 | 71.41 | +0.32% | 1.23x | 39630 | STRONG 81/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
