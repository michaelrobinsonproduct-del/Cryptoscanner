# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T09:38:00.212440+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51023578779
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c05037dc32167fbf52ba64c474678463cb5442b7 (atomic ledger/results publication)
**Ledger generation:** 5000 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.15588 | 87.270 | 88.404 | +5.55% | +0.74% | 0.52x | 10.9 | 2026-12-22T09:37:54.281964+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | WLD/USD | 0.2545 | 86.739 | 75.981 | +6.44% | +1.22% | 1.46x | 11.8 | 2026-12-22T09:37:54.281964+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Watch | WATCH |
| 3 | CC/USD | 0.08563 | 84.878 | 78.824 | +6.69% | +0.05% | 1.58x | 7.0 | 2026-12-22T09:37:54.281964+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ZEC/USD | 613.6 | 65.873 | 57.809 | +0.72% | -0.79% | 2.20x | 4.4 | 2026-12-22T09:37:54.281964+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 5 | VVV/USD | 29.384 | 64.162 | 51.713 | +0.95% | -0.51% | 3.96x | 9.9 | 2026-12-22T09:37:54.281964+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.09973 | 59.903 | 77.248 | +3.47% | -3.13% | 0.83x | 4.0 | 2026-12-22T09:37:54.281964+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 7 | XBT/USD | 45366.8 | 55.466 | 60.729 | +0.82% | -0.39% | 0.67x | 0.0 | 2026-12-22T09:37:54.281964+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | DGAI/USD | 0.72864 | 52.296 | 55.392 | +3.43% | -0.83% | 1.10x | 24.3 | 2026-12-22T09:37:54.281964+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | ENSO/USD | 0.3386 | 51.190 | 56.277 | +5.22% | +0.36% | 0.31x | 23.7 | 2026-12-22T09:37:54.281964+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 94/100 | Do nothing | WATCH |
| 10 | DCR/USD | 7.437 | 41.485 | 40.703 | +1.88% | +0.04% | 1.06x | 6.7 | 2026-12-22T09:37:54.281964+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 11 | BNB/USD | 442.47 | 36.840 | 36.648 | +0.34% | -0.46% | 1.25x | 2.5 | 2026-12-22T09:37:54.281964+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 88.404 | 0.15588 | +0.74% | 0.52x |
| 2 | CC/USD | 78.824 | 0.08563 | +0.05% | 1.58x |
| 3 | ALGO/USD | 77.248 | 0.09973 | -3.13% | 0.83x |
| 4 | WLD/USD | 75.981 | 0.2545 | +1.22% | 1.46x |
| 5 | XBT/USD | 60.729 | 45366.8 | -0.39% | 0.67x |
| 6 | ZEC/USD | 57.809 | 613.6 | -0.79% | 2.20x |
| 7 | ENSO/USD | 56.277 | 0.3386 | +0.36% | 0.31x |
| 8 | DGAI/USD | 55.392 | 0.72864 | -0.83% | 1.10x |
| 9 | VVV/USD | 51.713 | 29.384 | -0.51% | 3.96x |
| 10 | DCR/USD | 40.703 | 7.437 | +0.04% | 1.06x |
| 11 | BNB/USD | 36.648 | 442.47 | -0.46% | 1.25x |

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

- Persisted scans: 5000; predictions: 48655; observations: 3021107.
- Matured sampled outcomes across 1/6/24/48h: 142557; gap abstentions: 48759. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 999 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51023578779 · **Generation:** 5000 · **Legacy run:** 51023578779
**Main quote time:** 2026-12-22T09:38:00.212440+00:00 · **Legacy report time:** 2026-12-22T09:38:36.534159+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD | 0.15588 | 87.27 | +0.74% | 0.52x | MODERATE 69/100 | VERY_HIGH 76/100 | Watch |
| 2 | WLD/USD ⭐ | 0.2545 | 86.74 | +1.22% | 1.46x | STRONG 93/100 | HIGH 61/100 | Watch |
| 3 | CC/USD | 0.08563 | 84.88 | +0.05% | 1.58x | STRONG 77/100 | HIGH 55/100 | Watch |
| 4 | ZEC/USD | 613.6 | 65.87 | -0.79% | 2.20x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 5 | VVV/USD | 29.384 | 64.16 | -0.51% | 3.96x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 6 | ALGO/USD | 0.09973 | 59.90 | -3.13% | 0.83x | WEAK 35/100 | VERY_HIGH 72/100 | Do nothing |
| 7 | XBT/USD | 45366.8 | 55.47 | -0.39% | 0.67x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | DGAI/USD | 0.72864 | 52.30 | -0.83% | 1.10x | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | ENSO/USD | 0.3386 | 51.19 | +0.36% | 0.31x | MODERATE 46/100 | EXTREME 94/100 | Do nothing |
| 10 | DCR/USD | 7.437 | 41.49 | +0.04% | 1.06x | MODERATE 46/100 | VERY_HIGH 74/100 | Watch |
| 11 | BNB/USD | 442.47 | 36.84 | -0.46% | 1.25x | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD ⭐ | 0.2541 | 79.66 | +1.22% | 1.46x | 4673 | STRONG 90/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD | 65.31 | 57.56 | +0.37% | 9.17x | 12621 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** WLD/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
