# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T12:22:05.438476+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53295874194
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1a954fc6b7ce2f13e70487e9bf64707439fcfacd (atomic ledger/results publication)
**Ledger generation:** 6248 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.091177 | 69.576 | 56.572 | +3.03% | -0.40% | 3.97x | 0.1 | 2027-01-02T12:21:59.652402+00:00 | Not calibrated | MODERATE 65/100 | HIGH 66/100 | Watch | WATCH |
| 2 | STRK/USD | 0.07456 | 64.811 | 66.607 | +2.14% | +0.43% | 0.61x | 6.7 | 2027-01-02T12:21:59.652402+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | GRASS/USD | 0.3611 | 59.909 | 66.421 | +6.02% | +0.28% | 0.21x | 16.7 | 2027-01-02T12:21:59.652402+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | WLD/USD | 0.2193 | 49.326 | 45.812 | +1.95% | +0.18% | 1.26x | 9.1 | 2027-01-02T12:21:59.652402+00:00 | Not calibrated | MODERATE 50/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.00355 | 47.411 | 51.272 | +0.71% | +0.20% | 0.52x | 8.5 | 2027-01-02T12:21:59.652402+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.75453 | 45.553 | 43.004 | +0.55% | +0.20% | 1.16x | 10.9 | 2027-01-02T12:21:59.652402+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.10797 | 44.914 | 58.901 | +1.29% | -0.91% | 0.06x | 10.2 | 2027-01-02T12:21:59.652402+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 66.607 | 0.07456 | +0.43% | 0.61x |
| 2 | GRASS/USD | 66.421 | 0.3611 | +0.28% | 0.21x |
| 3 | ALGO/USD | 58.901 | 0.10797 | -0.91% | 0.06x |
| 4 | CAP/USD | 56.572 | 0.091177 | -0.40% | 3.97x |
| 5 | PUMP/USD | 51.272 | 0.00355 | +0.20% | 0.52x |
| 6 | WLD/USD | 45.812 | 0.2193 | +0.18% | 1.26x |
| 7 | DGAI/USD | 43.004 | 0.75453 | +0.20% | 1.16x |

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

- Persisted scans: 6248; predictions: 60486; observations: 3773727.
- Matured sampled outcomes across 1/6/24/48h: 189578; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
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

**Writer:** 53295874194 · **Generation:** 6248 · **Legacy run:** 53295874194
**Main quote time:** 2027-01-02T12:22:05.438476+00:00 · **Legacy report time:** 2027-01-02T12:22:53.420100+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD | 0.091177 | 69.58 | -0.40% | 3.97x | MODERATE 65/100 | HIGH 66/100 | Watch |
| 2 | STRK/USD | 0.07456 | 64.81 | +0.43% | 0.61x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 3 | GRASS/USD | 0.3611 | 59.91 | +0.28% | 0.21x | MODERATE 55/100 | VERY_HIGH 81/100 | Watch |
| 4 | WLD/USD ⭐ | 0.2193 | 49.33 | +0.18% | 1.26x | MODERATE 60/100 | HIGH 55/100 | Watch |
| 5 | PUMP/USD | 0.00355 | 47.41 | +0.20% | 0.52x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 6 | DGAI/USD ⭐ | 0.75453 | 45.55 | +0.20% | 1.16x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 7 | ALGO/USD | 0.10797 | 44.91 | -0.91% | 0.06x | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENJ/USD | 0.01956 | 64.38 | +0.15% | 1.40x | 1654 | MODERATE 52/100 | EXTREME 89/100 | Do nothing |
| 2 | WLD/USD ⭐ | 0.2193 | 56.93 | +0.18% | 1.26x | 4125 | MODERATE 63/100 | HIGH 55/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.75415 | 45.81 | +0.20% | 1.16x | 41170 | MODERATE 58/100 | HIGH 62/100 | Watch |

**Same-run overlap:** WLD/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
