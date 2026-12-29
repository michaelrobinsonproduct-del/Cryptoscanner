# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T08:38:28.011345+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52482772897
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 471a6c66ef298381820e247410c213b137f79bc3 (atomic ledger/results publication)
**Ledger generation:** 5778 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 38.5 | 86.456 | 87.713 | +4.86% | +0.31% | 0.72x | 2.6 | 2026-12-29T08:38:21.624921+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | KMNO/USD | 0.01914 | 69.263 | 73.570 | +8.94% | -0.73% | 0.93x | 5.2 | 2026-12-29T08:38:21.624921+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 3 | ZAMA/USD | 0.03002 | 68.856 | 51.848 | +3.73% | +0.40% | 2.80x | 10.0 | 2026-12-29T08:38:21.624921+00:00 | Not calibrated | STRONG 89/100 | HIGH 67/100 | Watch | WATCH |
| 4 | AKE/USD | 0.0004086 | 55.382 | 62.253 | +9.90% | -0.06% | 0.34x | 29.7 | 2026-12-29T08:38:21.624921+00:00 | Not calibrated | WEAK 23/100 | EXTREME 93/100 | Do nothing | WATCH |
| 5 | NEAR/USD | 2.228 | 53.953 | 60.122 | +0.99% | +0.21% | 0.28x | 3.6 | 2026-12-29T08:38:21.624921+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | HBAR/USD | 0.04584 | 50.228 | 43.426 | +0.88% | +0.39% | 1.48x | 4.4 | 2026-12-29T08:38:21.624921+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5581 | 48.228 | 54.203 | +0.38% | +0.40% | 0.20x | 1.8 | 2026-12-29T08:38:21.624921+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LINK/USD | 7.62038 | 48.140 | 43.607 | +0.52% | +0.38% | 1.26x | 3.9 | 2026-12-29T08:38:21.624921+00:00 | Not calibrated | MODERATE 59/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.10791 | 46.498 | 49.922 | +1.22% | +0.55% | 0.38x | 10.2 | 2026-12-29T08:38:21.624921+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | TRX/USD | 0.285716 | 39.552 | 40.705 | +0.50% | +0.03% | 0.87x | 0.8 | 2026-12-29T08:38:21.624921+00:00 | Not calibrated | WEAK 40/100 | HIGH 62/100 | Watch | WATCH |
| 11 | DGAI/USD | 0.72074 | 36.082 | 38.119 | +0.36% | -0.18% | 0.89x | 15.7 | 2026-12-29T08:38:21.624921+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 87.713 | 38.5 | +0.31% | 0.72x |
| 2 | KMNO/USD | 73.570 | 0.01914 | -0.73% | 0.93x |
| 3 | AKE/USD | 62.253 | 0.0004086 | -0.06% | 0.34x |
| 4 | NEAR/USD | 60.122 | 2.228 | +0.21% | 0.28x |
| 5 | SUI/USD | 54.203 | 0.5581 | +0.40% | 0.20x |
| 6 | ZAMA/USD | 51.848 | 0.03002 | +0.40% | 2.80x |
| 7 | ALGO/USD | 49.922 | 0.10791 | +0.55% | 0.38x |
| 8 | LINK/USD | 43.607 | 7.62038 | +0.38% | 1.26x |
| 9 | HBAR/USD | 43.426 | 0.04584 | +0.39% | 1.48x |
| 10 | TRX/USD | 40.705 | 0.285716 | +0.03% | 0.87x |
| 11 | DGAI/USD | 38.119 | 0.72074 | -0.18% | 0.89x |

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

- Persisted scans: 5778; predictions: 55428; observations: 3489310.
- Matured sampled outcomes across 1/6/24/48h: 168789; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1145 (sampled only; not a success-rate estimate).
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

**Writer:** 52482772897 · **Generation:** 5778 · **Legacy run:** 52482772897
**Main quote time:** 2026-12-29T08:38:28.011345+00:00 · **Legacy report time:** 2026-12-29T08:39:08.057931+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 38.5 | 86.46 | +0.31% | 0.72x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 2 | KMNO/USD | 0.01914 | 69.26 | -0.73% | 0.93x | WEAK 40/100 | VERY_HIGH 80/100 | Watch |
| 3 | ZAMA/USD ⭐ | 0.03002 | 68.86 | +0.40% | 2.80x | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 4 | AKE/USD | 0.0004086 | 55.38 | -0.06% | 0.34x | WEAK 23/100 | EXTREME 93/100 | Do nothing |
| 5 | NEAR/USD | 2.228 | 53.95 | +0.21% | 0.28x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 6 | HBAR/USD | 0.04584 | 50.23 | +0.39% | 1.48x | STRONG 70/100 | HIGH 55/100 | Watch |
| 7 | SUI/USD | 0.5581 | 48.23 | +0.40% | 0.20x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 8 | LINK/USD | 7.62038 | 48.14 | +0.38% | 1.26x | MODERATE 59/100 | HIGH 55/100 | Watch |
| 9 | ALGO/USD | 0.10791 | 46.50 | +0.55% | 0.38x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 10 | TRX/USD | 0.285716 | 39.55 | +0.03% | 0.87x | WEAK 40/100 | HIGH 62/100 | Watch |
| 11 | DGAI/USD | 0.72074 | 36.08 | -0.18% | 0.89x | WEAK 18/100 | VERY_HIGH 74/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZAMA/USD ⭐ | 0.03002 | 65.45 | +0.40% | 2.80x | 1219 | STRONG 98/100 | HIGH 67/100 | Consider small entry |
| 2 | ZEC/USD | 819.64 | 54.90 | +0.10% | 2.83x | 23295 | STRONG 72/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZAMA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
