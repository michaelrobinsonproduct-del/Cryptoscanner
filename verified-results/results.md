# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T18:24:43.658224+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52811629802
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b1af4de5e0f05e85b307876c9abb33a208a60951 (atomic ledger/results publication)
**Ledger generation:** 5970 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 942.91 | 105.866 | 98.727 | +9.03% | +0.09% | 1.67x | 2.5 | 2026-12-30T18:24:35.094115+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.4281 | 104.864 | 97.323 | +6.52% | -0.06% | 1.78x | 5.4 | 2026-12-30T18:24:35.094115+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | CC/USD | 0.09547 | 90.035 | 96.857 | +6.58% | -0.02% | 0.33x | 6.3 | 2026-12-30T18:24:35.094115+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | UNI/USD | 4.7175 | 85.442 | 83.314 | +4.53% | +0.17% | 1.13x | 6.8 | 2026-12-30T18:24:35.094115+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 5 | LIGHTER/USD | 2.296 | 82.909 | 67.909 | +4.41% | +0.00% | 2.79x | 13.1 | 2026-12-30T18:24:35.094115+00:00 | Not calibrated | STRONG 81/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PENGU/USD | 0.003471 | 78.193 | 83.422 | +5.92% | -0.40% | 0.68x | 8.6 | 2026-12-30T18:24:35.094115+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ETH/USD | 1558.35 | 77.916 | 64.648 | +1.44% | +0.06% | 2.30x | 0.9 | 2026-12-30T18:24:35.094115+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XBT/USD | 48364.6 | 75.091 | 59.969 | +0.71% | +0.02% | 3.08x | 0.0 | 2026-12-30T18:24:35.094115+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ENA/USD | 0.122 | 74.828 | 66.060 | +4.45% | -0.49% | 2.12x | 8.2 | 2026-12-30T18:24:35.094115+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ALGO/USD | 0.1183 | 74.626 | 80.322 | +4.10% | -1.19% | 1.03x | 6.8 | 2026-12-30T18:24:35.094115+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 11 | GENIUS/USD | 0.2252 | 73.274 | 67.503 | +8.95% | +1.49% | 0.83x | 17.7 | 2026-12-30T18:24:35.094115+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 12 | VVV/USD | 35.831 | 67.967 | 53.412 | +0.50% | +0.34% | 2.29x | 9.8 | 2026-12-30T18:24:35.094115+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 98.727 | 942.91 | +0.09% | 1.67x |
| 2 | NEAR/USD | 97.323 | 2.4281 | -0.06% | 1.78x |
| 3 | CC/USD | 96.857 | 0.09547 | -0.02% | 0.33x |
| 4 | PENGU/USD | 83.422 | 0.003471 | -0.40% | 0.68x |
| 5 | UNI/USD | 83.314 | 4.7175 | +0.17% | 1.13x |
| 6 | ALGO/USD | 80.322 | 0.1183 | -1.19% | 1.03x |
| 7 | LIGHTER/USD | 67.909 | 2.296 | +0.00% | 2.79x |
| 8 | GENIUS/USD | 67.503 | 0.2252 | +1.49% | 0.83x |
| 9 | ENA/USD | 66.060 | 0.122 | -0.49% | 2.12x |
| 10 | ETH/USD | 64.648 | 1558.35 | +0.06% | 2.30x |
| 11 | XBT/USD | 59.969 | 48364.6 | +0.02% | 3.08x |
| 12 | VVV/USD | 53.412 | 35.831 | +0.34% | 2.29x |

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

- Persisted scans: 5970; predictions: 57670; observations: 3605374.
- Matured sampled outcomes across 1/6/24/48h: 176081; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1172 (sampled only; not a success-rate estimate).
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

**Writer:** 52811629802 · **Generation:** 5970 · **Legacy run:** 52811629802
**Main quote time:** 2026-12-30T18:24:43.658224+00:00 · **Legacy report time:** 2026-12-30T18:25:17.034811+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 942.91 | 105.87 | +0.09% | 1.67x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD | 2.4281 | 104.86 | -0.06% | 1.78x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | CC/USD | 0.09547 | 90.04 | -0.02% | 0.33x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 4 | UNI/USD ⭐ | 4.7175 | 85.44 | +0.17% | 1.13x | STRONG 78/100 | HIGH 62/100 | Watch |
| 5 | LIGHTER/USD ⭐ | 2.296 | 82.91 | +0.00% | 2.79x | STRONG 91/100 | HIGH 61/100 | Watch |
| 6 | PENGU/USD | 0.003471 | 78.19 | -0.40% | 0.68x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 7 | ETH/USD ⭐ | 1558.35 | 77.92 | +0.06% | 2.30x | STRONG 94/100 | HIGH 55/100 | Watch |
| 8 | XBT/USD | 48364.6 | 75.09 | +0.02% | 3.08x | STRONG 83/100 | HIGH 55/100 | Watch |
| 9 | ENA/USD | 0.122 | 74.83 | -0.49% | 2.12x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 10 | ALGO/USD | 0.1183 | 74.63 | -1.19% | 1.03x | MODERATE 47/100 | VERY_HIGH 72/100 | Watch |
| 11 | GENIUS/USD | 0.2252 | 73.27 | +1.49% | 0.83x | MODERATE 62/100 | VERY_HIGH 80/100 | Watch |
| 12 | VVV/USD | 35.831 | 67.97 | +0.34% | 2.29x | STRONG 89/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 942.52 | 92.52 | +0.19% | 1.74x | 51329 | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | LIGHTER/USD ⭐ | 2.309 | 88.04 | +0.66% | 2.97x | 6497 | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 3 | UNI/USD ⭐ | 4.7216 | 88.03 | +0.50% | 1.38x | 7052 | STRONG 99/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD ⭐ | 1557.27 | 69.75 | +0.20% | 1.21x | 40077 | STRONG 70/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, UNI/USD, LIGHTER/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
