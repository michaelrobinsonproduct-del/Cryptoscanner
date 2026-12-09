# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T15:35:51.430648+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48336976311
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0150bd64621c1369d3f484ab512024a29bba59a3 (atomic ledger/results publication)
**Ledger generation:** 3559 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1532.27 | 101.203 | 98.466 | +7.27% | +0.79% | 0.88x | 3.1 | 2026-12-09T15:35:43.236080+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 2 | XBT/USD | 50702.7 | 96.322 | 99.191 | +7.21% | +0.49% | 0.47x | 1.6 | 2026-12-09T15:35:43.236080+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | HYPE/USD | 63.91 | 93.481 | 99.217 | +7.74% | +0.33% | 0.26x | 1.6 | 2026-12-09T15:35:43.236080+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XMR/USD | 363.49 | 90.818 | 88.212 | +4.80% | +1.20% | 0.66x | 0.8 | 2026-12-09T15:35:43.236080+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | CC/USD | 0.07232 | 90.658 | 77.586 | +6.59% | -0.39% | 2.52x | 5.5 | 2026-12-09T15:35:43.236080+00:00 | Not calibrated | STRONG 75/100 | HIGH 66/100 | Watch | WATCH |
| 6 | SOL/USD | 62.59 | 89.044 | 88.333 | +4.88% | +0.24% | 0.95x | 1.6 | 2026-12-09T15:35:43.236080+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XRP/USD | 0.82592 | 84.049 | 87.605 | +4.74% | +0.25% | 0.52x | 1.2 | 2026-12-09T15:35:43.236080+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LINK/USD | 7.61481 | 82.334 | 86.406 | +4.80% | +0.09% | 0.55x | 4.4 | 2026-12-09T15:35:43.236080+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | AAVE/USD | 93.62 | 76.715 | 84.209 | +5.77% | +0.28% | 0.11x | 3.2 | 2026-12-09T15:35:43.236080+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | LTC/USD | 36.26 | 74.757 | 78.687 | +3.78% | +0.19% | 0.51x | 5.5 | 2026-12-09T15:35:43.236080+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | BNB/USD | 464.83 | 70.169 | 65.581 | +4.23% | +0.38% | 1.27x | 3.2 | 2026-12-09T15:35:43.236080+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0503361 | 69.735 | 78.016 | +3.73% | -0.15% | 0.25x | 6.2 | 2026-12-09T15:35:43.236080+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 99.217 | 63.91 | +0.33% | 0.26x |
| 2 | XBT/USD | 99.191 | 50702.7 | +0.49% | 0.47x |
| 3 | ETH/USD | 98.466 | 1532.27 | +0.79% | 0.88x |
| 4 | SOL/USD | 88.333 | 62.59 | +0.24% | 0.95x |
| 5 | XMR/USD | 88.212 | 363.49 | +1.20% | 0.66x |
| 6 | XRP/USD | 87.605 | 0.82592 | +0.25% | 0.52x |
| 7 | LINK/USD | 86.406 | 7.61481 | +0.09% | 0.55x |
| 8 | AAVE/USD | 84.209 | 93.62 | +0.28% | 0.11x |
| 9 | LTC/USD | 78.687 | 36.26 | +0.19% | 0.51x |
| 10 | XDG/USD | 78.016 | 0.0503361 | -0.15% | 0.25x |
| 11 | CC/USD | 77.586 | 0.07232 | -0.39% | 2.52x |
| 12 | BNB/USD | 65.581 | 464.83 | +0.38% | 1.27x |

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

- Persisted scans: 3559; predictions: 33436; observations: 2156858.
- Matured sampled outcomes across 1/6/24/48h: 93931; gap abstentions: 36217. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48336976311 · **Generation:** 3559 · **Legacy run:** 48336976311
**Main quote time:** 2026-12-09T15:35:51.430648+00:00 · **Legacy report time:** 2026-12-09T15:36:26.144416+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1532.27 | 101.20 | +0.79% | 0.88x | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | XBT/USD | 50702.7 | 96.32 | +0.49% | 0.47x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 3 | HYPE/USD | 63.91 | 93.48 | +0.33% | 0.26x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 4 | XMR/USD | 363.49 | 90.82 | +1.20% | 0.66x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 5 | CC/USD | 0.07232 | 90.66 | -0.39% | 2.52x | STRONG 75/100 | HIGH 66/100 | Watch |
| 6 | SOL/USD | 62.59 | 89.04 | +0.24% | 0.95x | STRONG 75/100 | HIGH 62/100 | Watch |
| 7 | XRP/USD | 0.82592 | 84.05 | +0.25% | 0.52x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 8 | LINK/USD | 7.61481 | 82.33 | +0.09% | 0.55x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 9 | AAVE/USD | 93.62 | 76.71 | +0.28% | 0.11x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 10 | LTC/USD | 36.26 | 74.76 | +0.19% | 0.51x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 11 | BNB/USD ⭐ | 464.83 | 70.17 | +0.38% | 1.27x | STRONG 80/100 | HIGH 55/100 | Watch |
| 12 | XDG/USD | 0.0503361 | 69.73 | -0.15% | 0.25x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BNB/USD ⭐ | 465.62 | 85.73 | +0.38% | 1.27x | 3924 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
