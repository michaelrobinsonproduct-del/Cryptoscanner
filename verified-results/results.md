# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T22:43:53.524995+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52181966210
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 43cfc50d49bce03151f0481744f89a23affb9623 (atomic ledger/results publication)
**Ledger generation:** 5613 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.00338 | 87.861 | 78.592 | +8.02% | -0.24% | 2.05x | 8.9 | 2026-12-27T22:43:48.511081+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XMR/USD | 400.69 | 69.142 | 75.333 | +2.98% | -0.98% | 0.87x | 1.0 | 2026-12-27T22:43:48.511081+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.71449 | 65.244 | 65.417 | +3.69% | -0.08% | 1.02x | 6.7 | 2026-12-27T22:43:48.511081+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 4 | RIVER/USD | 1.3274 | 64.556 | 71.790 | +9.70% | -1.69% | 1.12x | 11.3 | 2026-12-27T22:43:48.511081+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 5 | XBT/USD | 49429.6 | 64.051 | 56.857 | +0.27% | -0.24% | 1.84x | 0.0 | 2026-12-27T22:43:48.511081+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.0396 | 62.169 | 66.804 | +3.29% | -0.35% | 0.71x | 2.5 | 2026-12-27T22:43:48.511081+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | EUL/USD | 0.7043 | 41.964 | 37.743 | +0.97% | -0.18% | 1.51x | 1.4 | 2026-12-27T22:43:48.511081+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 78.592 | 0.00338 | -0.24% | 2.05x |
| 2 | XMR/USD | 75.333 | 400.69 | -0.98% | 0.87x |
| 3 | RIVER/USD | 71.790 | 1.3274 | -1.69% | 1.12x |
| 4 | NIGHT/USD | 66.804 | 0.0396 | -0.35% | 0.71x |
| 5 | DGAI/USD | 65.417 | 0.71449 | -0.08% | 1.02x |
| 6 | XBT/USD | 56.857 | 49429.6 | -0.24% | 1.84x |
| 7 | EUL/USD | 37.743 | 0.7043 | -0.18% | 1.51x |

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

- Persisted scans: 5613; predictions: 54217; observations: 3389547.
- Matured sampled outcomes across 1/6/24/48h: 164555; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52181966210 · **Generation:** 5613 · **Legacy run:** 52181966210
**Main quote time:** 2026-12-27T22:43:53.524995+00:00 · **Legacy report time:** 2026-12-27T22:44:24.649146+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.00338 | 87.86 | -0.24% | 2.05x | STRONG 74/100 | HIGH 61/100 | Watch |
| 2 | XMR/USD | 400.69 | 69.14 | -0.98% | 0.87x | WEAK 40/100 | HIGH 68/100 | Watch |
| 3 | DGAI/USD | 0.71449 | 65.24 | -0.08% | 1.02x | WEAK 43/100 | HIGH 68/100 | Watch |
| 4 | RIVER/USD | 1.3274 | 64.56 | -1.69% | 1.12x | WEAK 37/100 | VERY_HIGH 83/100 | Do nothing |
| 5 | XBT/USD | 49429.6 | 64.05 | -0.24% | 1.84x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 6 | NIGHT/USD | 0.0396 | 62.17 | -0.35% | 0.71x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 7 | EUL/USD | 0.7043 | 41.96 | -0.18% | 1.51x | WEAK 41/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
