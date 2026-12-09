# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T16:39:30.303627+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48350771529
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ae59e016e0a8ab51bb61ec15f122360d91417ff6 (atomic ledger/results publication)
**Ledger generation:** 3565 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 50672.4 | 102.085 | 99.990 | +7.14% | -0.01% | 1.21x | 0.0 | 2026-12-09T16:39:24.217918+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ETH/USD | 1512.97 | 96.774 | 96.422 | +5.92% | -0.60% | 1.33x | 0.1 | 2026-12-09T16:39:24.217918+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HYPE/USD | 63.26 | 86.998 | 98.420 | +6.64% | -0.58% | 0.15x | 3.2 | 2026-12-09T16:39:24.217918+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | SOL/USD | 62.21 | 83.610 | 83.871 | +4.24% | -0.24% | 1.09x | 1.6 | 2026-12-09T16:39:24.217918+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XRP/USD | 0.8155 | 79.695 | 78.899 | +3.42% | -0.46% | 1.31x | 0.1 | 2026-12-09T16:39:24.217918+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.79069 | 79.599 | 73.797 | +7.19% | +1.13% | 1.01x | 33.6 | 2026-12-09T16:39:24.217918+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | LTC/USD | 36.35 | 72.976 | 81.873 | +4.04% | -0.44% | 0.33x | 2.8 | 2026-12-09T16:39:24.217918+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | BNB/USD | 463.03 | 69.840 | 63.313 | +3.83% | -0.36% | 1.83x | 2.2 | 2026-12-09T16:39:24.217918+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SUI/USD | 0.6039 | 69.515 | 67.880 | +2.25% | -0.23% | 1.28x | 1.7 | 2026-12-09T16:39:24.217918+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ADA/USD | 0.131039 | 69.052 | 71.787 | +2.76% | -0.37% | 0.91x | 5.0 | 2026-12-09T16:39:24.217918+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 11 | AERO/USD | 0.3378 | 68.469 | 72.832 | +8.30% | -0.03% | 0.58x | 11.8 | 2026-12-09T16:39:24.217918+00:00 | Not calibrated | WEAK 34/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | XDG/USD | 0.0497906 | 68.036 | 73.224 | +2.61% | -0.41% | 0.69x | 0.1 | 2026-12-09T16:39:24.217918+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.990 | 50672.4 | -0.01% | 1.21x |
| 2 | HYPE/USD | 98.420 | 63.26 | -0.58% | 0.15x |
| 3 | ETH/USD | 96.422 | 1512.97 | -0.60% | 1.33x |
| 4 | SOL/USD | 83.871 | 62.21 | -0.24% | 1.09x |
| 5 | LTC/USD | 81.873 | 36.35 | -0.44% | 0.33x |
| 6 | XRP/USD | 78.899 | 0.8155 | -0.46% | 1.31x |
| 7 | DGAI/USD | 73.797 | 0.79069 | +1.13% | 1.01x |
| 8 | XDG/USD | 73.224 | 0.0497906 | -0.41% | 0.69x |
| 9 | AERO/USD | 72.832 | 0.3378 | -0.03% | 0.58x |
| 10 | ADA/USD | 71.787 | 0.131039 | -0.37% | 0.91x |
| 11 | SUI/USD | 67.880 | 0.6039 | -0.23% | 1.28x |
| 12 | BNB/USD | 63.313 | 463.03 | -0.36% | 1.83x |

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

- Persisted scans: 3565; predictions: 33508; observations: 2160440.
- Matured sampled outcomes across 1/6/24/48h: 94063; gap abstentions: 36301. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48350771529 · **Generation:** 3565 · **Legacy run:** 48350771529
**Main quote time:** 2026-12-09T16:39:30.303627+00:00 · **Legacy report time:** 2026-12-09T16:40:05.965119+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 50672.4 | 102.09 | -0.01% | 1.21x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 2 | ETH/USD | 1512.97 | 96.77 | -0.60% | 1.33x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | HYPE/USD | 63.26 | 87.00 | -0.58% | 0.15x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 4 | SOL/USD | 62.21 | 83.61 | -0.24% | 1.09x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 5 | XRP/USD | 0.8155 | 79.69 | -0.46% | 1.31x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 6 | DGAI/USD | 0.79069 | 79.60 | +1.13% | 1.01x | MODERATE 65/100 | VERY_HIGH 74/100 | Watch |
| 7 | LTC/USD | 36.35 | 72.98 | -0.44% | 0.33x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 8 | BNB/USD | 463.03 | 69.84 | -0.36% | 1.83x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 9 | SUI/USD | 0.6039 | 69.51 | -0.23% | 1.28x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 10 | ADA/USD | 0.131039 | 69.05 | -0.37% | 0.91x | WEAK 40/100 | HIGH 68/100 | Watch |
| 11 | AERO/USD | 0.3378 | 68.47 | -0.03% | 0.58x | WEAK 34/100 | EXTREME 87/100 | Do nothing |
| 12 | XDG/USD | 0.0497906 | 68.04 | -0.41% | 0.69x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD | 0.12495 | 77.81 | +0.10% | 1.21x | 7155 | MODERATE 64/100 | HIGH 62/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
