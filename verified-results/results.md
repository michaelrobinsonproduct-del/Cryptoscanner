# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T18:01:47.318683+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52353114394
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e3111e656a0ef0b4509394cff84aa4598f5cfcd4 (atomic ledger/results publication)
**Ledger generation:** 5695 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 35.315 | 112.765 | 93.623 | +9.72% | +0.83% | 11.52x | 12.8 | 2026-12-28T18:01:43.540386+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.10405 | 61.140 | 45.995 | +1.80% | +0.03% | 3.75x | 18.2 | 2026-12-28T18:01:43.540386+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SKY/USD | 0.04423 | 43.299 | 34.925 | +0.41% | +0.14% | 1.77x | 2.3 | 2026-12-28T18:01:43.540386+00:00 | Not calibrated | MODERATE 57/100 | HIGH 60/100 | Watch | WATCH |
| 4 | RIVER/USD | 1.3752 | 41.982 | 45.567 | +3.32% | -1.42% | 1.35x | 20.4 | 2026-12-28T18:01:43.540386+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | MON/USD | 0.00895 | 40.213 | 38.636 | +1.94% | +0.34% | 0.99x | 22.4 | 2026-12-28T18:01:43.540386+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.71486 | 31.165 | 30.440 | +0.27% | -0.08% | 1.11x | 29.5 | 2026-12-28T18:01:43.540386+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 93.623 | 35.315 | +0.83% | 11.52x |
| 2 | ALGO/USD | 45.995 | 0.10405 | +0.03% | 3.75x |
| 3 | RIVER/USD | 45.567 | 1.3752 | -1.42% | 1.35x |
| 4 | MON/USD | 38.636 | 0.00895 | +0.34% | 0.99x |
| 5 | SKY/USD | 34.925 | 0.04423 | +0.14% | 1.77x |
| 6 | DGAI/USD | 30.440 | 0.71486 | -0.08% | 1.11x |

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

- Persisted scans: 5695; predictions: 54615; observations: 3439107.
- Matured sampled outcomes across 1/6/24/48h: 166716; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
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

**Writer:** 52353114394 · **Generation:** 5695 · **Legacy run:** 52353114394
**Main quote time:** 2026-12-28T18:01:47.318683+00:00 · **Legacy report time:** 2026-12-28T18:02:12.075261+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 35.315 | 112.76 | +0.83% | 11.52x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ALGO/USD | 0.10405 | 61.14 | +0.03% | 3.75x | STRONG 71/100 | HIGH 61/100 | Watch |
| 3 | SKY/USD ⭐ | 0.04423 | 43.30 | +0.14% | 1.77x | MODERATE 67/100 | HIGH 60/100 | Watch |
| 4 | RIVER/USD | 1.3752 | 41.98 | -1.42% | 1.35x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | MON/USD | 0.00895 | 40.21 | +0.34% | 0.99x | WEAK 40/100 | VERY_HIGH 79/100 | Watch |
| 6 | DGAI/USD | 0.71486 | 31.16 | -0.08% | 1.11x | WEAK 16/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 35.359 | 96.90 | +0.83% | 11.52x | 8774 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SKY/USD ⭐ | 0.04425 | 34.29 | +0.14% | 1.77x | 3722 | MODERATE 62/100 | HIGH 60/100 | Watch |

**Same-run overlap:** VVV/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
