# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T07:27:29.078186+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52701975708
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a934501d1847a908caccf5fb3eabc33954a83a01 (atomic ledger/results publication)
**Ledger generation:** 5912 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06302 | 103.221 | 87.983 | +7.40% | +0.05% | 3.19x | 11.1 | 2026-12-30T07:27:22.921271+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 933.89 | 102.030 | 98.125 | +7.98% | +0.50% | 1.14x | 3.7 | 2026-12-30T07:27:22.921271+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 3 | PENGU/USD | 0.003609 | 101.439 | 90.755 | +10.13% | +0.19% | 1.97x | 5.5 | 2026-12-30T07:27:22.921271+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04423 | 91.403 | 91.631 | +8.38% | +0.62% | 0.67x | 6.8 | 2026-12-30T07:27:22.921271+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | CC/USD | 0.09706 | 88.608 | 96.128 | +8.35% | -0.50% | 0.50x | 7.2 | 2026-12-30T07:27:22.921271+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | DASH/USD | 31.628 | 75.304 | 67.007 | +8.30% | +1.64% | 1.01x | 34.4 | 2026-12-30T07:27:22.921271+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | ETH/USD | 1566.64 | 64.993 | 68.843 | +1.98% | +0.15% | 0.54x | 0.1 | 2026-12-30T07:27:22.921271+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5538 | 61.364 | 53.899 | +0.98% | +0.16% | 1.67x | 1.8 | 2026-12-30T07:27:22.921271+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XBT/USD | 48500.2 | 58.281 | 61.946 | +0.99% | -0.03% | 0.65x | 0.0 | 2026-12-30T07:27:22.921271+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | NEAR/USD | 2.3169 | 57.208 | 63.678 | +1.64% | -0.02% | 0.36x | 5.6 | 2026-12-30T07:27:22.921271+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | VVV/USD | 36.212 | 56.444 | 61.953 | +1.56% | -0.18% | 0.54x | 8.0 | 2026-12-30T07:27:22.921271+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | SOL/USD | 59.84 | 53.781 | 60.539 | +0.91% | +0.02% | 0.32x | 1.7 | 2026-12-30T07:27:22.921271+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 98.125 | 933.89 | +0.50% | 1.14x |
| 2 | CC/USD | 96.128 | 0.09706 | -0.50% | 0.50x |
| 3 | NIGHT/USD | 91.631 | 0.04423 | +0.62% | 0.67x |
| 4 | PENGU/USD | 90.755 | 0.003609 | +0.19% | 1.97x |
| 5 | STRK/USD | 87.983 | 0.06302 | +0.05% | 3.19x |
| 6 | ETH/USD | 68.843 | 1566.64 | +0.15% | 0.54x |
| 7 | DASH/USD | 67.007 | 31.628 | +1.64% | 1.01x |
| 8 | NEAR/USD | 63.678 | 2.3169 | -0.02% | 0.36x |
| 9 | VVV/USD | 61.953 | 36.212 | -0.18% | 0.54x |
| 10 | XBT/USD | 61.946 | 48500.2 | -0.03% | 0.65x |
| 11 | SOL/USD | 60.539 | 59.84 | +0.02% | 0.32x |
| 12 | SUI/USD | 53.899 | 0.5538 | +0.16% | 1.67x |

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

- Persisted scans: 5912; predictions: 56974; observations: 3570325.
- Matured sampled outcomes across 1/6/24/48h: 173629; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1164 (sampled only; not a success-rate estimate).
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

**Writer:** 52701975708 · **Generation:** 5912 · **Legacy run:** 52701975708
**Main quote time:** 2026-12-30T07:27:29.078186+00:00 · **Legacy report time:** 2026-12-30T07:28:16.151247+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.06302 | 103.22 | +0.05% | 3.19x | STRONG 90/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD ⭐ | 933.89 | 102.03 | +0.50% | 1.14x | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | PENGU/USD ⭐ | 0.003609 | 101.44 | +0.19% | 1.97x | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | NIGHT/USD | 0.04423 | 91.40 | +0.62% | 0.67x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 5 | CC/USD | 0.09706 | 88.61 | -0.50% | 0.50x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 6 | DASH/USD ⭐ | 31.628 | 75.30 | +1.64% | 1.01x | STRONG 73/100 | VERY_HIGH 74/100 | Watch |
| 7 | ETH/USD | 1566.64 | 64.99 | +0.15% | 0.54x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 8 | SUI/USD | 0.5538 | 61.36 | +0.16% | 1.67x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 9 | XBT/USD | 48500.2 | 58.28 | -0.03% | 0.65x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | NEAR/USD | 2.3169 | 57.21 | -0.02% | 0.36x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | VVV/USD | 36.212 | 56.44 | -0.18% | 0.54x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | SOL/USD | 59.84 | 53.78 | +0.02% | 0.32x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 934.28 | 94.56 | +0.50% | 1.14x | 57551 | STRONG 92/100 | HIGH 62/100 | Watch |
| 2 | PENGU/USD ⭐ | 0.003616 | 85.61 | +0.19% | 1.97x | 10784 | STRONG 88/100 | HIGH 55/100 | Watch |
| 3 | DASH/USD ⭐ | 31.639 | 80.50 | +1.64% | 1.01x | 2689 | STRONG 80/100 | HIGH 68/100 | Watch |
| 4 | BASED/USD | 0.0628 | 74.93 | +0.46% | 1.44x | 2883 | STRONG 77/100 | HIGH 66/100 | Watch |

**Same-run overlap:** ZEC/USD, PENGU/USD, DASH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
