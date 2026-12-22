# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T08:02:56.408759+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51005674914
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 00b531a601875ac9f4cbe7a51f08328a89758cdf (atomic ledger/results publication)
**Ledger generation:** 4990 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.15481 | 94.589 | 82.007 | +4.83% | +0.76% | 1.88x | 13.6 | 2026-12-22T08:02:50.171068+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.08282 | 70.707 | 54.122 | +3.19% | +0.32% | 4.99x | 9.7 | 2026-12-22T08:02:50.171068+00:00 | Not calibrated | STRONG 90/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | FET/USD | 0.0814 | 60.747 | 44.514 | +3.04% | +0.25% | 3.45x | 24.6 | 2026-12-22T08:02:50.171068+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.73121 | 57.450 | 59.187 | +3.79% | -0.39% | 1.02x | 22.2 | 2026-12-22T08:02:50.171068+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | CAP/USD | 0.09757 | 49.852 | 43.898 | +2.16% | -0.27% | 1.73x | 6.2 | 2026-12-22T08:02:50.171068+00:00 | Not calibrated | MODERATE 45/100 | HIGH 66/100 | Watch | WATCH |
| 6 | DCR/USD | 7.425 | 41.599 | 40.889 | +1.71% | -0.07% | 1.10x | 5.4 | 2026-12-22T08:02:50.171068+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 7 | PROS/USD | 0.6826 | 40.511 | 47.431 | +2.51% | -0.07% | 0.34x | 2.9 | 2026-12-22T08:02:50.171068+00:00 | Not calibrated | WEAK 25/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | PEARL/USD | 1.4471 | 34.555 | 35.796 | +1.97% | +0.01% | 0.87x | 27.1 | 2026-12-22T08:02:50.171068+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 82.007 | 0.15481 | +0.76% | 1.88x |
| 2 | DGAI/USD | 59.187 | 0.73121 | -0.39% | 1.02x |
| 3 | CC/USD | 54.122 | 0.08282 | +0.32% | 4.99x |
| 4 | PROS/USD | 47.431 | 0.6826 | -0.07% | 0.34x |
| 5 | FET/USD | 44.514 | 0.0814 | +0.25% | 3.45x |
| 6 | CAP/USD | 43.898 | 0.09757 | -0.27% | 1.73x |
| 7 | DCR/USD | 40.889 | 7.425 | -0.07% | 1.10x |
| 8 | PEARL/USD | 35.796 | 1.4471 | +0.01% | 0.87x |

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

- Persisted scans: 4990; predictions: 48557; observations: 3015073.
- Matured sampled outcomes across 1/6/24/48h: 142354; gap abstentions: 48689. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 997 (sampled only; not a success-rate estimate).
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

**Writer:** 51005674914 · **Generation:** 4990 · **Legacy run:** 51005674914
**Main quote time:** 2026-12-22T08:02:56.408759+00:00 · **Legacy report time:** 2026-12-22T08:03:41.960528+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.15481 | 94.59 | +0.76% | 1.88x | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.08282 | 70.71 | +0.32% | 4.99x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | FET/USD ⭐ | 0.0814 | 60.75 | +0.25% | 3.45x | STRONG 85/100 | VERY_HIGH 72/100 | Watch |
| 4 | DGAI/USD | 0.73121 | 57.45 | -0.39% | 1.02x | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | CAP/USD | 0.09757 | 49.85 | -0.27% | 1.73x | MODERATE 45/100 | HIGH 66/100 | Watch |
| 6 | DCR/USD | 7.425 | 41.60 | -0.07% | 1.10x | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing |
| 7 | PROS/USD | 0.6826 | 40.51 | -0.07% | 0.34x | WEAK 25/100 | EXTREME 88/100 | Do nothing |
| 8 | PEARL/USD | 1.4471 | 34.56 | +0.01% | 0.87x | WEAK 27/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.15591 | 90.79 | +0.76% | 1.88x | 29939 | STRONG 90/100 | HIGH 67/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.08286 | 73.81 | +0.32% | 4.99x | 5277 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | FET/USD ⭐ | 0.0813 | 69.00 | +0.25% | 3.45x | 4565 | STRONG 90/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** ONDO/USD, CC/USD, FET/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
