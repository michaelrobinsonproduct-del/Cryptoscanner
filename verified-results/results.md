# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T15:43:03.924299+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51098557614
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 72a2800d86bc71cb07915229e0c411efee79c765 (atomic ledger/results publication)
**Ledger generation:** 5036 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 590; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10426 | 97.483 | 93.274 | +8.16% | +1.10% | 0.87x | 13.5 | 2026-12-22T15:42:56.984779+00:00 | Not calibrated | STRONG 74/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15186 | 80.306 | 68.874 | +2.83% | +0.46% | 1.91x | 11.9 | 2026-12-22T15:42:56.984779+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | LTC/USD | 42.32 | 78.655 | 58.401 | +1.58% | +1.05% | 4.88x | 4.7 | 2026-12-22T15:42:56.984779+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XBT/USD | 45535.9 | 75.136 | 63.360 | +1.20% | +0.50% | 1.93x | 0.0 | 2026-12-22T15:42:56.984779+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | DGAI/USD | 0.73245 | 73.548 | 68.041 | +3.97% | +0.39% | 1.36x | 6.3 | 2026-12-22T15:42:56.984779+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 6 | TRX/USD | 0.279426 | 67.136 | 51.614 | +0.71% | +0.10% | 4.93x | 0.6 | 2026-12-22T15:42:56.984779+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.4494 | 66.984 | 50.847 | +2.14% | +0.23% | 5.99x | 0.7 | 2026-12-22T15:42:56.984779+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Watch | WATCH |
| 8 | HYPE/USD | 65.37 | 59.246 | 55.617 | +0.31% | +0.89% | 0.92x | 3.1 | 2026-12-22T15:42:56.984779+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 9 | DCR/USD | 7.466 | 58.431 | 42.827 | +2.27% | +0.12% | 3.17x | 8.0 | 2026-12-22T15:42:56.984779+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 10 | CC/USD | 0.08295 | 56.325 | 59.046 | +3.35% | +0.41% | 0.52x | 7.2 | 2026-12-22T15:42:56.984779+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | BNB/USD | 444.04 | 48.809 | 39.641 | +0.69% | +0.32% | 1.76x | 3.6 | 2026-12-22T15:42:56.984779+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 12 | CRV/USD | 0.13054 | 33.400 | 34.242 | +1.09% | +0.67% | 0.58x | 12.3 | 2026-12-22T15:42:56.984779+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.274 | 0.10426 | +1.10% | 0.87x |
| 2 | ONDO/USD | 68.874 | 0.15186 | +0.46% | 1.91x |
| 3 | DGAI/USD | 68.041 | 0.73245 | +0.39% | 1.36x |
| 4 | XBT/USD | 63.360 | 45535.9 | +0.50% | 1.93x |
| 5 | CC/USD | 59.046 | 0.08295 | +0.41% | 0.52x |
| 6 | LTC/USD | 58.401 | 42.32 | +1.05% | 4.88x |
| 7 | HYPE/USD | 55.617 | 65.37 | +0.89% | 0.92x |
| 8 | TRX/USD | 51.614 | 0.279426 | +0.10% | 4.93x |
| 9 | PEARL/USD | 50.847 | 1.4494 | +0.23% | 5.99x |
| 10 | DCR/USD | 42.827 | 7.466 | +0.12% | 3.17x |
| 11 | BNB/USD | 39.641 | 444.04 | +0.32% | 1.76x |
| 12 | CRV/USD | 34.242 | 0.13054 | +0.67% | 0.58x |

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

- Persisted scans: 5036; predictions: 49077; observations: 3042210.
- Matured sampled outcomes across 1/6/24/48h: 143526; gap abstentions: 49027. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1002 (sampled only; not a success-rate estimate).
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

**Writer:** 51098557614 · **Generation:** 5036 · **Legacy run:** 51098557614
**Main quote time:** 2026-12-22T15:43:03.924299+00:00 · **Legacy report time:** 2026-12-22T15:43:55.411950+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10426 | 97.48 | +1.10% | 0.87x | STRONG 74/100 | HIGH 68/100 | Watch |
| 2 | ONDO/USD ⭐ | 0.15186 | 80.31 | +0.46% | 1.91x | STRONG 90/100 | HIGH 61/100 | Consider small entry |
| 3 | LTC/USD ⭐ | 42.32 | 78.65 | +1.05% | 4.88x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 45535.9 | 75.14 | +0.50% | 1.93x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 5 | DGAI/USD ⭐ | 0.73245 | 73.55 | +0.39% | 1.36x | STRONG 92/100 | HIGH 55/100 | Watch |
| 6 | TRX/USD ⭐ | 0.279426 | 67.14 | +0.10% | 4.93x | STRONG 89/100 | HIGH 55/100 | Watch |
| 7 | PEARL/USD ⭐ | 1.4494 | 66.98 | +0.23% | 5.99x | STRONG 98/100 | HIGH 60/100 | Consider small entry |
| 8 | HYPE/USD | 65.37 | 59.25 | +0.89% | 0.92x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 9 | DCR/USD ⭐ | 7.466 | 58.43 | +0.12% | 3.17x | STRONG 84/100 | HIGH 67/100 | Watch |
| 10 | CC/USD | 0.08295 | 56.32 | +0.41% | 0.52x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 11 | BNB/USD | 444.04 | 48.81 | +0.32% | 1.76x | MODERATE 69/100 | HIGH 60/100 | Watch |
| 12 | CRV/USD | 0.13054 | 33.40 | +0.67% | 0.58x | WEAK 42/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.73279 | 80.63 | +0.39% | 1.36x | 42019 | STRONG 90/100 | HIGH 61/100 | Watch |
| 2 | ONDO/USD ⭐ | 0.15171 | 74.78 | +0.46% | 1.91x | 24889 | STRONG 87/100 | HIGH 61/100 | Consider small entry |
| 3 | PEARL/USD ⭐ | 1.4494 | 73.67 | +0.23% | 5.99x | 6801 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | LTC/USD ⭐ | 42.23 | 71.61 | +1.05% | 4.88x | 12089 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 45503.4 | 70.65 | +0.50% | 1.93x | 154655 | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 6 | TRX/USD ⭐ | 0.279317 | 60.38 | +0.10% | 4.93x | 5442 | STRONG 85/100 | HIGH 55/100 | Watch |
| 7 | DCR/USD ⭐ | 7.472 | 59.20 | +0.12% | 3.17x | 3019 | STRONG 85/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ONDO/USD, LTC/USD, XBT/USD, DGAI/USD, TRX/USD, PEARL/USD, DCR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
