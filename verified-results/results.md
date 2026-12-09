# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T22:49:46.154110+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48423420594
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fc742bf85c8de27ef6e96aceed44f22e1b7fe5c0 (atomic ledger/results publication)
**Ledger generation:** 3599 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 63.96 | 119.262 | 99.218 | +7.82% | +1.01% | 3.49x | 1.6 | 2026-12-09T22:49:40.155662+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 50348.1 | 100.173 | 99.990 | +6.46% | +0.30% | 0.87x | 0.0 | 2026-12-09T22:49:40.155662+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ETH/USD | 1509.83 | 99.170 | 94.883 | +5.70% | +0.21% | 1.33x | 0.1 | 2026-12-09T22:49:40.155662+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 4 | VVV/USD | 24.322 | 87.886 | 83.494 | +5.76% | +0.36% | 1.26x | 6.2 | 2026-12-09T22:49:40.155662+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SOL/USD | 62.27 | 83.897 | 84.576 | +4.34% | +0.26% | 0.80x | 1.6 | 2026-12-09T22:49:40.155662+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 6 | AAVE/USD | 92.09 | 79.339 | 76.515 | +4.04% | +0.39% | 1.09x | 3.3 | 2026-12-09T22:49:40.155662+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 7 | CAP/USD | 0.092758 | 78.666 | 81.602 | +11.25% | -0.33% | 0.87x | 4.5 | 2026-12-09T22:49:40.155662+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 8 | LTC/USD | 35.79 | 76.101 | 68.668 | +2.43% | +0.36% | 1.56x | 5.6 | 2026-12-09T22:49:40.155662+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | ZEC/USD | 772.72 | 75.957 | 56.108 | +0.39% | +0.97% | 6.68x | 3.2 | 2026-12-09T22:49:40.155662+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | ADA/USD | 0.130757 | 74.991 | 69.772 | +2.54% | +0.51% | 1.27x | 6.0 | 2026-12-09T22:49:40.155662+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XRP/USD | 0.81615 | 73.824 | 79.170 | +3.51% | +0.19% | 0.37x | 0.7 | 2026-12-09T22:49:40.155662+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0493846 | 72.748 | 67.326 | +1.77% | +0.58% | 1.25x | 0.2 | 2026-12-09T22:49:40.155662+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.990 | 50348.1 | +0.30% | 0.87x |
| 2 | HYPE/USD | 99.218 | 63.96 | +1.01% | 3.49x |
| 3 | ETH/USD | 94.883 | 1509.83 | +0.21% | 1.33x |
| 4 | SOL/USD | 84.576 | 62.27 | +0.26% | 0.80x |
| 5 | VVV/USD | 83.494 | 24.322 | +0.36% | 1.26x |
| 6 | CAP/USD | 81.602 | 0.092758 | -0.33% | 0.87x |
| 7 | XRP/USD | 79.170 | 0.81615 | +0.19% | 0.37x |
| 8 | AAVE/USD | 76.515 | 92.09 | +0.39% | 1.09x |
| 9 | ADA/USD | 69.772 | 0.130757 | +0.51% | 1.27x |
| 10 | LTC/USD | 68.668 | 35.79 | +0.36% | 1.56x |
| 11 | XDG/USD | 67.326 | 0.0493846 | +0.58% | 1.25x |
| 12 | ZEC/USD | 56.108 | 772.72 | +0.97% | 6.68x |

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

- Persisted scans: 3599; predictions: 33916; observations: 2180768.
- Matured sampled outcomes across 1/6/24/48h: 95186; gap abstentions: 36541. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48423420594 · **Generation:** 3599 · **Legacy run:** 48423420594
**Main quote time:** 2026-12-09T22:49:46.154110+00:00 · **Legacy report time:** 2026-12-09T22:50:13.895076+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63.96 | 119.26 | +1.01% | 3.49x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 50348.1 | 100.17 | +0.30% | 0.87x | STRONG 90/100 | HIGH 62/100 | Watch |
| 3 | ETH/USD | 1509.83 | 99.17 | +0.21% | 1.33x | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | VVV/USD ⭐ | 24.322 | 87.89 | +0.36% | 1.26x | STRONG 89/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD | 62.27 | 83.90 | +0.26% | 0.80x | STRONG 72/100 | HIGH 62/100 | Watch |
| 6 | AAVE/USD | 92.09 | 79.34 | +0.39% | 1.09x | STRONG 75/100 | HIGH 62/100 | Watch |
| 7 | CAP/USD | 0.092758 | 78.67 | -0.33% | 0.87x | WEAK 44/100 | HIGH 68/100 | Watch |
| 8 | LTC/USD | 35.79 | 76.10 | +0.36% | 1.56x | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 9 | ZEC/USD | 772.72 | 75.96 | +0.97% | 6.68x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 10 | ADA/USD | 0.130757 | 74.99 | +0.51% | 1.27x | STRONG 72/100 | HIGH 55/100 | Watch |
| 11 | XRP/USD | 0.81615 | 73.82 | +0.19% | 0.37x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD ⭐ | 0.0493846 | 72.75 | +0.58% | 1.25x | STRONG 81/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 64.02 | 100.00 | +0.65% | 6.10x | 18270 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 50344.4 | 100.00 | +0.17% | 1.27x | 176609 | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | LINK/USD | 7.52016 | 83.29 | +0.47% | 1.73x | 8864 | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 4 | VVV/USD ⭐ | 24.322 | 80.43 | +0.14% | 1.07x | 8338 | STRONG 75/100 | HIGH 62/100 | Watch |
| 5 | XDG/USD ⭐ | 0.0494095 | 75.05 | +0.27% | 1.33x | 9756 | STRONG 93/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD, XBT/USD, VVV/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
