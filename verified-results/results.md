# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T21:07:03.524524+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52385273184
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 98a966ccfaa1de3d92c177cba5ca344c792a6ac3 (atomic ledger/results publication)
**Ledger generation:** 5710 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 35.919 | 93.395 | 94.153 | +11.59% | +0.62% | 0.61x | 11.7 | 2026-12-28T21:06:58.299719+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.003471 | 92.968 | 60.392 | +3.74% | +3.52% | 73.67x | 23.1 | 2026-12-28T21:06:58.299719+00:00 | Not calibrated | STRONG 91/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 3 | MON/USD | 0.00927 | 64.133 | 67.345 | +5.58% | +0.65% | 0.35x | 21.6 | 2026-12-28T21:06:58.299719+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | ZEC/USD | 811.26 | 62.079 | 66.593 | +2.04% | +0.27% | 0.42x | 5.3 | 2026-12-28T21:06:58.299719+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.3749 | 55.751 | 49.010 | +2.29% | +0.59% | 1.38x | 5.8 | 2026-12-28T21:06:58.299719+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.1052 | 51.247 | 59.490 | +2.93% | +0.14% | 0.10x | 8.6 | 2026-12-28T21:06:58.299719+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03967 | 47.592 | 50.706 | +1.25% | +0.25% | 0.56x | 2.5 | 2026-12-28T21:06:58.299719+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | TRUMP/USD | 0.7473 | 39.878 | 45.097 | +2.10% | +0.68% | 0.14x | 4.0 | 2026-12-28T21:06:58.299719+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | DGAI/USD | 0.71662 | 37.063 | 35.936 | +0.52% | +0.27% | 0.98x | 22.2 | 2026-12-28T21:06:58.299719+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.153 | 35.919 | +0.62% | 0.61x |
| 2 | MON/USD | 67.345 | 0.00927 | +0.65% | 0.35x |
| 3 | ZEC/USD | 66.593 | 811.26 | +0.27% | 0.42x |
| 4 | PUMP/USD | 60.392 | 0.003471 | +3.52% | 73.67x |
| 5 | ALGO/USD | 59.490 | 0.1052 | +0.14% | 0.10x |
| 6 | NIGHT/USD | 50.706 | 0.03967 | +0.25% | 0.56x |
| 7 | PEARL/USD | 49.010 | 1.3749 | +0.59% | 1.38x |
| 8 | TRUMP/USD | 45.097 | 0.7473 | +0.68% | 0.14x |
| 9 | DGAI/USD | 35.936 | 0.71662 | +0.27% | 0.98x |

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

- Persisted scans: 5710; predictions: 54715; observations: 3448178.
- Matured sampled outcomes across 1/6/24/48h: 167092; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52385273184 · **Generation:** 5710 · **Legacy run:** 52385273184
**Main quote time:** 2026-12-28T21:07:03.524524+00:00 · **Legacy report time:** 2026-12-28T21:07:34.035566+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 35.919 | 93.39 | +0.62% | 0.61x | STRONG 72/100 | VERY_HIGH 76/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.003471 | 92.97 | +3.52% | 73.67x | STRONG 100/100 | VERY_HIGH 77/100 | Watch |
| 3 | MON/USD | 0.00927 | 64.13 | +0.65% | 0.35x | MODERATE 52/100 | VERY_HIGH 82/100 | Watch |
| 4 | ZEC/USD | 811.26 | 62.08 | +0.27% | 0.42x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 5 | PEARL/USD ⭐ | 1.3749 | 55.75 | +0.59% | 1.38x | STRONG 83/100 | HIGH 60/100 | Watch |
| 6 | ALGO/USD | 0.1052 | 51.25 | +0.14% | 0.10x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 7 | NIGHT/USD | 0.03967 | 47.59 | +0.25% | 0.56x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 8 | TRUMP/USD | 0.7473 | 39.88 | +0.68% | 0.14x | MODERATE 50/100 | VERY_HIGH 75/100 | Watch |
| 9 | DGAI/USD | 0.71662 | 37.06 | +0.27% | 0.98x | WEAK 39/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003472 | 92.70 | +3.52% | 73.67x | 6538 | STRONG 100/100 | VERY_HIGH 77/100 | Watch |
| 2 | PEARL/USD ⭐ | 1.3748 | 59.57 | +0.59% | 1.38x | 12199 | STRONG 85/100 | HIGH 60/100 | Watch |

**Same-run overlap:** PUMP/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
