# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T08:20:37.232948+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48743071721
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1aae950ea957b92c64034c171d2748bcd26bb165 (atomic ledger/results publication)
**Ledger generation:** 3775 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 0.7055 | 67.190 | 69.746 | +9.23% | +0.20% | 0.65x | 12.8 | 2026-12-11T08:20:29.808091+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 88/100 | Do nothing | WATCH |
| 2 | ALGO/USD | 0.09953 | 62.414 | 71.519 | +3.08% | -1.04% | 0.61x | 10.0 | 2026-12-11T08:20:29.808091+00:00 | Not calibrated | WEAK 31/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | SENT/USD | 0.023909 | 60.176 | 47.988 | +3.01% | +0.10% | 2.17x | 7.9 | 2026-12-11T08:20:29.808091+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 4 | GBP/USD | 1.29457 | 59.926 | 56.942 | +0.32% | +0.04% | 1.28x | 0.6 | 2026-12-11T08:20:29.808091+00:00 | Not calibrated | MODERATE 55/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XLM/USD | 0.120499 | 59.472 | 69.982 | +2.73% | -1.26% | 0.58x | 5.1 | 2026-12-11T08:20:29.808091+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 6 | TRX/USD | 0.269232 | 57.224 | 41.778 | +0.35% | +0.09% | 8.70x | 1.8 | 2026-12-11T08:20:29.808091+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XAUT/USD | 3691.5 | 56.489 | 41.001 | +0.94% | +0.10% | 6.70x | 1.1 | 2026-12-11T08:20:29.808091+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 8 | PIEVERSE/USD | 4.483 | 55.774 | 38.140 | +2.31% | +0.53% | 4.53x | 22.4 | 2026-12-11T08:20:29.808091+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | CAP/USD | 0.103027 | 52.581 | 55.119 | +2.71% | -0.13% | 0.81x | 6.1 | 2026-12-11T08:20:29.808091+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | SAPIEN/USD | 0.03403 | 52.234 | 47.603 | +3.43% | +1.58% | 0.67x | 14.7 | 2026-12-11T08:20:29.808091+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | AUD/USD | 0.65101 | 39.644 | 38.828 | +0.31% | -0.06% | 1.11x | 2.2 | 2026-12-11T08:20:29.808091+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | PAXG/USD | 3687.5 | 38.815 | 44.840 | +1.07% | +0.05% | 0.37x | 1.3 | 2026-12-11T08:20:29.808091+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 71.519 | 0.09953 | -1.04% | 0.61x |
| 2 | XLM/USD | 69.982 | 0.120499 | -1.26% | 0.58x |
| 3 | RIVER/USD | 69.746 | 0.7055 | +0.20% | 0.65x |
| 4 | GBP/USD | 56.942 | 1.29457 | +0.04% | 1.28x |
| 5 | CAP/USD | 55.119 | 0.103027 | -0.13% | 0.81x |
| 6 | SENT/USD | 47.988 | 0.023909 | +0.10% | 2.17x |
| 7 | SAPIEN/USD | 47.603 | 0.03403 | +1.58% | 0.67x |
| 8 | PAXG/USD | 44.840 | 3687.5 | +0.05% | 0.37x |
| 9 | TRX/USD | 41.778 | 0.269232 | +0.09% | 8.70x |
| 10 | XAUT/USD | 41.001 | 3691.5 | +0.10% | 6.70x |
| 11 | AUD/USD | 38.828 | 0.65101 | -0.06% | 1.11x |
| 12 | PIEVERSE/USD | 38.140 | 4.483 | +0.53% | 4.53x |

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

- Persisted scans: 3775; predictions: 35551; observations: 2285239.
- Matured sampled outcomes across 1/6/24/48h: 101294; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 691 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48743071721 · **Generation:** 3775 · **Legacy run:** 48743071721
**Main quote time:** 2026-12-11T08:20:37.232948+00:00 · **Legacy report time:** 2026-12-11T08:21:29.425619+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD | 0.7055 | 67.19 | +0.20% | 0.65x | MODERATE 49/100 | EXTREME 88/100 | Do nothing |
| 2 | ALGO/USD | 0.09953 | 62.41 | -1.04% | 0.61x | WEAK 31/100 | EXTREME 86/100 | Do nothing |
| 3 | SENT/USD ⭐ | 0.023909 | 60.18 | +0.10% | 2.17x | STRONG 85/100 | HIGH 67/100 | Watch |
| 4 | GBP/USD | 1.29457 | 59.93 | +0.04% | 1.28x | MODERATE 55/100 | HIGH 55/100 | Watch |
| 5 | XLM/USD | 0.120499 | 59.47 | -1.26% | 0.58x | WEAK 35/100 | VERY_HIGH 80/100 | Do nothing |
| 6 | TRX/USD ⭐ | 0.269232 | 57.22 | +0.09% | 8.70x | STRONG 84/100 | HIGH 55/100 | Watch |
| 7 | XAUT/USD ⭐ | 3691.5 | 56.49 | +0.10% | 6.70x | STRONG 83/100 | HIGH 60/100 | Watch |
| 8 | PIEVERSE/USD ⭐ | 4.483 | 55.77 | +0.53% | 4.53x | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 9 | CAP/USD | 0.103027 | 52.58 | -0.13% | 0.81x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 10 | SAPIEN/USD | 0.03403 | 52.23 | +1.58% | 0.67x | MODERATE 51/100 | EXTREME 88/100 | Do nothing |
| 11 | AUD/USD | 0.65101 | 39.64 | -0.06% | 1.11x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 12 | PAXG/USD | 3687.5 | 38.81 | +0.05% | 0.37x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.023953 | 65.92 | +0.10% | 2.17x | 3633 | STRONG 88/100 | HIGH 67/100 | Watch |
| 2 | XAUT/USD ⭐ | 3691.1 | 57.80 | +0.10% | 6.70x | 2749 | STRONG 84/100 | HIGH 60/100 | Watch |
| 3 | PIEVERSE/USD ⭐ | 4.483 | 54.31 | +0.53% | 4.53x | 1810 | STRONG 82/100 | VERY_HIGH 72/100 | Watch |
| 4 | TRX/USD ⭐ | 0.269488 | 49.72 | +0.09% | 8.70x | 4163 | STRONG 80/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SENT/USD, TRX/USD, XAUT/USD, PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
