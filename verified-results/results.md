# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T19:50:47.464283+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52826335325
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c2457a2793bac9300aab8c0aa1867ebe7226f1ba (atomic ledger/results publication)
**Ledger generation:** 5977 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.5197 | 117.670 | 93.246 | +10.54% | +1.88% | 3.32x | 13.5 | 2026-12-30T19:50:39.113961+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 944.74 | 116.222 | 98.359 | +9.24% | +0.57% | 3.40x | 3.3 | 2026-12-30T19:50:39.113961+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | UNI/USD | 4.7302 | 93.620 | 85.292 | +4.81% | +0.68% | 1.49x | 6.8 | 2026-12-30T19:50:39.113961+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 4 | CC/USD | 0.09606 | 90.236 | 97.916 | +7.23% | +0.04% | 0.21x | 4.2 | 2026-12-30T19:50:39.113961+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003458 | 86.230 | 80.294 | +5.52% | +0.79% | 1.20x | 8.7 | 2026-12-30T19:50:39.113961+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04215 | 81.466 | 76.799 | +3.28% | -0.05% | 1.49x | 2.4 | 2026-12-30T19:50:39.113961+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 7 | AAVE/USD | 92.03 | 66.566 | 51.286 | +1.60% | +0.48% | 2.29x | 4.3 | 2026-12-30T19:50:39.113961+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.11618 | 64.776 | 68.062 | +2.24% | +0.16% | 0.59x | 5.2 | 2026-12-30T19:50:39.113961+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XBT/USD | 48325 | 64.475 | 59.392 | +0.63% | +0.17% | 1.42x | 0.0 | 2026-12-30T19:50:39.113961+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.4257 | 63.020 | 47.950 | +1.78% | +0.01% | 3.51x | 0.7 | 2026-12-30T19:50:39.113961+00:00 | Not calibrated | STRONG 77/100 | HIGH 60/100 | Watch | WATCH |
| 11 | ENA/USD | 0.1219 | 62.426 | 65.550 | +4.37% | +0.91% | 0.23x | 8.2 | 2026-12-30T19:50:39.113961+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ETH/USD | 1556.84 | 59.018 | 64.377 | +1.34% | +0.31% | 0.31x | 0.1 | 2026-12-30T19:50:39.113961+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 98.359 | 944.74 | +0.57% | 3.40x |
| 2 | CC/USD | 97.916 | 0.09606 | +0.04% | 0.21x |
| 3 | NEAR/USD | 93.246 | 2.5197 | +1.88% | 3.32x |
| 4 | UNI/USD | 85.292 | 4.7302 | +0.68% | 1.49x |
| 5 | PENGU/USD | 80.294 | 0.003458 | +0.79% | 1.20x |
| 6 | NIGHT/USD | 76.799 | 0.04215 | -0.05% | 1.49x |
| 7 | ALGO/USD | 68.062 | 0.11618 | +0.16% | 0.59x |
| 8 | ENA/USD | 65.550 | 0.1219 | +0.91% | 0.23x |
| 9 | ETH/USD | 64.377 | 1556.84 | +0.31% | 0.31x |
| 10 | XBT/USD | 59.392 | 48325 | +0.17% | 1.42x |
| 11 | AAVE/USD | 51.286 | 92.03 | +0.48% | 2.29x |
| 12 | PEARL/USD | 47.950 | 1.4257 | +0.01% | 3.51x |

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

- Persisted scans: 5977; predictions: 57754; observations: 3609603.
- Matured sampled outcomes across 1/6/24/48h: 176377; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1176 (sampled only; not a success-rate estimate).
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

**Writer:** 52826335325 · **Generation:** 5977 · **Legacy run:** 52826335325
**Main quote time:** 2026-12-30T19:50:47.464283+00:00 · **Legacy report time:** 2026-12-30T19:51:40.492827+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.5197 | 117.67 | +1.88% | 3.32x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 944.74 | 116.22 | +0.57% | 3.40x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | UNI/USD ⭐ | 4.7302 | 93.62 | +0.68% | 1.49x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | CC/USD | 0.09606 | 90.24 | +0.04% | 0.21x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 5 | PENGU/USD ⭐ | 0.003458 | 86.23 | +0.79% | 1.20x | STRONG 88/100 | HIGH 62/100 | Watch |
| 6 | NIGHT/USD | 0.04215 | 81.47 | -0.05% | 1.49x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 7 | AAVE/USD | 92.03 | 66.57 | +0.48% | 2.29x | STRONG 88/100 | HIGH 55/100 | Watch |
| 8 | ALGO/USD | 0.11618 | 64.78 | +0.16% | 0.59x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 9 | XBT/USD | 48325 | 64.47 | +0.17% | 1.42x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 10 | PEARL/USD | 1.4257 | 63.02 | +0.01% | 3.51x | STRONG 77/100 | HIGH 60/100 | Watch |
| 11 | ENA/USD | 0.1219 | 62.43 | +0.91% | 0.23x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 12 | ETH/USD | 1556.84 | 59.02 | +0.31% | 0.31x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.514 | 100.00 | +1.88% | 3.32x | 27862 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 941.02 | 99.08 | +0.57% | 3.40x | 46284 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | UNI/USD ⭐ | 4.7273 | 92.16 | +0.68% | 1.49x | 7276 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | PENGU/USD ⭐ | 0.00346 | 82.75 | +0.79% | 1.20x | 9246 | STRONG 86/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NEAR/USD, ZEC/USD, UNI/USD, PENGU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
