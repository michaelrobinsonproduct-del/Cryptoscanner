# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T03:11:43.364434+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50214310446
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** efb3ed7f9843def8960bccab8985272d2c782d1a (atomic ledger/results publication)
**Ledger generation:** 4550 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | AUD/USD | 0.64653 | 56.191 | 41.145 | +0.30% | +0.01% | 4.43x | 1.4 | 2026-12-18T03:11:37.227527+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03544 | 54.155 | 52.782 | +1.26% | +0.31% | 0.98x | 5.6 | 2026-12-18T03:11:37.227527+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 3 | WLD/USD | 0.2272 | 53.595 | 57.625 | +2.67% | +0.09% | 0.55x | 8.8 | 2026-12-18T03:11:37.227527+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | MON/USD | 0.00807 | 52.019 | 51.499 | +1.25% | +0.62% | 0.74x | 12.4 | 2026-12-18T03:11:37.227527+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.2429 | 51.765 | 56.883 | +0.59% | +0.09% | 0.44x | 4.5 | 2026-12-18T03:11:37.227527+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | LINK/USD | 7.48778 | 50.926 | 56.572 | +0.52% | +0.22% | 0.33x | 4.1 | 2026-12-18T03:11:37.227527+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | CAP/USD | 0.092446 | 49.616 | 52.497 | +0.73% | -0.24% | 0.83x | 3.9 | 2026-12-18T03:11:37.227527+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | SUI/USD | 0.5603 | 49.195 | 56.100 | +0.41% | -0.12% | 0.37x | 3.6 | 2026-12-18T03:11:37.227527+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | ADA/USD | 0.127415 | 47.176 | 56.185 | +0.36% | -0.23% | 0.21x | 2.7 | 2026-12-18T03:11:37.227527+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | VVV/USD | 26.363 | 46.977 | 49.543 | +1.06% | -0.13% | 0.81x | 8.0 | 2026-12-18T03:11:37.227527+00:00 | Not calibrated | WEAK 28/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | DOT/USD | 0.5769 | 45.136 | 48.133 | +1.28% | -0.05% | 0.73x | 1.7 | 2026-12-18T03:11:37.227527+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ENA/USD | 0.1167 | 44.917 | 53.718 | +1.04% | -0.09% | 0.16x | 17.1 | 2026-12-18T03:11:37.227527+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | WLD/USD | 57.625 | 0.2272 | +0.09% | 0.55x |
| 2 | NEAR/USD | 56.883 | 2.2429 | +0.09% | 0.44x |
| 3 | LINK/USD | 56.572 | 7.48778 | +0.22% | 0.33x |
| 4 | ADA/USD | 56.185 | 0.127415 | -0.23% | 0.21x |
| 5 | SUI/USD | 56.100 | 0.5603 | -0.12% | 0.37x |
| 6 | ENA/USD | 53.718 | 0.1167 | -0.09% | 0.16x |
| 7 | NIGHT/USD | 52.782 | 0.03544 | +0.31% | 0.98x |
| 8 | CAP/USD | 52.497 | 0.092446 | -0.24% | 0.83x |
| 9 | MON/USD | 51.499 | 0.00807 | +0.62% | 0.74x |
| 10 | VVV/USD | 49.543 | 26.363 | -0.13% | 0.81x |
| 11 | DOT/USD | 48.133 | 0.5769 | -0.05% | 0.73x |
| 12 | AUD/USD | 41.145 | 0.64653 | +0.01% | 4.43x |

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

- Persisted scans: 4550; predictions: 44472; observations: 2749949.
- Matured sampled outcomes across 1/6/24/48h: 132527; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50214310446 · **Generation:** 4550 · **Legacy run:** 50214310446
**Main quote time:** 2026-12-18T03:11:43.364434+00:00 · **Legacy report time:** 2026-12-18T03:12:21.112346+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | AUD/USD | 0.64653 | 56.19 | +0.01% | 4.43x | STRONG 73/100 | HIGH 55/100 | Watch |
| 2 | NIGHT/USD | 0.03544 | 54.15 | +0.31% | 0.98x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 3 | WLD/USD | 0.2272 | 53.59 | +0.09% | 0.55x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 4 | MON/USD | 0.00807 | 52.02 | +0.62% | 0.74x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 5 | NEAR/USD | 2.2429 | 51.76 | +0.09% | 0.44x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 6 | LINK/USD | 7.48778 | 50.93 | +0.22% | 0.33x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 7 | CAP/USD | 0.092446 | 49.62 | -0.24% | 0.83x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 8 | SUI/USD | 0.5603 | 49.19 | -0.12% | 0.37x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | ADA/USD | 0.127415 | 47.18 | -0.23% | 0.21x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | VVV/USD | 26.363 | 46.98 | -0.13% | 0.81x | WEAK 28/100 | HIGH 68/100 | Do nothing |
| 11 | DOT/USD | 0.5769 | 45.14 | -0.05% | 0.73x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ENA/USD | 0.1167 | 44.92 | -0.09% | 0.16x | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing |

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
