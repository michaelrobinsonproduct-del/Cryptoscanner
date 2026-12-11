# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T13:10:34.103372+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48788424065
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a0c7a94f26fd73ed1f10493b14133d75837af3d8 (atomic ledger/results publication)
**Ledger generation:** 3795 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GRASS/USD | 0.3239 | 98.522 | 74.292 | +6.58% | +1.85% | 6.10x | 21.7 | 2026-12-11T13:10:25.661524+00:00 | Not calibrated | STRONG 94/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | LTC/USD | 37.21 | 82.867 | 73.891 | +3.27% | +0.03% | 1.88x | 8.1 | 2026-12-11T13:10:25.661524+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ENA/USD | 0.0967 | 80.479 | 65.479 | +4.09% | +0.00% | 8.69x | 10.4 | 2026-12-11T13:10:25.661524+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SENT/USD | 0.024753 | 79.544 | 72.420 | +6.65% | +1.28% | 1.07x | 6.9 | 2026-12-11T13:10:25.661524+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | XLM/USD | 0.11954 | 73.449 | 63.111 | +1.92% | -0.64% | 2.35x | 2.6 | 2026-12-11T13:10:25.661524+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 6 | DOT/USD | 0.5512 | 70.904 | 56.629 | +3.40% | -0.14% | 3.00x | 1.8 | 2026-12-11T13:10:25.661524+00:00 | Not calibrated | MODERATE 65/100 | HIGH 66/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.6291 | 67.428 | 55.528 | +0.40% | -0.62% | 3.09x | 4.6 | 2026-12-11T13:10:25.661524+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 8 | GBP/USD | 1.29557 | 62.300 | 57.523 | +0.40% | -0.04% | 1.50x | 0.5 | 2026-12-11T13:10:25.661524+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 9 | PIEVERSE/USD | 4.6779 | 60.648 | 68.567 | +6.76% | -0.10% | 0.26x | 18.8 | 2026-12-11T13:10:25.661524+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | BILL/USD | 0.0039 | 60.103 | 65.198 | +5.98% | -0.54% | 0.76x | 15.4 | 2026-12-11T13:10:25.661524+00:00 | Not calibrated | WEAK 30/100 | EXTREME 86/100 | Do nothing | WATCH |
| 11 | ALGO/USD | 0.09884 | 58.343 | 65.967 | +2.36% | +0.04% | 0.22x | 11.1 | 2026-12-11T13:10:25.661524+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | TRX/USD | 0.269348 | 57.425 | 42.799 | +0.39% | -0.07% | 10.24x | 1.7 | 2026-12-11T13:10:25.661524+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GRASS/USD | 74.292 | 0.3239 | +1.85% | 6.10x |
| 2 | LTC/USD | 73.891 | 37.21 | +0.03% | 1.88x |
| 3 | SENT/USD | 72.420 | 0.024753 | +1.28% | 1.07x |
| 4 | PIEVERSE/USD | 68.567 | 4.6779 | -0.10% | 0.26x |
| 5 | ALGO/USD | 65.967 | 0.09884 | +0.04% | 0.22x |
| 6 | ENA/USD | 65.479 | 0.0967 | +0.00% | 8.69x |
| 7 | BILL/USD | 65.198 | 0.0039 | -0.54% | 0.76x |
| 8 | XLM/USD | 63.111 | 0.11954 | -0.64% | 2.35x |
| 9 | GBP/USD | 57.523 | 1.29557 | -0.04% | 1.50x |
| 10 | DOT/USD | 56.629 | 0.5512 | -0.14% | 3.00x |
| 11 | NEAR/USD | 55.528 | 2.6291 | -0.62% | 3.09x |
| 12 | TRX/USD | 42.799 | 0.269348 | -0.07% | 10.24x |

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

- Persisted scans: 3795; predictions: 35791; observations: 2297163.
- Matured sampled outcomes across 1/6/24/48h: 102331; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 703 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48788424065 · **Generation:** 3795 · **Legacy run:** 48788424065
**Main quote time:** 2026-12-11T13:10:34.103372+00:00 · **Legacy report time:** 2026-12-11T13:11:09.208943+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3239 | 98.52 | +1.85% | 6.10x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | LTC/USD | 37.21 | 82.87 | +0.03% | 1.88x | STRONG 76/100 | HIGH 55/100 | Watch |
| 3 | ENA/USD | 0.0967 | 80.48 | +0.00% | 8.69x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | SENT/USD ⭐ | 0.024753 | 79.54 | +1.28% | 1.07x | STRONG 85/100 | VERY_HIGH 74/100 | Watch |
| 5 | XLM/USD | 0.11954 | 73.45 | -0.64% | 2.35x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 6 | DOT/USD | 0.5512 | 70.90 | -0.14% | 3.00x | MODERATE 65/100 | HIGH 66/100 | Watch |
| 7 | NEAR/USD | 2.6291 | 67.43 | -0.62% | 3.09x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 8 | GBP/USD | 1.29557 | 62.30 | -0.04% | 1.50x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 9 | PIEVERSE/USD | 4.6779 | 60.65 | -0.10% | 0.26x | WEAK 30/100 | EXTREME 87/100 | Do nothing |
| 10 | BILL/USD | 0.0039 | 60.10 | -0.54% | 0.76x | WEAK 30/100 | EXTREME 86/100 | Do nothing |
| 11 | ALGO/USD | 0.09884 | 58.34 | +0.04% | 0.22x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 12 | TRX/USD | 0.269348 | 57.42 | -0.07% | 10.24x | MODERATE 59/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3248 | 89.64 | +1.85% | 6.10x | 3138 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | TRUST/USD | 0.08362 | 82.86 | +0.66% | 2.35x | 5791 | STRONG 86/100 | HIGH 67/100 | Consider small entry |
| 3 | SENT/USD ⭐ | 0.024761 | 79.14 | +1.28% | 1.07x | 4140 | STRONG 85/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** GRASS/USD, SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
