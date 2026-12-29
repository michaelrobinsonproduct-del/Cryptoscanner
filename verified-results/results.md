# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T15:33:10.007470+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52552799664
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a0e95c84c970e731786f6d69799b77c8c28638b1 (atomic ledger/results publication)
**Ledger generation:** 5819 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PENGU/USD | 0.003452 | 94.708 | 78.555 | +8.86% | +0.23% | 2.53x | 8.7 | 2026-12-29T15:33:03.585112+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.095 | 86.020 | 88.822 | +7.34% | +0.48% | 0.48x | 6.3 | 2026-12-29T15:33:03.585112+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | STRK/USD | 0.05944 | 76.346 | 74.823 | +9.06% | +0.24% | 1.03x | 25.3 | 2026-12-29T15:33:03.585112+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | RIVER/USD | 1.5046 | 65.927 | 60.474 | +6.84% | +2.56% | 0.26x | 34.6 | 2026-12-29T15:33:03.585112+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | FIL/USD | 0.4434 | 65.580 | 66.935 | +5.87% | -0.32% | 1.02x | 11.3 | 2026-12-29T15:33:03.585112+00:00 | Not calibrated | WEAK 38/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | ZEC/USD | 836.19 | 59.599 | 68.066 | +2.35% | +0.03% | 0.14x | 6.7 | 2026-12-29T15:33:03.585112+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.2244 | 55.774 | 57.629 | +0.82% | +0.29% | 0.67x | 6.3 | 2026-12-29T15:33:03.585112+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | TRX/USD | 0.286274 | 55.769 | 41.419 | +0.70% | -0.13% | 3.98x | 1.5 | 2026-12-29T15:33:03.585112+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.10839 | 55.114 | 53.486 | +1.67% | -0.31% | 1.32x | 8.3 | 2026-12-29T15:33:03.585112+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 10 | VVV/USD | 37.037 | 53.760 | 55.989 | +0.87% | -0.29% | 0.92x | 10.3 | 2026-12-29T15:33:03.585112+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 11 | LTC/USD | 39.96 | 47.668 | 56.210 | +0.35% | +0.03% | 0.13x | 2.5 | 2026-12-29T15:33:03.585112+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XMR/USD | 395.32 | 44.843 | 45.805 | +0.54% | -0.13% | 0.97x | 9.4 | 2026-12-29T15:33:03.585112+00:00 | Not calibrated | WEAK 27/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 88.822 | 0.095 | +0.48% | 0.48x |
| 2 | PENGU/USD | 78.555 | 0.003452 | +0.23% | 2.53x |
| 3 | STRK/USD | 74.823 | 0.05944 | +0.24% | 1.03x |
| 4 | ZEC/USD | 68.066 | 836.19 | +0.03% | 0.14x |
| 5 | FIL/USD | 66.935 | 0.4434 | -0.32% | 1.02x |
| 6 | RIVER/USD | 60.474 | 1.5046 | +2.56% | 0.26x |
| 7 | NEAR/USD | 57.629 | 2.2244 | +0.29% | 0.67x |
| 8 | LTC/USD | 56.210 | 39.96 | +0.03% | 0.13x |
| 9 | VVV/USD | 55.989 | 37.037 | -0.29% | 0.92x |
| 10 | ALGO/USD | 53.486 | 0.10839 | -0.31% | 1.32x |
| 11 | XMR/USD | 45.805 | 395.32 | -0.13% | 0.97x |
| 12 | TRX/USD | 41.419 | 0.286274 | -0.13% | 3.98x |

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

- Persisted scans: 5819; predictions: 55899; observations: 3514108.
- Matured sampled outcomes across 1/6/24/48h: 170159; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52552799664 · **Generation:** 5819 · **Legacy run:** 52552799664
**Main quote time:** 2026-12-29T15:33:10.007470+00:00 · **Legacy report time:** 2026-12-29T15:33:42.147827+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD ⭐ | 0.003452 | 94.71 | +0.23% | 2.53x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD | 0.095 | 86.02 | +0.48% | 0.48x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 3 | STRK/USD ⭐ | 0.05944 | 76.35 | +0.24% | 1.03x | STRONG 73/100 | VERY_HIGH 74/100 | Watch |
| 4 | RIVER/USD | 1.5046 | 65.93 | +2.56% | 0.26x | MODERATE 53/100 | EXTREME 87/100 | Do nothing |
| 5 | FIL/USD | 0.4434 | 65.58 | -0.32% | 1.02x | WEAK 38/100 | EXTREME 86/100 | Do nothing |
| 6 | ZEC/USD | 836.19 | 59.60 | +0.03% | 0.14x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 7 | NEAR/USD | 2.2244 | 55.77 | +0.29% | 0.67x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 8 | TRX/USD | 0.286274 | 55.77 | -0.13% | 3.98x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | ALGO/USD | 0.10839 | 55.11 | -0.31% | 1.32x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 10 | VVV/USD | 37.037 | 53.76 | -0.29% | 0.92x | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing |
| 11 | LTC/USD | 39.96 | 47.67 | +0.03% | 0.13x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 12 | XMR/USD | 395.32 | 44.84 | -0.13% | 0.97x | WEAK 27/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD ⭐ | 0.003447 | 84.92 | +0.23% | 2.53x | 5421 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.05937 | 78.31 | +0.24% | 1.03x | 8138 | STRONG 79/100 | HIGH 68/100 | Watch |

**Same-run overlap:** PENGU/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
