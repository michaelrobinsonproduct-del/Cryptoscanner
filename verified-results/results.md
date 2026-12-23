# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T00:19:08.897250+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51206030283
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a39d28f691ab4136dbb42ad7ebdcf617933f439a (atomic ledger/results publication)
**Ledger generation:** 5086 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 598; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.11368 | 51.598 | 36.686 | +0.40% | -0.02% | 17.35x | 26.4 | 2026-12-23T00:19:00.969050+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.11076 | 49.988 | 55.440 | +0.77% | +0.70% | 0.10x | 9.9 | 2026-12-23T00:19:00.969050+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XPL/USD | 0.02427 | 48.660 | 29.335 | +0.29% | +0.86% | 6.34x | 8.2 | 2026-12-23T00:19:00.969050+00:00 | Not calibrated | STRONG 79/100 | HIGH 67/100 | Watch | WATCH |
| 4 | PONS/USD | 0.1353 | 48.158 | 33.902 | +0.82% | -0.15% | 5.56x | 7.4 | 2026-12-23T00:19:00.969050+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 5 | WLD/USD | 0.2504 | 35.978 | 37.388 | +0.52% | +1.08% | 0.32x | 12.0 | 2026-12-23T00:19:00.969050+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | PROS/USD | 0.6202 | 35.047 | 34.388 | +1.32% | +0.83% | 0.65x | 12.9 | 2026-12-23T00:19:00.969050+00:00 | Not calibrated | WEAK 43/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | MON/USD | 0.00803 | 30.598 | 34.521 | +0.50% | +0.63% | 0.29x | 12.5 | 2026-12-23T00:19:00.969050+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | DCR/USD | 7.515 | 27.149 | 27.089 | +0.29% | +0.39% | 0.81x | 12.0 | 2026-12-23T00:19:00.969050+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 9 | PIEVERSE/USD | 4.0028 | 26.911 | 26.650 | +0.38% | +0.76% | 0.65x | 17.5 | 2026-12-23T00:19:00.969050+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 55.440 | 0.11076 | +0.70% | 0.10x |
| 2 | WLD/USD | 37.388 | 0.2504 | +1.08% | 0.32x |
| 3 | USELESS/USD | 36.686 | 0.11368 | -0.02% | 17.35x |
| 4 | MON/USD | 34.521 | 0.00803 | +0.63% | 0.29x |
| 5 | PROS/USD | 34.388 | 0.6202 | +0.83% | 0.65x |
| 6 | PONS/USD | 33.902 | 0.1353 | -0.15% | 5.56x |
| 7 | XPL/USD | 29.335 | 0.02427 | +0.86% | 6.34x |
| 8 | DCR/USD | 27.089 | 7.515 | +0.39% | 0.81x |
| 9 | PIEVERSE/USD | 26.650 | 4.0028 | +0.76% | 0.65x |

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

- Persisted scans: 5086; predictions: 49646; observations: 3071969.
- Matured sampled outcomes across 1/6/24/48h: 144956; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1011 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51206030283 · **Generation:** 5086 · **Legacy run:** 51206030283
**Main quote time:** 2026-12-23T00:19:08.897250+00:00 · **Legacy report time:** 2026-12-23T00:20:02.547362+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.11368 | 51.60 | -0.02% | 17.35x | MODERATE 46/100 | VERY_HIGH 73/100 | Watch |
| 2 | ALGO/USD | 0.11076 | 49.99 | +0.70% | 0.10x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 3 | XPL/USD | 0.02427 | 48.66 | +0.86% | 6.34x | STRONG 79/100 | HIGH 67/100 | Watch |
| 4 | PONS/USD | 0.1353 | 48.16 | -0.15% | 5.56x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 5 | WLD/USD | 0.2504 | 35.98 | +1.08% | 0.32x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 6 | PROS/USD | 0.6202 | 35.05 | +0.83% | 0.65x | WEAK 43/100 | EXTREME 88/100 | Do nothing |
| 7 | MON/USD | 0.00803 | 30.60 | +0.63% | 0.29x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 8 | DCR/USD | 7.515 | 27.15 | +0.39% | 0.81x | WEAK 39/100 | VERY_HIGH 80/100 | Watch |
| 9 | PIEVERSE/USD | 4.0028 | 26.91 | +0.76% | 0.65x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRX/USD | 0.28326 | 45.61 | +0.08% | 2.17x | 5159 | MODERATE 68/100 | HIGH 55/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
