# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T04:31:02.992899+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52901011535
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7b1f0f5d37b530f8b8b4ac298e13e387f5deab53 (atomic ledger/results publication)
**Ledger generation:** 6016 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.10601 | 101.635 | 96.226 | +8.92% | +0.55% | 1.27x | 7.5 | 2026-12-31T04:30:57.001422+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | HYPE/USD | 69.15 | 93.985 | 85.803 | +4.50% | -0.23% | 1.93x | 1.4 | 2026-12-31T04:30:57.001422+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PENGU/USD | 0.003817 | 93.634 | 90.414 | +7.46% | +0.26% | 1.19x | 2.6 | 2026-12-31T04:30:57.001422+00:00 | Not calibrated | STRONG 82/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ETH/USD | 1642.34 | 88.156 | 75.610 | +3.00% | -0.27% | 2.39x | 0.7 | 2026-12-31T04:30:57.001422+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 5 | STRK/USD | 0.08169 | 86.092 | 82.822 | +11.01% | -2.35% | 2.68x | 34.4 | 2026-12-31T04:30:57.001422+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 6 | PUMP/USD | 0.003675 | 80.178 | 87.413 | +5.54% | +0.19% | 0.18x | 5.5 | 2026-12-31T04:30:57.001422+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XRP/USD | 0.76751 | 79.168 | 65.085 | +1.45% | -0.18% | 2.64x | 0.1 | 2026-12-31T04:30:57.001422+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XBT/USD | 51097.7 | 73.269 | 71.110 | +2.30% | -0.25% | 1.34x | 0.0 | 2026-12-31T04:30:57.001422+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 9 | DASH/USD | 35.856 | 72.647 | 82.289 | +4.80% | -0.72% | 0.39x | 12.6 | 2026-12-31T04:30:57.001422+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.6317 | 71.056 | 74.642 | +3.24% | -0.24% | 0.76x | 6.1 | 2026-12-31T04:30:57.001422+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 11 | ALGO/USD | 0.121 | 69.362 | 73.876 | +2.87% | +0.49% | 0.30x | 2.5 | 2026-12-31T04:30:57.001422+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5728 | 66.251 | 75.185 | +3.13% | -0.49% | 0.35x | 3.5 | 2026-12-31T04:30:57.001422+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 96.226 | 0.10601 | +0.55% | 1.27x |
| 2 | PENGU/USD | 90.414 | 0.003817 | +0.26% | 1.19x |
| 3 | PUMP/USD | 87.413 | 0.003675 | +0.19% | 0.18x |
| 4 | HYPE/USD | 85.803 | 69.15 | -0.23% | 1.93x |
| 5 | STRK/USD | 82.822 | 0.08169 | -2.35% | 2.68x |
| 6 | DASH/USD | 82.289 | 35.856 | -0.72% | 0.39x |
| 7 | ETH/USD | 75.610 | 1642.34 | -0.27% | 2.39x |
| 8 | SUI/USD | 75.185 | 0.5728 | -0.49% | 0.35x |
| 9 | NEAR/USD | 74.642 | 2.6317 | -0.24% | 0.76x |
| 10 | ALGO/USD | 73.876 | 0.121 | +0.49% | 0.30x |
| 11 | XBT/USD | 71.110 | 51097.7 | -0.25% | 1.34x |
| 12 | XRP/USD | 65.085 | 0.76751 | -0.18% | 2.64x |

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

- Persisted scans: 6016; predictions: 58212; observations: 3633211.
- Matured sampled outcomes across 1/6/24/48h: 178385; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1191 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52901011535 · **Generation:** 6016 · **Legacy run:** 52901011535
**Main quote time:** 2026-12-31T04:31:02.992899+00:00 · **Legacy report time:** 2026-12-31T04:31:53.910498+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.10601 | 101.64 | +0.55% | 1.27x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD | 69.15 | 93.98 | -0.23% | 1.93x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | PENGU/USD ⭐ | 0.003817 | 93.63 | +0.26% | 1.19x | STRONG 92/100 | HIGH 62/100 | Watch |
| 4 | ETH/USD | 1642.34 | 88.16 | -0.27% | 2.39x | STRONG 74/100 | HIGH 61/100 | Watch |
| 5 | STRK/USD | 0.08169 | 86.09 | -2.35% | 2.68x | MODERATE 63/100 | VERY_HIGH 77/100 | Do nothing |
| 6 | PUMP/USD | 0.003675 | 80.18 | +0.19% | 0.18x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 7 | XRP/USD | 0.76751 | 79.17 | -0.18% | 2.64x | STRONG 70/100 | HIGH 61/100 | Watch |
| 8 | XBT/USD | 51097.7 | 73.27 | -0.25% | 1.34x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 9 | DASH/USD | 35.856 | 72.65 | -0.72% | 0.39x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 10 | NEAR/USD | 2.6317 | 71.06 | -0.24% | 0.76x | WEAK 41/100 | HIGH 68/100 | Watch |
| 11 | ALGO/USD | 0.121 | 69.36 | +0.49% | 0.30x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 12 | SUI/USD | 0.5728 | 66.25 | -0.49% | 0.35x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.10567 | 95.16 | +0.55% | 1.27x | 16445 | STRONG 93/100 | HIGH 55/100 | Watch |
| 2 | PENGU/USD ⭐ | 0.003818 | 91.35 | +0.26% | 1.19x | 8771 | STRONG 91/100 | HIGH 62/100 | Watch |

**Same-run overlap:** CC/USD, PENGU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
