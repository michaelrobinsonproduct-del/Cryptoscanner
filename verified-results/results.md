# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T23:47:41.566459+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53217598454
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6bf24c9538b330ab1764aaa4294d81ea024c69e0 (atomic ledger/results publication)
**Ledger generation:** 6196 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | QNT/USD | 120.33 | 96.524 | 87.972 | +5.30% | +0.77% | 1.47x | 8.3 | 2027-01-01T23:47:35.176615+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Watch | WATCH |
| 2 | VVV/USD | 36.371 | 87.665 | 83.094 | +4.70% | +0.46% | 1.23x | 9.6 | 2027-01-01T23:47:35.176615+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.5889 | 74.083 | 78.359 | +3.67% | +0.71% | 0.21x | 4.6 | 2027-01-01T23:47:35.176615+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | TURBO/USD | 0.0005881 | 65.796 | 59.318 | +10.67% | +2.07% | 0.61x | 37.5 | 2027-01-01T23:47:35.176615+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | PEARL/USD | 1.4265 | 64.737 | 48.084 | +1.89% | +0.33% | 7.17x | 1.4 | 2027-01-01T23:47:35.176615+00:00 | Not calibrated | STRONG 87/100 | HIGH 60/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.75315 | 62.964 | 64.797 | +3.26% | -0.16% | 0.89x | 5.4 | 2027-01-01T23:47:35.176615+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 7 | MON/USD | 0.00878 | 59.152 | 38.998 | +1.39% | +1.03% | 3.21x | 11.4 | 2027-01-01T23:47:35.176615+00:00 | Not calibrated | STRONG 80/100 | HIGH 66/100 | Watch | WATCH |
| 8 | ENA/USD | 0.1235 | 45.243 | 49.431 | +1.06% | +0.49% | 0.34x | 8.1 | 2027-01-01T23:47:35.176615+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.04074 | 35.612 | 37.601 | +0.42% | +0.34% | 0.63x | 2.5 | 2027-01-01T23:47:35.176615+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | SKY/USD | 0.0428 | 33.509 | 36.372 | +1.30% | +0.52% | 0.46x | 9.4 | 2027-01-01T23:47:35.176615+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | ONDO/USD | 0.13512 | 30.841 | 35.027 | +0.58% | +0.60% | 0.28x | 6.7 | 2027-01-01T23:47:35.176615+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | GRASS/USD | 0.3397 | 30.182 | 34.333 | +1.19% | +0.15% | 0.51x | 11.8 | 2027-01-01T23:47:35.176615+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | QNT/USD | 87.972 | 120.33 | +0.77% | 1.47x |
| 2 | VVV/USD | 83.094 | 36.371 | +0.46% | 1.23x |
| 3 | NEAR/USD | 78.359 | 2.5889 | +0.71% | 0.21x |
| 4 | DGAI/USD | 64.797 | 0.75315 | -0.16% | 0.89x |
| 5 | TURBO/USD | 59.318 | 0.0005881 | +2.07% | 0.61x |
| 6 | ENA/USD | 49.431 | 0.1235 | +0.49% | 0.34x |
| 7 | PEARL/USD | 48.084 | 1.4265 | +0.33% | 7.17x |
| 8 | MON/USD | 38.998 | 0.00878 | +1.03% | 3.21x |
| 9 | NIGHT/USD | 37.601 | 0.04074 | +0.34% | 0.63x |
| 10 | SKY/USD | 36.372 | 0.0428 | +0.52% | 0.46x |
| 11 | ONDO/USD | 35.027 | 0.13512 | +0.60% | 0.28x |
| 12 | GRASS/USD | 34.333 | 0.3397 | +0.15% | 0.51x |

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

- Persisted scans: 6196; predictions: 60235; observations: 3742215.
- Matured sampled outcomes across 1/6/24/48h: 187679; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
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

**Writer:** 53217598454 · **Generation:** 6196 · **Legacy run:** 53217598454
**Main quote time:** 2027-01-01T23:47:41.566459+00:00 · **Legacy report time:** 2027-01-01T23:48:33.194693+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 120.33 | 96.52 | +0.77% | 1.47x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | VVV/USD ⭐ | 36.371 | 87.66 | +0.46% | 1.23x | STRONG 89/100 | HIGH 62/100 | Watch |
| 3 | NEAR/USD | 2.5889 | 74.08 | +0.71% | 0.21x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 4 | TURBO/USD | 0.0005881 | 65.80 | +2.07% | 0.61x | MODERATE 48/100 | EXTREME 87/100 | Do nothing |
| 5 | PEARL/USD ⭐ | 1.4265 | 64.74 | +0.33% | 7.17x | STRONG 97/100 | HIGH 60/100 | Consider small entry |
| 6 | DGAI/USD | 0.75315 | 62.96 | -0.16% | 0.89x | WEAK 36/100 | HIGH 68/100 | Watch |
| 7 | MON/USD ⭐ | 0.00878 | 59.15 | +1.03% | 3.21x | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 8 | ENA/USD | 0.1235 | 45.24 | +0.49% | 0.34x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 9 | NIGHT/USD | 0.04074 | 35.61 | +0.34% | 0.63x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |
| 10 | SKY/USD | 0.0428 | 33.51 | +0.52% | 0.46x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |
| 11 | ONDO/USD | 0.13512 | 30.84 | +0.60% | 0.28x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |
| 12 | GRASS/USD | 0.3397 | 30.18 | +0.15% | 0.51x | WEAK 30/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 120.29 | 89.19 | +0.77% | 1.47x | 9530 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | FARTCOIN/USD | 0.06755 | 87.91 | +0.92% | 1.03x | 7535 | STRONG 74/100 | HIGH 68/100 | Watch |
| 3 | VVV/USD ⭐ | 36.432 | 87.28 | +0.46% | 1.23x | 12707 | STRONG 89/100 | HIGH 62/100 | Watch |
| 4 | PEARL/USD ⭐ | 1.4288 | 64.19 | +0.33% | 7.17x | 6797 | STRONG 97/100 | HIGH 60/100 | Consider small entry |
| 5 | MON/USD ⭐ | 0.0088 | 55.50 | +1.03% | 3.21x | 3501 | STRONG 88/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** QNT/USD, VVV/USD, PEARL/USD, MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
