# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T07:32:46.240105+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49488440326
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 98bb5174708c120d77c1ddeed7746972317d730e (atomic ledger/results publication)
**Ledger generation:** 4222 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00776 | 77.840 | 79.828 | +6.74% | -0.64% | 1.12x | 12.9 | 2026-12-15T07:32:41.929474+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | QNT/USD | 114.34 | 71.844 | 60.824 | +2.83% | -0.80% | 2.88x | 5.2 | 2026-12-15T07:32:41.929474+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09284 | 64.742 | 57.036 | +2.02% | -0.36% | 1.95x | 6.5 | 2026-12-15T07:32:41.929474+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SAPIEN/USD | 0.04238 | 58.655 | 66.483 | +10.31% | -1.55% | 0.99x | 21.2 | 2026-12-15T07:32:41.929474+00:00 | Not calibrated | WEAK 24/100 | EXTREME 89/100 | Do nothing | WATCH |
| 5 | INJ/USD | 4.735 | 53.947 | 55.877 | +2.42% | -0.25% | 0.93x | 4.2 | 2026-12-15T07:32:41.929474+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | TRUST/USD | 0.08201 | 44.654 | 31.776 | +0.85% | -0.42% | 2.55x | 13.4 | 2026-12-15T07:32:41.929474+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | DOT/USD | 0.5431 | 41.931 | 34.228 | +0.35% | -0.51% | 2.03x | 5.5 | 2026-12-15T07:32:41.929474+00:00 | Not calibrated | MODERATE 51/100 | HIGH 66/100 | Watch | WATCH |
| 8 | CC/USD | 0.07041 | 39.736 | 36.710 | +0.66% | -0.52% | 1.56x | 9.9 | 2026-12-15T07:32:41.929474+00:00 | Not calibrated | WEAK 40/100 | HIGH 61/100 | Watch | WATCH |
| 9 | FET/USD | 0.0827 | 39.557 | 29.353 | +0.98% | -0.96% | 5.56x | 24.2 | 2026-12-15T07:32:41.929474+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 10 | XAUT/USD | 3686.3 | 36.637 | 40.442 | +1.08% | +0.09% | 0.58x | 0.3 | 2026-12-15T07:32:41.929474+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | SYN/USD | 0.0728 | 5.717 | 28.477 | +1.53% | -2.95% | 0.20x | 27.5 | 2026-12-15T07:32:41.929474+00:00 | Not calibrated | WEAK 0/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 79.828 | 0.00776 | -0.64% | 1.12x |
| 2 | SAPIEN/USD | 66.483 | 0.04238 | -1.55% | 0.99x |
| 3 | QNT/USD | 60.824 | 114.34 | -0.80% | 2.88x |
| 4 | ALGO/USD | 57.036 | 0.09284 | -0.36% | 1.95x |
| 5 | INJ/USD | 55.877 | 4.735 | -0.25% | 0.93x |
| 6 | XAUT/USD | 40.442 | 3686.3 | +0.09% | 0.58x |
| 7 | CC/USD | 36.710 | 0.07041 | -0.52% | 1.56x |
| 8 | DOT/USD | 34.228 | 0.5431 | -0.51% | 2.03x |
| 9 | TRUST/USD | 31.776 | 0.08201 | -0.42% | 2.55x |
| 10 | FET/USD | 29.353 | 0.0827 | -0.96% | 5.56x |
| 11 | SYN/USD | 28.477 | 0.0728 | -2.95% | 0.20x |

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

- Persisted scans: 4222; predictions: 40581; observations: 2553990.
- Matured sampled outcomes across 1/6/24/48h: 121200; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 979 (sampled only; not a success-rate estimate).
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

**Writer:** 49488440326 · **Generation:** 4222 · **Legacy run:** 49488440326
**Main quote time:** 2026-12-15T07:32:46.240105+00:00 · **Legacy report time:** 2026-12-15T07:33:08.689102+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00776 | 77.84 | -0.64% | 1.12x | WEAK 44/100 | VERY_HIGH 74/100 | Watch |
| 2 | QNT/USD | 114.34 | 71.84 | -0.80% | 2.88x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | ALGO/USD | 0.09284 | 64.74 | -0.36% | 1.95x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 4 | SAPIEN/USD | 0.04238 | 58.65 | -1.55% | 0.99x | WEAK 24/100 | EXTREME 89/100 | Do nothing |
| 5 | INJ/USD | 4.735 | 53.95 | -0.25% | 0.93x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 6 | TRUST/USD | 0.08201 | 44.65 | -0.42% | 2.55x | MODERATE 47/100 | VERY_HIGH 72/100 | Watch |
| 7 | DOT/USD | 0.5431 | 41.93 | -0.51% | 2.03x | MODERATE 51/100 | HIGH 66/100 | Watch |
| 8 | CC/USD | 0.07041 | 39.74 | -0.52% | 1.56x | WEAK 40/100 | HIGH 61/100 | Watch |
| 9 | FET/USD | 0.0827 | 39.56 | -0.96% | 5.56x | WEAK 40/100 | VERY_HIGH 78/100 | Watch |
| 10 | XAUT/USD | 3686.3 | 36.64 | +0.09% | 0.58x | WEAK 38/100 | VERY_HIGH 75/100 | Watch |
| 11 | SYN/USD | 0.0728 | 5.72 | -2.95% | 0.20x | WEAK 0/100 | EXTREME 100/100 | Do nothing |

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
