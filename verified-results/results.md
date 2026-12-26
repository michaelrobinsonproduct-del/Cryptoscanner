# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T15:34:20.984513+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51967432462
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 25374d0e5043d00e93f1f5565e77bb904133eb13 (atomic ledger/results publication)
**Ledger generation:** 5486 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ANTS/USD | 0.5386 | 99.322 | 73.830 | +8.46% | +3.67% | 1.72x | 7.4 | 2026-12-26T15:34:16.128011+00:00 | Not calibrated | STRONG 95/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | TAO/USD | 178.7977 | 76.915 | 72.066 | +2.92% | +0.47% | 1.25x | 6.7 | 2026-12-26T15:34:16.128011+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 3 | CAP/USD | 0.107716 | 63.442 | 48.780 | +2.80% | -0.07% | 4.40x | 19.9 | 2026-12-26T15:34:16.128011+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 4 | FUN/USD | 0.00915 | 58.903 | 64.830 | +6.40% | -0.22% | 0.52x | 21.9 | 2026-12-26T15:34:16.128011+00:00 | Not calibrated | WEAK 24/100 | EXTREME 100/100 | Do nothing | WATCH |
| 5 | CC/USD | 0.08988 | 55.362 | 43.241 | +1.32% | -0.58% | 2.68x | 7.8 | 2026-12-26T15:34:16.128011+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 6 | VVV/USD | 33.176 | 41.074 | 48.103 | +2.26% | +0.23% | 0.18x | 6.3 | 2026-12-26T15:34:16.128011+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | AI/USD | 0.01212 | 32.433 | 38.771 | +1.68% | +0.25% | 0.24x | 8.3 | 2026-12-26T15:34:16.128011+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | KAS/USD | 0.02476 | 30.272 | 37.300 | +1.60% | -0.32% | 0.46x | 12.1 | 2026-12-26T15:34:16.128011+00:00 | Not calibrated | WEAK 15/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | DCR/USD | 7.67 | 23.333 | 34.061 | +0.85% | -0.47% | 0.16x | 5.2 | 2026-12-26T15:34:16.128011+00:00 | Not calibrated | WEAK 17/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ANTS/USD | 73.830 | 0.5386 | +3.67% | 1.72x |
| 2 | TAO/USD | 72.066 | 178.7977 | +0.47% | 1.25x |
| 3 | FUN/USD | 64.830 | 0.00915 | -0.22% | 0.52x |
| 4 | CAP/USD | 48.780 | 0.107716 | -0.07% | 4.40x |
| 5 | VVV/USD | 48.103 | 33.176 | +0.23% | 0.18x |
| 6 | CC/USD | 43.241 | 0.08988 | -0.58% | 2.68x |
| 7 | AI/USD | 38.771 | 0.01212 | +0.25% | 0.24x |
| 8 | KAS/USD | 37.300 | 0.02476 | -0.32% | 0.46x |
| 9 | DCR/USD | 34.061 | 7.67 | -0.47% | 0.16x |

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

- Persisted scans: 5486; predictions: 53128; observations: 3312866.
- Matured sampled outcomes across 1/6/24/48h: 160085; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51967432462 · **Generation:** 5486 · **Legacy run:** 51967432462
**Main quote time:** 2026-12-26T15:34:20.984513+00:00 · **Legacy report time:** 2026-12-26T15:34:50.753813+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ANTS/USD ⭐ | 0.5386 | 99.32 | +3.67% | 1.72x | STRONG 100/100 | VERY_HIGH 70/100 | Watch |
| 2 | TAO/USD ⭐ | 178.7977 | 76.92 | +0.47% | 1.25x | STRONG 83/100 | HIGH 55/100 | Watch |
| 3 | CAP/USD | 0.107716 | 63.44 | -0.07% | 4.40x | MODERATE 57/100 | HIGH 67/100 | Watch |
| 4 | FUN/USD | 0.00915 | 58.90 | -0.22% | 0.52x | WEAK 24/100 | EXTREME 100/100 | Do nothing |
| 5 | CC/USD | 0.08988 | 55.36 | -0.58% | 2.68x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 6 | VVV/USD | 33.176 | 41.07 | +0.23% | 0.18x | MODERATE 51/100 | VERY_HIGH 75/100 | Watch |
| 7 | AI/USD | 0.01212 | 32.43 | +0.25% | 0.24x | MODERATE 46/100 | VERY_HIGH 82/100 | Watch |
| 8 | KAS/USD | 0.02476 | 30.27 | -0.32% | 0.46x | WEAK 15/100 | EXTREME 87/100 | Do nothing |
| 9 | DCR/USD | 7.67 | 23.33 | -0.47% | 0.16x | WEAK 17/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 179.0531 | 87.78 | +0.47% | 1.25x | 11099 | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | ANTS/USD ⭐ | 0.539 | 82.54 | +3.67% | 1.72x | 5495 | STRONG 96/100 | VERY_HIGH 70/100 | Watch |

**Same-run overlap:** ANTS/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
