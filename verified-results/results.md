# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T04:56:26.742777+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50227537379
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 69fe08b471f1065aa9121b2c0efbb3cba0f21e8e (atomic ledger/results publication)
**Ledger generation:** 4557 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 62.99 | 74.185 | 59.582 | +0.77% | -0.08% | 32.40x | 1.6 | 2026-12-18T04:56:20.434310+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | MON/USD | 0.00815 | 72.846 | 59.069 | +2.26% | -0.24% | 3.42x | 12.3 | 2026-12-18T04:56:20.434310+00:00 | Not calibrated | MODERATE 61/100 | HIGH 67/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10315 | 64.220 | 60.052 | +1.07% | -1.04% | 1.93x | 4.8 | 2026-12-18T04:56:20.434310+00:00 | Not calibrated | MODERATE 52/100 | HIGH 65/100 | Watch | WATCH |
| 4 | ADA/USD | 0.127444 | 61.580 | 54.951 | +0.38% | -0.23% | 1.78x | 4.7 | 2026-12-18T04:56:20.434310+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5635 | 60.059 | 60.124 | +0.99% | -0.09% | 1.04x | 3.6 | 2026-12-18T04:56:20.434310+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.2515 | 56.304 | 59.812 | +0.97% | -0.17% | 0.74x | 4.0 | 2026-12-18T04:56:20.434310+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | DOT/USD | 0.5747 | 55.026 | 44.686 | +0.90% | -0.48% | 2.28x | 3.5 | 2026-12-18T04:56:20.434310+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 8 | LINK/USD | 7.52038 | 54.449 | 60.161 | +0.95% | -0.19% | 0.52x | 3.0 | 2026-12-18T04:56:20.434310+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | ENA/USD | 0.1173 | 50.335 | 61.643 | +1.56% | -0.59% | 0.17x | 8.5 | 2026-12-18T04:56:20.434310+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.279308 | 39.462 | 42.739 | +0.39% | -0.06% | 0.70x | 0.8 | 2026-12-18T04:56:20.434310+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | NIGHT/USD | 0.03519 | 37.288 | 47.583 | +0.54% | -0.82% | 0.38x | 5.7 | 2026-12-18T04:56:20.434310+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | AUD/USD | 0.64643 | 36.664 | 41.275 | +0.29% | -0.02% | 0.55x | 0.9 | 2026-12-18T04:56:20.434310+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENA/USD | 61.643 | 0.1173 | -0.59% | 0.17x |
| 2 | LINK/USD | 60.161 | 7.52038 | -0.19% | 0.52x |
| 3 | SUI/USD | 60.124 | 0.5635 | -0.09% | 1.04x |
| 4 | ALGO/USD | 60.052 | 0.10315 | -1.04% | 1.93x |
| 5 | NEAR/USD | 59.812 | 2.2515 | -0.17% | 0.74x |
| 6 | HYPE/USD | 59.582 | 62.99 | -0.08% | 32.40x |
| 7 | MON/USD | 59.069 | 0.00815 | -0.24% | 3.42x |
| 8 | ADA/USD | 54.951 | 0.127444 | -0.23% | 1.78x |
| 9 | NIGHT/USD | 47.583 | 0.03519 | -0.82% | 0.38x |
| 10 | DOT/USD | 44.686 | 0.5747 | -0.48% | 2.28x |
| 11 | TRX/USD | 42.739 | 0.279308 | -0.06% | 0.70x |
| 12 | AUD/USD | 41.275 | 0.64643 | -0.02% | 0.55x |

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

- Persisted scans: 4557; predictions: 44555; observations: 2754142.
- Matured sampled outcomes across 1/6/24/48h: 132911; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50227537379 · **Generation:** 4557 · **Legacy run:** 50227537379
**Main quote time:** 2026-12-18T04:56:26.742777+00:00 · **Legacy report time:** 2026-12-18T04:56:56.046538+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 62.99 | 74.18 | -0.08% | 32.40x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | MON/USD | 0.00815 | 72.85 | -0.24% | 3.42x | MODERATE 61/100 | HIGH 67/100 | Watch |
| 3 | ALGO/USD | 0.10315 | 64.22 | -1.04% | 1.93x | MODERATE 52/100 | HIGH 65/100 | Watch |
| 4 | ADA/USD | 0.127444 | 61.58 | -0.23% | 1.78x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 5 | SUI/USD | 0.5635 | 60.06 | -0.09% | 1.04x | WEAK 40/100 | HIGH 68/100 | Watch |
| 6 | NEAR/USD | 2.2515 | 56.30 | -0.17% | 0.74x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | DOT/USD | 0.5747 | 55.03 | -0.48% | 2.28x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 8 | LINK/USD | 7.52038 | 54.45 | -0.19% | 0.52x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | ENA/USD | 0.1173 | 50.34 | -0.59% | 0.17x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TRX/USD | 0.279308 | 39.46 | -0.06% | 0.70x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | NIGHT/USD | 0.03519 | 37.29 | -0.82% | 0.38x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | AUD/USD | 0.64643 | 36.66 | -0.02% | 0.55x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |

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
