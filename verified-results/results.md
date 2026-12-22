# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T12:53:37.585498+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51061672836
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1dcf12aac817015cd584e722d22c794327eb2e04 (atomic ledger/results publication)
**Ledger generation:** 5019 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 583; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10315 | 100.724 | 92.237 | +7.01% | +0.99% | 1.36x | 15.5 | 2026-12-22T12:53:31.288185+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Watch | WATCH |
| 2 | DGAI/USD | 0.73954 | 69.355 | 70.282 | +4.98% | -0.35% | 1.08x | 16.6 | 2026-12-22T12:53:31.288185+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | HYPE/USD | 65.41 | 67.900 | 56.049 | +0.37% | -0.55% | 2.46x | 3.1 | 2026-12-22T12:53:31.288185+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ZEC/USD | 611.81 | 67.550 | 54.929 | +0.42% | -0.48% | 3.24x | 6.0 | 2026-12-22T12:53:31.288185+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ONDO/USD | 0.15184 | 65.453 | 70.432 | +2.82% | -0.04% | 0.52x | 8.6 | 2026-12-22T12:53:31.288185+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | TRX/USD | 0.278361 | 63.337 | 49.141 | +0.33% | -0.16% | 2.94x | 0.0 | 2026-12-22T12:53:31.288185+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 7 | CC/USD | 0.08193 | 59.993 | 48.800 | +2.08% | -0.76% | 2.62x | 8.6 | 2026-12-22T12:53:31.288185+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XBT/USD | 45204.9 | 57.316 | 58.211 | +0.46% | -0.56% | 1.19x | 0.0 | 2026-12-22T12:53:31.288185+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 9 | LTC/USD | 41.87 | 49.401 | 50.970 | +0.50% | -0.43% | 1.06x | 4.8 | 2026-12-22T12:53:31.288185+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.4389 | 47.307 | 43.011 | +1.40% | +0.77% | 1.04x | 5.6 | 2026-12-22T12:53:31.288185+00:00 | Not calibrated | MODERATE 59/100 | HIGH 67/100 | Watch | WATCH |
| 11 | DCR/USD | 7.433 | 44.264 | 41.747 | +1.82% | -0.01% | 1.26x | 4.0 | 2026-12-22T12:53:31.288185+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | WLD/USD | 0.2443 | 36.383 | 48.543 | +2.17% | -1.25% | 0.41x | 12.3 | 2026-12-22T12:53:31.288185+00:00 | Not calibrated | WEAK 18/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 92.237 | 0.10315 | +0.99% | 1.36x |
| 2 | ONDO/USD | 70.432 | 0.15184 | -0.04% | 0.52x |
| 3 | DGAI/USD | 70.282 | 0.73954 | -0.35% | 1.08x |
| 4 | XBT/USD | 58.211 | 45204.9 | -0.56% | 1.19x |
| 5 | HYPE/USD | 56.049 | 65.41 | -0.55% | 2.46x |
| 6 | ZEC/USD | 54.929 | 611.81 | -0.48% | 3.24x |
| 7 | LTC/USD | 50.970 | 41.87 | -0.43% | 1.06x |
| 8 | TRX/USD | 49.141 | 0.278361 | -0.16% | 2.94x |
| 9 | CC/USD | 48.800 | 0.08193 | -0.76% | 2.62x |
| 10 | WLD/USD | 48.543 | 0.2443 | -1.25% | 0.41x |
| 11 | PEARL/USD | 43.011 | 1.4389 | +0.77% | 1.04x |
| 12 | DCR/USD | 41.747 | 7.433 | -0.01% | 1.26x |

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

- Persisted scans: 5019; predictions: 48883; observations: 3032212.
- Matured sampled outcomes across 1/6/24/48h: 143092; gap abstentions: 48895. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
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

**Writer:** 51061672836 · **Generation:** 5019 · **Legacy run:** 51061672836
**Main quote time:** 2026-12-22T12:53:37.585498+00:00 · **Legacy report time:** 2026-12-22T12:54:23.922919+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10315 | 100.72 | +0.99% | 1.36x | STRONG 100/100 | HIGH 61/100 | Watch |
| 2 | DGAI/USD | 0.73954 | 69.35 | -0.35% | 1.08x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 3 | HYPE/USD | 65.41 | 67.90 | -0.55% | 2.46x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | ZEC/USD | 611.81 | 67.55 | -0.48% | 3.24x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | ONDO/USD | 0.15184 | 65.45 | -0.04% | 0.52x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 6 | TRX/USD | 0.278361 | 63.34 | -0.16% | 2.94x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 7 | CC/USD | 0.08193 | 59.99 | -0.76% | 2.62x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 8 | XBT/USD | 45204.9 | 57.32 | -0.56% | 1.19x | WEAK 39/100 | HIGH 68/100 | Watch |
| 9 | LTC/USD | 41.87 | 49.40 | -0.43% | 1.06x | WEAK 35/100 | HIGH 68/100 | Watch |
| 10 | PEARL/USD | 1.4389 | 47.31 | +0.77% | 1.04x | MODERATE 59/100 | HIGH 67/100 | Watch |
| 11 | DCR/USD | 7.433 | 44.26 | -0.01% | 1.26x | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | WLD/USD | 0.2443 | 36.38 | -1.25% | 0.41x | WEAK 18/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10294 | 89.38 | +0.99% | 1.36x | 13705 | STRONG 95/100 | HIGH 61/100 | Watch |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
