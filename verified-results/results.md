# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T15:56:12.011779+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52784725425
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1415b4999789bddadad49ce28f3d3ba4bebb07c9 (atomic ledger/results publication)
**Ledger generation:** 5959 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09651 | 105.549 | 98.294 | +7.74% | +2.16% | 0.65x | 3.1 | 2026-12-30T15:56:03.939498+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | UNI/USD | 4.8239 | 101.954 | 93.628 | +6.89% | +0.90% | 1.38x | 10.4 | 2026-12-30T15:56:03.939498+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.4357 | 93.786 | 95.896 | +6.85% | +0.44% | 0.57x | 8.2 | 2026-12-30T15:56:03.939498+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ZEC/USD | 945.27 | 91.907 | 97.832 | +9.30% | -0.56% | 0.69x | 4.3 | 2026-12-30T15:56:03.939498+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003522 | 90.941 | 90.361 | +7.48% | +0.66% | 0.73x | 5.7 | 2026-12-30T15:56:03.939498+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | LIGHTER/USD | 2.325 | 88.964 | 78.833 | +5.73% | +2.01% | 1.01x | 12.9 | 2026-12-30T15:56:03.939498+00:00 | Not calibrated | STRONG 74/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1252 | 88.294 | 75.907 | +7.19% | +0.24% | 2.12x | 16.0 | 2026-12-30T15:56:03.939498+00:00 | Not calibrated | STRONG 94/100 | HIGH 61/100 | Consider small entry | WATCH |
| 8 | NIGHT/USD | 0.04305 | 87.984 | 86.452 | +5.49% | +0.33% | 0.99x | 13.9 | 2026-12-30T15:56:03.939498+00:00 | Not calibrated | MODERATE 69/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.11856 | 83.198 | 82.350 | +4.33% | +0.88% | 0.65x | 5.9 | 2026-12-30T15:56:03.939498+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | LTC/USD | 39.93 | 71.854 | 57.104 | +1.37% | -0.05% | 3.18x | 2.5 | 2026-12-30T15:56:03.939498+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ETH/USD | 1576.91 | 69.987 | 73.523 | +2.65% | -0.03% | 0.66x | 0.1 | 2026-12-30T15:56:03.939498+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | OP/USD | 0.06518 | 69.460 | 72.954 | +6.57% | -0.08% | 0.69x | 9.2 | 2026-12-30T15:56:03.939498+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 98.294 | 0.09651 | +2.16% | 0.65x |
| 2 | ZEC/USD | 97.832 | 945.27 | -0.56% | 0.69x |
| 3 | NEAR/USD | 95.896 | 2.4357 | +0.44% | 0.57x |
| 4 | UNI/USD | 93.628 | 4.8239 | +0.90% | 1.38x |
| 5 | PENGU/USD | 90.361 | 0.003522 | +0.66% | 0.73x |
| 6 | NIGHT/USD | 86.452 | 0.04305 | +0.33% | 0.99x |
| 7 | ALGO/USD | 82.350 | 0.11856 | +0.88% | 0.65x |
| 8 | LIGHTER/USD | 78.833 | 2.325 | +2.01% | 1.01x |
| 9 | ENA/USD | 75.907 | 0.1252 | +0.24% | 2.12x |
| 10 | ETH/USD | 73.523 | 1576.91 | -0.03% | 0.66x |
| 11 | OP/USD | 72.954 | 0.06518 | -0.08% | 0.69x |
| 12 | LTC/USD | 57.104 | 39.93 | -0.05% | 3.18x |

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

- Persisted scans: 5959; predictions: 57538; observations: 3598725.
- Matured sampled outcomes across 1/6/24/48h: 175483; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52784725425 · **Generation:** 5959 · **Legacy run:** 52784725425
**Main quote time:** 2026-12-30T15:56:12.011779+00:00 · **Legacy report time:** 2026-12-30T15:56:55.399320+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09651 | 105.55 | +2.16% | 0.65x | STRONG 80/100 | VERY_HIGH 70/100 | Watch |
| 2 | UNI/USD ⭐ | 4.8239 | 101.95 | +0.90% | 1.38x | STRONG 100/100 | HIGH 61/100 | Watch |
| 3 | NEAR/USD | 2.4357 | 93.79 | +0.44% | 0.57x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 4 | ZEC/USD | 945.27 | 91.91 | -0.56% | 0.69x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 5 | PENGU/USD | 0.003522 | 90.94 | +0.66% | 0.73x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 6 | LIGHTER/USD ⭐ | 2.325 | 88.96 | +2.01% | 1.01x | STRONG 84/100 | HIGH 68/100 | Watch |
| 7 | ENA/USD ⭐ | 0.1252 | 88.29 | +0.24% | 2.12x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 8 | NIGHT/USD | 0.04305 | 87.98 | +0.33% | 0.99x | MODERATE 69/100 | HIGH 68/100 | Watch |
| 9 | ALGO/USD | 0.11856 | 83.20 | +0.88% | 0.65x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 10 | LTC/USD | 39.93 | 71.85 | -0.05% | 3.18x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 11 | ETH/USD | 1576.91 | 69.99 | -0.03% | 0.66x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 12 | OP/USD | 0.06518 | 69.46 | -0.08% | 0.69x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.8265 | 89.02 | +0.90% | 1.38x | 6153 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | LIGHTER/USD ⭐ | 2.325 | 85.17 | +2.01% | 1.01x | 7580 | STRONG 83/100 | HIGH 68/100 | Watch |
| 3 | USELESS/USD | 0.11098 | 82.72 | +1.06% | 7.18x | 3517 | STRONG 91/100 | HIGH 61/100 | Consider small entry |
| 4 | ENA/USD ⭐ | 0.1252 | 80.53 | +0.24% | 2.12x | 4134 | STRONG 100/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** UNI/USD, LIGHTER/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
