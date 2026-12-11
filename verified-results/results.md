# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T06:20:30.774990+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48726757190
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 69c414c2b0bf39c8f4de3c5712003542ac344786 (atomic ledger/results publication)
**Ledger generation:** 3767 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 596; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.123503 | 99.683 | 87.008 | +5.29% | -0.47% | 3.92x | 6.5 | 2026-12-11T06:20:26.133680+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | RIVER/USD | 0.7215 | 81.744 | 59.834 | +11.70% | +2.92% | 1.73x | 32.1 | 2026-12-11T06:20:26.133680+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | LTC/USD | 36.46 | 68.612 | 60.610 | +1.19% | -0.38% | 1.99x | 5.5 | 2026-12-11T06:20:26.133680+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.09913 | 59.517 | 69.605 | +2.66% | -1.30% | 0.64x | 8.1 | 2026-12-11T06:20:26.133680+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | CAP/USD | 0.102435 | 49.003 | 50.673 | +2.12% | -0.52% | 1.09x | 6.2 | 2026-12-11T06:20:26.133680+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XMR/USD | 344.63 | 48.945 | 44.128 | +0.34% | -1.22% | 2.09x | 18.8 | 2026-12-11T06:20:26.133680+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 7 | PEARL/USD | 1.4785 | 46.222 | 35.818 | +0.85% | +0.11% | 1.99x | 6.1 | 2026-12-11T06:20:26.133680+00:00 | Not calibrated | MODERATE 58/100 | HIGH 60/100 | Watch | WATCH |
| 8 | SENT/USD | 0.023456 | 35.742 | 34.425 | +1.06% | -0.25% | 1.25x | 7.7 | 2026-12-11T06:20:26.133680+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 9 | CC/USD | 0.06878 | 29.759 | 33.188 | +0.36% | +0.45% | 0.43x | 8.7 | 2026-12-11T06:20:26.133680+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XLM/USD | 87.008 | 0.123503 | -0.47% | 3.92x |
| 2 | ALGO/USD | 69.605 | 0.09913 | -1.30% | 0.64x |
| 3 | LTC/USD | 60.610 | 36.46 | -0.38% | 1.99x |
| 4 | RIVER/USD | 59.834 | 0.7215 | +2.92% | 1.73x |
| 5 | CAP/USD | 50.673 | 0.102435 | -0.52% | 1.09x |
| 6 | XMR/USD | 44.128 | 344.63 | -1.22% | 2.09x |
| 7 | PEARL/USD | 35.818 | 1.4785 | +0.11% | 1.99x |
| 8 | SENT/USD | 34.425 | 0.023456 | -0.25% | 1.25x |
| 9 | CC/USD | 33.188 | 0.06878 | +0.45% | 0.43x |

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

- Persisted scans: 3767; predictions: 35455; observations: 2280465.
- Matured sampled outcomes across 1/6/24/48h: 100866; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 687 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48726757190 · **Generation:** 3767 · **Legacy run:** 48726757190
**Main quote time:** 2026-12-11T06:20:30.774990+00:00 · **Legacy report time:** 2026-12-11T06:21:22.088051+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD | 0.123503 | 99.68 | -0.47% | 3.92x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | RIVER/USD | 0.7215 | 81.74 | +2.92% | 1.73x | STRONG 76/100 | VERY_HIGH 79/100 | Watch |
| 3 | LTC/USD | 36.46 | 68.61 | -0.38% | 1.99x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 4 | ALGO/USD | 0.09913 | 59.52 | -1.30% | 0.64x | WEAK 35/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | CAP/USD | 0.102435 | 49.00 | -0.52% | 1.09x | WEAK 35/100 | HIGH 68/100 | Watch |
| 6 | XMR/USD | 344.63 | 48.94 | -1.22% | 2.09x | MODERATE 49/100 | VERY_HIGH 71/100 | Do nothing |
| 7 | PEARL/USD ⭐ | 1.4785 | 46.22 | +0.11% | 1.99x | MODERATE 68/100 | HIGH 60/100 | Watch |
| 8 | SENT/USD | 0.023456 | 35.74 | -0.25% | 1.25x | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing |
| 9 | CC/USD | 0.06878 | 29.76 | +0.45% | 0.43x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.4785 | 49.18 | +0.11% | 1.99x | 3970 | STRONG 70/100 | HIGH 60/100 | Watch |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
