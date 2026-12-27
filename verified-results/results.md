# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T04:21:17.169478+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52055395760
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 33db2663eb06a42428a6d634eb3b7f9bb3662ef2 (atomic ledger/results publication)
**Ledger generation:** 5538 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03947 | 55.118 | 52.547 | +2.95% | +0.23% | 1.14x | 12.7 | 2026-12-27T04:21:11.986637+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ZEC/USD | 807.26 | 54.699 | 56.914 | +0.45% | +0.07% | 0.74x | 2.5 | 2026-12-27T04:21:11.986637+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | GWEI/USD | 0.017119 | 51.934 | 49.678 | +4.35% | +0.98% | 0.74x | 25.1 | 2026-12-27T04:21:11.986637+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | DGAI/USD | 0.69145 | 28.115 | 31.003 | +0.34% | -0.17% | 0.80x | 29.3 | 2026-12-27T04:21:11.986637+00:00 | Not calibrated | WEAK 9/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | STRK/USD | 0.06124 | 22.468 | 34.327 | +0.38% | -0.68% | 0.16x | 8.2 | 2026-12-27T04:21:11.986637+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 56.914 | 807.26 | +0.07% | 0.74x |
| 2 | NIGHT/USD | 52.547 | 0.03947 | +0.23% | 1.14x |
| 3 | GWEI/USD | 49.678 | 0.017119 | +0.98% | 0.74x |
| 4 | STRK/USD | 34.327 | 0.06124 | -0.68% | 0.16x |
| 5 | DGAI/USD | 31.003 | 0.69145 | -0.17% | 0.80x |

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

- Persisted scans: 5538; predictions: 53381; observations: 3344248.
- Matured sampled outcomes across 1/6/24/48h: 161860; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52055395760 · **Generation:** 5538 · **Legacy run:** 52055395760
**Main quote time:** 2026-12-27T04:21:17.169478+00:00 · **Legacy report time:** 2026-12-27T04:21:40.570361+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03947 | 55.12 | +0.23% | 1.14x | MODERATE 68/100 | HIGH 68/100 | Watch |
| 2 | ZEC/USD | 807.26 | 54.70 | +0.07% | 0.74x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 3 | GWEI/USD | 0.017119 | 51.93 | +0.98% | 0.74x | MODERATE 46/100 | EXTREME 87/100 | Do nothing |
| 4 | DGAI/USD | 0.69145 | 28.11 | -0.17% | 0.80x | WEAK 9/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | STRK/USD | 0.06124 | 22.47 | -0.68% | 0.16x | WEAK 16/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03945 | 62.95 | +0.23% | 1.14x | 20763 | STRONG 71/100 | HIGH 68/100 | Watch |
| 2 | XMR/USD | 389.74 | 49.04 | +0.18% | 2.98x | 10094 | STRONG 70/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
