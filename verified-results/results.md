# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T23:10:47.332693+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52858577397
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 107881facb6f93b09329f6e75271ce89e9acc9b3 (atomic ledger/results publication)
**Ledger generation:** 5992 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09729 | 96.627 | 98.971 | +8.61% | +1.11% | 0.21x | 2.1 | 2026-12-30T23:10:40.496614+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | UNI/USD | 4.8867 | 93.716 | 94.652 | +8.28% | -0.15% | 0.98x | 5.5 | 2026-12-30T23:10:40.496614+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 3 | PENGU/USD | 0.003539 | 84.787 | 86.877 | +8.00% | +0.34% | 0.62x | 8.5 | 2026-12-30T23:10:40.496614+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04242 | 80.325 | 80.260 | +3.95% | -0.56% | 1.29x | 4.7 | 2026-12-30T23:10:40.496614+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 5 | WLD/USD | 0.257 | 80.118 | 76.998 | +7.13% | +1.43% | 0.60x | 7.8 | 2026-12-30T23:10:40.496614+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | AAVE/USD | 95.71 | 77.986 | 80.405 | +5.66% | +0.71% | 0.41x | 6.3 | 2026-12-30T23:10:40.496614+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | LIGHTER/USD | 2.4 | 76.758 | 79.492 | +9.14% | -0.12% | 0.79x | 16.6 | 2026-12-30T23:10:40.496614+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.11739 | 76.115 | 73.414 | +3.30% | +0.95% | 0.79x | 9.4 | 2026-12-30T23:10:40.496614+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1262 | 73.965 | 78.038 | +8.05% | -0.16% | 0.67x | 15.8 | 2026-12-30T23:10:40.496614+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | XBT/USD | 49762.6 | 72.810 | 80.307 | +3.62% | +0.29% | 0.10x | 0.1 | 2026-12-30T23:10:40.496614+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | OP/USD | 0.06573 | 71.748 | 75.859 | +7.47% | +0.27% | 0.45x | 4.6 | 2026-12-30T23:10:40.496614+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | ETH/USD | 1582.32 | 70.765 | 75.325 | +3.00% | +0.12% | 0.48x | 1.4 | 2026-12-30T23:10:40.496614+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 98.971 | 0.09729 | +1.11% | 0.21x |
| 2 | UNI/USD | 94.652 | 4.8867 | -0.15% | 0.98x |
| 3 | PENGU/USD | 86.877 | 0.003539 | +0.34% | 0.62x |
| 4 | AAVE/USD | 80.405 | 95.71 | +0.71% | 0.41x |
| 5 | XBT/USD | 80.307 | 49762.6 | +0.29% | 0.10x |
| 6 | NIGHT/USD | 80.260 | 0.04242 | -0.56% | 1.29x |
| 7 | LIGHTER/USD | 79.492 | 2.4 | -0.12% | 0.79x |
| 8 | ENA/USD | 78.038 | 0.1262 | -0.16% | 0.67x |
| 9 | WLD/USD | 76.998 | 0.257 | +1.43% | 0.60x |
| 10 | OP/USD | 75.859 | 0.06573 | +0.27% | 0.45x |
| 11 | ETH/USD | 75.325 | 1582.32 | +0.12% | 0.48x |
| 12 | ALGO/USD | 73.414 | 0.11739 | +0.95% | 0.79x |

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

- Persisted scans: 5992; predictions: 57930; observations: 3618686.
- Matured sampled outcomes across 1/6/24/48h: 177163; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1179 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52858577397 · **Generation:** 5992 · **Legacy run:** 52858577397
**Main quote time:** 2026-12-30T23:10:47.332693+00:00 · **Legacy report time:** 2026-12-30T23:11:23.497364+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09729 | 96.63 | +1.11% | 0.21x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 2 | UNI/USD | 4.8867 | 93.72 | -0.15% | 0.98x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 3 | PENGU/USD | 0.003539 | 84.79 | +0.34% | 0.62x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 4 | NIGHT/USD | 0.04242 | 80.32 | -0.56% | 1.29x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 5 | WLD/USD | 0.257 | 80.12 | +1.43% | 0.60x | STRONG 70/100 | VERY_HIGH 75/100 | Watch |
| 6 | AAVE/USD | 95.71 | 77.99 | +0.71% | 0.41x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 7 | LIGHTER/USD | 2.4 | 76.76 | -0.12% | 0.79x | WEAK 38/100 | VERY_HIGH 74/100 | Watch |
| 8 | ALGO/USD | 0.11739 | 76.12 | +0.95% | 0.79x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 9 | ENA/USD | 0.1262 | 73.96 | -0.16% | 0.67x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |
| 10 | XBT/USD | 49762.6 | 72.81 | +0.29% | 0.10x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 11 | OP/USD | 0.06573 | 71.75 | +0.27% | 0.45x | MODERATE 66/100 | VERY_HIGH 75/100 | Watch |
| 12 | ETH/USD | 1582.32 | 70.77 | +0.12% | 0.48x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
