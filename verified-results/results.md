# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T16:09:32.217074+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51104242491
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4ce443acf33aabd9c187fbe8303e2a14e17e1786 (atomic ledger/results publication)
**Ledger generation:** 5039 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 591; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.0845 | 105.040 | 76.521 | +5.28% | +2.70% | 8.60x | 3.6 | 2026-12-22T16:09:24.028892+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.10494 | 96.381 | 92.379 | +8.87% | +0.75% | 1.02x | 15.2 | 2026-12-22T16:09:24.028892+00:00 | Not calibrated | STRONG 78/100 | HIGH 68/100 | Watch | WATCH |
| 3 | STRK/USD | 0.05023 | 78.986 | 49.087 | +3.16% | +2.98% | 4.31x | 21.9 | 2026-12-22T16:09:24.028892+00:00 | Not calibrated | STRONG 84/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | ONDO/USD | 0.15207 | 72.997 | 71.858 | +2.97% | +0.60% | 0.81x | 7.9 | 2026-12-22T16:09:24.028892+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XBT/USD | 45399.2 | 60.165 | 61.233 | +0.89% | -0.01% | 0.90x | 0.0 | 2026-12-22T16:09:24.028892+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.73214 | 53.729 | 52.392 | +3.93% | +0.19% | 1.04x | 36.9 | 2026-12-22T16:09:24.028892+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | DCR/USD | 7.48 | 49.156 | 43.513 | +2.47% | +0.13% | 1.50x | 9.4 | 2026-12-22T16:09:24.028892+00:00 | Not calibrated | MODERATE 60/100 | HIGH 67/100 | Watch | WATCH |
| 8 | TRX/USD | 0.279082 | 43.302 | 50.384 | +0.59% | -0.01% | 0.30x | 0.9 | 2026-12-22T16:09:24.028892+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | LTC/USD | 41.92 | 43.103 | 52.633 | +0.62% | -0.31% | 0.20x | 2.4 | 2026-12-22T16:09:24.028892+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | BNB/USD | 442.97 | 41.060 | 38.799 | +0.45% | +0.24% | 1.10x | 2.0 | 2026-12-22T16:09:24.028892+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 11 | PEARL/USD | 1.4486 | 37.651 | 47.371 | +2.08% | -0.32% | 0.19x | 6.9 | 2026-12-22T16:09:24.028892+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | CAP/USD | 0.096637 | 35.099 | 38.412 | +1.18% | +0.57% | 0.38x | 6.1 | 2026-12-22T16:09:24.028892+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 92.379 | 0.10494 | +0.75% | 1.02x |
| 2 | CC/USD | 76.521 | 0.0845 | +2.70% | 8.60x |
| 3 | ONDO/USD | 71.858 | 0.15207 | +0.60% | 0.81x |
| 4 | XBT/USD | 61.233 | 45399.2 | -0.01% | 0.90x |
| 5 | LTC/USD | 52.633 | 41.92 | -0.31% | 0.20x |
| 6 | DGAI/USD | 52.392 | 0.73214 | +0.19% | 1.04x |
| 7 | TRX/USD | 50.384 | 0.279082 | -0.01% | 0.30x |
| 8 | STRK/USD | 49.087 | 0.05023 | +2.98% | 4.31x |
| 9 | PEARL/USD | 47.371 | 1.4486 | -0.32% | 0.19x |
| 10 | DCR/USD | 43.513 | 7.48 | +0.13% | 1.50x |
| 11 | BNB/USD | 38.799 | 442.97 | +0.24% | 1.10x |
| 12 | CAP/USD | 38.412 | 0.096637 | +0.57% | 0.38x |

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

- Persisted scans: 5039; predictions: 49113; observations: 3043982.
- Matured sampled outcomes across 1/6/24/48h: 143599; gap abstentions: 49045. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1002 (sampled only; not a success-rate estimate).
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

**Writer:** 51104242491 · **Generation:** 5039 · **Legacy run:** 51104242491
**Main quote time:** 2026-12-22T16:09:32.217074+00:00 · **Legacy report time:** 2026-12-22T16:10:08.806729+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.0845 | 105.04 | +2.70% | 8.60x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD | 0.10494 | 96.38 | +0.75% | 1.02x | STRONG 78/100 | HIGH 68/100 | Watch |
| 3 | STRK/USD ⭐ | 0.05023 | 78.99 | +2.98% | 4.31x | STRONG 94/100 | HIGH 67/100 | Consider small entry |
| 4 | ONDO/USD | 0.15207 | 73.00 | +0.60% | 0.81x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 5 | XBT/USD | 45399.2 | 60.16 | -0.01% | 0.90x | WEAK 35/100 | HIGH 68/100 | Watch |
| 6 | DGAI/USD | 0.73214 | 53.73 | +0.19% | 1.04x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 7 | DCR/USD | 7.48 | 49.16 | +0.13% | 1.50x | MODERATE 60/100 | HIGH 67/100 | Watch |
| 8 | TRX/USD | 0.279082 | 43.30 | -0.01% | 0.30x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | LTC/USD | 41.92 | 43.10 | -0.31% | 0.20x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | BNB/USD | 442.97 | 41.06 | +0.24% | 1.10x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 11 | PEARL/USD | 1.4486 | 37.65 | -0.32% | 0.19x | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | CAP/USD | 0.096637 | 35.10 | +0.57% | 0.38x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.05012 | 70.64 | +0.22% | 4.60x | 4706 | STRONG 95/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
