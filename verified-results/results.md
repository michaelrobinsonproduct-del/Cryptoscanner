# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T07:33:56.911658+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51276421959
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c71880959c761e76e2c600ba61dc757809a4dec8 (atomic ledger/results publication)
**Ledger generation:** 5125 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.838 | 73.786 | 56.969 | +0.93% | +0.36% | 7.78x | 8.7 | 2026-12-23T07:33:53.936773+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TRX/USD | 0.283845 | 57.656 | 43.755 | +0.31% | -0.22% | 4.77x | 1.4 | 2026-12-23T07:33:53.936773+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 3 | MON/USD | 0.00806 | 40.428 | 31.984 | +0.88% | +0.75% | 1.47x | 24.8 | 2026-12-23T07:33:53.936773+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.4864 | 39.956 | 37.270 | +0.43% | +0.32% | 1.11x | 6.1 | 2026-12-23T07:33:53.936773+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 4.0035 | 35.521 | 22.375 | +0.40% | +1.29% | 1.67x | 25.5 | 2026-12-23T07:33:53.936773+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | JTO/USD | 0.14955 | 32.788 | 38.344 | +1.50% | +0.56% | 0.17x | 6.7 | 2026-12-23T07:33:53.936773+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 56.969 | 29.838 | +0.36% | 7.78x |
| 2 | TRX/USD | 43.755 | 0.283845 | -0.22% | 4.77x |
| 3 | JTO/USD | 38.344 | 0.14955 | +0.56% | 0.17x |
| 4 | PEARL/USD | 37.270 | 1.4864 | +0.32% | 1.11x |
| 5 | MON/USD | 31.984 | 0.00806 | +0.75% | 1.47x |
| 6 | PIEVERSE/USD | 22.375 | 4.0035 | +1.29% | 1.67x |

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

- Persisted scans: 5125; predictions: 49745; observations: 3095377.
- Matured sampled outcomes across 1/6/24/48h: 146077; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1032 (sampled only; not a success-rate estimate).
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

**Writer:** 51276421959 · **Generation:** 5125 · **Legacy run:** 51276421959
**Main quote time:** 2026-12-23T07:33:56.911658+00:00 · **Legacy report time:** 2026-12-23T07:34:43.545319+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 29.838 | 73.79 | +0.36% | 7.78x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TRX/USD | 0.283845 | 57.66 | -0.22% | 4.77x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 3 | MON/USD ⭐ | 0.00806 | 40.43 | +0.75% | 1.47x | MODERATE 65/100 | HIGH 67/100 | Watch |
| 4 | PEARL/USD ⭐ | 1.4864 | 39.96 | +0.32% | 1.11x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 5 | PIEVERSE/USD ⭐ | 4.0035 | 35.52 | +1.29% | 1.67x | MODERATE 63/100 | VERY_HIGH 72/100 | Watch |
| 6 | JTO/USD | 0.14955 | 32.79 | +0.56% | 0.17x | MODERATE 46/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 29.838 | 58.05 | +0.36% | 7.78x | 9108 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 2 | ONDO/USD | 0.15741 | 49.81 | +2.06% | 3.46x | 15202 | STRONG 75/100 | HIGH 61/100 | Watch |
| 3 | PEARL/USD ⭐ | 1.4843 | 44.83 | +0.32% | 1.11x | 8964 | MODERATE 67/100 | HIGH 62/100 | Watch |
| 4 | MON/USD ⭐ | 0.00806 | 41.59 | +0.75% | 1.47x | 5417 | STRONG 71/100 | HIGH 61/100 | Watch |
| 5 | PIEVERSE/USD ⭐ | 4.0035 | 29.25 | +1.29% | 1.67x | 1978 | MODERATE 60/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** VVV/USD, MON/USD, PEARL/USD, PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
