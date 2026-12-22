# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T08:08:13.388522+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51006184423
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f15a7a8f4904bcc986a7231869a999fb6cd9996e (atomic ledger/results publication)
**Ledger generation:** 4991 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.15506 | 104.873 | 82.875 | +5.00% | +2.09% | 2.15x | 14.2 | 2026-12-22T08:08:07.994682+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.08301 | 77.269 | 57.645 | +3.43% | +0.92% | 5.51x | 6.0 | 2026-12-22T08:08:07.994682+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | DGAI/USD | 0.7316 | 63.775 | 64.291 | +3.85% | -0.26% | 1.08x | 12.7 | 2026-12-22T08:08:07.994682+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | FET/USD | 0.0811 | 57.997 | 41.780 | +2.66% | +0.74% | 2.25x | 24.7 | 2026-12-22T08:08:07.994682+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | CAP/USD | 0.096847 | 49.848 | 39.676 | +1.40% | +0.05% | 1.99x | 4.0 | 2026-12-22T08:08:07.994682+00:00 | Not calibrated | MODERATE 60/100 | HIGH 60/100 | Watch | WATCH |
| 6 | DCR/USD | 7.428 | 44.681 | 35.690 | +1.75% | -0.17% | 1.99x | 16.2 | 2026-12-22T08:08:07.994682+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.4437 | 32.290 | 34.453 | +1.73% | -0.21% | 0.89x | 26.4 | 2026-12-22T08:08:07.994682+00:00 | Not calibrated | WEAK 11/100 | EXTREME 85/100 | Do nothing | WATCH |
| 8 | PROS/USD | 0.6829 | 31.630 | 36.041 | +2.55% | +0.41% | 0.35x | 26.3 | 2026-12-22T08:08:07.994682+00:00 | Not calibrated | WEAK 36/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 82.875 | 0.15506 | +2.09% | 2.15x |
| 2 | DGAI/USD | 64.291 | 0.7316 | -0.26% | 1.08x |
| 3 | CC/USD | 57.645 | 0.08301 | +0.92% | 5.51x |
| 4 | FET/USD | 41.780 | 0.0811 | +0.74% | 2.25x |
| 5 | CAP/USD | 39.676 | 0.096847 | +0.05% | 1.99x |
| 6 | PROS/USD | 36.041 | 0.6829 | +0.41% | 0.35x |
| 7 | DCR/USD | 35.690 | 7.428 | -0.17% | 1.99x |
| 8 | PEARL/USD | 34.453 | 1.4437 | -0.21% | 0.89x |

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

- Persisted scans: 4991; predictions: 48565; observations: 3015677.
- Matured sampled outcomes across 1/6/24/48h: 142354; gap abstentions: 48697. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 997 (sampled only; not a success-rate estimate).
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

**Writer:** 51006184423 · **Generation:** 4991 · **Legacy run:** 51006184423
**Main quote time:** 2026-12-22T08:08:13.388522+00:00 · **Legacy report time:** 2026-12-22T08:09:03.794524+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.15506 | 104.87 | +2.09% | 2.15x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.08301 | 77.27 | +0.92% | 5.51x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | DGAI/USD | 0.7316 | 63.77 | -0.26% | 1.08x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 4 | FET/USD ⭐ | 0.0811 | 58.00 | +0.74% | 2.25x | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 5 | CAP/USD | 0.096847 | 49.85 | +0.05% | 1.99x | MODERATE 60/100 | HIGH 60/100 | Watch |
| 6 | DCR/USD | 7.428 | 44.68 | -0.17% | 1.99x | WEAK 37/100 | VERY_HIGH 79/100 | Watch |
| 7 | PEARL/USD | 1.4437 | 32.29 | -0.21% | 0.89x | WEAK 11/100 | EXTREME 85/100 | Do nothing |
| 8 | PROS/USD | 0.6829 | 31.63 | +0.41% | 0.35x | WEAK 36/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.15506 | 95.89 | +2.09% | 2.15x | 29954 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.08265 | 72.50 | +0.92% | 5.51x | 5306 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | FET/USD ⭐ | 0.0811 | 64.44 | +0.74% | 2.25x | 4561 | STRONG 87/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** ONDO/USD, CC/USD, FET/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
