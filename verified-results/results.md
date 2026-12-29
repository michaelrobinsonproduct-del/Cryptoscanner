# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T15:43:12.954155+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52554685812
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fb5be72f454a2586e10d978ad9b6b0e3f5674827 (atomic ledger/results publication)
**Ledger generation:** 5820 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.05897 | 96.328 | 78.216 | +8.20% | +0.62% | 2.82x | 18.7 | 2026-12-29T15:43:03.382186+00:00 | Not calibrated | STRONG 98/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | PENGU/USD | 0.003389 | 87.798 | 78.526 | +6.87% | -1.15% | 3.13x | 8.8 | 2026-12-29T15:43:03.382186+00:00 | Not calibrated | STRONG 74/100 | HIGH 65/100 | Watch | WATCH |
| 3 | CC/USD | 0.09498 | 85.522 | 90.460 | +7.32% | +0.08% | 0.46x | 3.2 | 2026-12-29T15:43:03.382186+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ZEC/USD | 841.43 | 81.797 | 73.111 | +2.99% | +1.75% | 0.99x | 5.6 | 2026-12-29T15:43:03.382186+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 5 | CAP/USD | 0.104655 | 64.923 | 65.001 | +4.88% | +0.72% | 0.63x | 5.0 | 2026-12-29T15:43:03.382186+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.10753 | 61.289 | 47.581 | +0.86% | -0.26% | 3.91x | 9.3 | 2026-12-29T15:43:03.382186+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 7 | VVV/USD | 36.955 | 58.864 | 55.359 | +0.65% | -0.64% | 1.67x | 8.4 | 2026-12-29T15:43:03.382186+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 8 | FIL/USD | 0.4406 | 58.829 | 64.486 | +5.21% | -0.14% | 0.50x | 6.8 | 2026-12-29T15:43:03.382186+00:00 | Not calibrated | WEAK 34/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | NEAR/USD | 2.2236 | 58.163 | 56.922 | +0.79% | +0.55% | 0.85x | 7.2 | 2026-12-29T15:43:03.382186+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 10 | DASH/USD | 29.62 | 51.580 | 46.931 | +2.82% | +1.08% | 0.93x | 11.5 | 2026-12-29T15:43:03.382186+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | SEI/USD | 0.02935 | 50.503 | 33.622 | +0.58% | +0.38% | 2.73x | 3.4 | 2026-12-29T15:43:03.382186+00:00 | Not calibrated | STRONG 80/100 | HIGH 67/100 | Watch | WATCH |
| 12 | XMR/USD | 395.42 | 44.408 | 47.606 | +0.56% | +0.40% | 0.48x | 6.1 | 2026-12-29T15:43:03.382186+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 90.460 | 0.09498 | +0.08% | 0.46x |
| 2 | PENGU/USD | 78.526 | 0.003389 | -1.15% | 3.13x |
| 3 | STRK/USD | 78.216 | 0.05897 | +0.62% | 2.82x |
| 4 | ZEC/USD | 73.111 | 841.43 | +1.75% | 0.99x |
| 5 | CAP/USD | 65.001 | 0.104655 | +0.72% | 0.63x |
| 6 | FIL/USD | 64.486 | 0.4406 | -0.14% | 0.50x |
| 7 | NEAR/USD | 56.922 | 2.2236 | +0.55% | 0.85x |
| 8 | VVV/USD | 55.359 | 36.955 | -0.64% | 1.67x |
| 9 | XMR/USD | 47.606 | 395.42 | +0.40% | 0.48x |
| 10 | ALGO/USD | 47.581 | 0.10753 | -0.26% | 3.91x |
| 11 | DASH/USD | 46.931 | 29.62 | +1.08% | 0.93x |
| 12 | SEI/USD | 33.622 | 0.02935 | +0.38% | 2.73x |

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

- Persisted scans: 5820; predictions: 55911; observations: 3514713.
- Matured sampled outcomes across 1/6/24/48h: 170190; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52554685812 · **Generation:** 5820 · **Legacy run:** 52554685812
**Main quote time:** 2026-12-29T15:43:12.954155+00:00 · **Legacy report time:** 2026-12-29T15:43:49.967000+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.05897 | 96.33 | +0.62% | 2.82x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | PENGU/USD | 0.003389 | 87.80 | -1.15% | 3.13x | STRONG 74/100 | HIGH 65/100 | Watch |
| 3 | CC/USD | 0.09498 | 85.52 | +0.08% | 0.46x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 4 | ZEC/USD | 841.43 | 81.80 | +1.75% | 0.99x | STRONG 71/100 | HIGH 62/100 | Watch |
| 5 | CAP/USD | 0.104655 | 64.92 | +0.72% | 0.63x | MODERATE 62/100 | VERY_HIGH 75/100 | Watch |
| 6 | ALGO/USD | 0.10753 | 61.29 | -0.26% | 3.91x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 7 | VVV/USD | 36.955 | 58.86 | -0.64% | 1.67x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 8 | FIL/USD | 0.4406 | 58.83 | -0.14% | 0.50x | WEAK 34/100 | EXTREME 88/100 | Do nothing |
| 9 | NEAR/USD | 2.2236 | 58.16 | +0.55% | 0.85x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 10 | DASH/USD | 29.62 | 51.58 | +1.08% | 0.93x | MODERATE 51/100 | VERY_HIGH 73/100 | Watch |
| 11 | SEI/USD | 0.02935 | 50.50 | +0.38% | 2.73x | STRONG 80/100 | HIGH 67/100 | Watch |
| 12 | XMR/USD | 395.42 | 44.41 | +0.40% | 0.48x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.05896 | 86.71 | +0.62% | 2.82x | 8301 | STRONG 98/100 | HIGH 67/100 | Consider small entry |
| 2 | RIVER/USD | 1.5641 | 84.45 | +4.13% | 2.19x | 3512 | STRONG 82/100 | EXTREME 92/100 | Do nothing |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
