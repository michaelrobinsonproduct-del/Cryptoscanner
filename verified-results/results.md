# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T18:17:47.737469+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52354899423
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b9aded318f7b7c62cd0c6eb1bfc9977ddbb3a3e8 (atomic ledger/results publication)
**Ledger generation:** 5696 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 1.4136 | 92.537 | 63.260 | +6.21% | +2.86% | 2.64x | 25.5 | 2026-12-28T18:17:44.588163+00:00 | Not calibrated | STRONG 91/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | VVV/USD | 34.577 | 92.413 | 96.388 | +7.43% | -1.46% | 1.33x | 7.2 | 2026-12-28T18:17:44.588163+00:00 | Not calibrated | MODERATE 66/100 | HIGH 65/100 | Do nothing | WATCH |
| 3 | ALGO/USD | 0.10414 | 68.754 | 50.914 | +1.89% | +0.57% | 3.75x | 9.6 | 2026-12-28T18:17:44.588163+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SKY/USD | 0.04428 | 47.560 | 32.334 | +0.52% | +0.05% | 3.15x | 9.0 | 2026-12-28T18:17:44.588163+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 5 | MON/USD | 0.00897 | 38.854 | 40.080 | +2.16% | +0.34% | 0.71x | 22.4 | 2026-12-28T18:17:44.588163+00:00 | Not calibrated | WEAK 39/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | DGAI/USD | 0.71526 | 38.774 | 38.422 | +0.33% | -0.08% | 1.08x | 14.4 | 2026-12-28T18:17:44.588163+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 96.388 | 34.577 | -1.46% | 1.33x |
| 2 | RIVER/USD | 63.260 | 1.4136 | +2.86% | 2.64x |
| 3 | ALGO/USD | 50.914 | 0.10414 | +0.57% | 3.75x |
| 4 | MON/USD | 40.080 | 0.00897 | +0.34% | 0.71x |
| 5 | DGAI/USD | 38.422 | 0.71526 | -0.08% | 1.08x |
| 6 | SKY/USD | 32.334 | 0.04428 | +0.05% | 3.15x |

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

- Persisted scans: 5696; predictions: 54621; observations: 3439712.
- Matured sampled outcomes across 1/6/24/48h: 166772; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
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

**Writer:** 52354899423 · **Generation:** 5696 · **Legacy run:** 52354899423
**Main quote time:** 2026-12-28T18:17:47.737469+00:00 · **Legacy report time:** 2026-12-28T18:18:22.733006+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.4136 | 92.54 | +2.86% | 2.64x | STRONG 100/100 | VERY_HIGH 72/100 | Watch |
| 2 | VVV/USD | 34.577 | 92.41 | -1.46% | 1.33x | MODERATE 66/100 | HIGH 65/100 | Do nothing |
| 3 | ALGO/USD ⭐ | 0.10414 | 68.75 | +0.57% | 3.75x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 4 | SKY/USD | 0.04428 | 47.56 | +0.05% | 3.15x | MODERATE 69/100 | HIGH 60/100 | Watch |
| 5 | MON/USD | 0.00897 | 38.85 | +0.34% | 0.71x | WEAK 39/100 | EXTREME 87/100 | Do nothing |
| 6 | DGAI/USD | 0.71526 | 38.77 | -0.08% | 1.08x | WEAK 24/100 | VERY_HIGH 74/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.4168 | 86.12 | +2.86% | 2.64x | 3344 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10414 | 61.86 | +0.57% | 3.75x | 5728 | STRONG 96/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** RIVER/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
