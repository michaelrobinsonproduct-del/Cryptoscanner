# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T13:27:10.902657+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50629886700
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 937fb5f6c93792f3ef771e436e599e3bd3833d53 (atomic ledger/results publication)
**Ledger generation:** 4785 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.005 | 112.105 | 93.704 | +8.50% | +0.68% | 3.76x | 12.6 | 2026-12-20T13:27:04.626702+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | PONS/USD | 0.1674 | 100.717 | 70.117 | +8.84% | +3.82% | 2.15x | 12.0 | 2026-12-20T13:27:04.626702+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 83/100 | Watch | WATCH |
| 3 | PIEVERSE/USD | 3.7908 | 86.401 | 66.305 | +5.43% | +1.02% | 5.07x | 11.0 | 2026-12-20T13:27:04.626702+00:00 | Not calibrated | STRONG 93/100 | HIGH 66/100 | Consider small entry | WATCH |
| 4 | ALGO/USD | 0.10906 | 86.296 | 69.228 | +4.38% | +0.41% | 8.02x | 8.3 | 2026-12-20T13:27:04.626702+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SOL/USD | 61.19 | 78.842 | 64.987 | +1.54% | -0.23% | 9.01x | 1.6 | 2026-12-20T13:27:04.626702+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 6 | EIGEN/USD | 0.0898 | 76.889 | 60.313 | +6.27% | +1.71% | 1.80x | 33.6 | 2026-12-20T13:27:04.626702+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | HYPE/USD | 67.01 | 76.453 | 59.728 | +0.78% | +0.34% | 29.83x | 1.5 | 2026-12-20T13:27:04.626702+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | STRK/USD | 0.04974 | 75.109 | 76.268 | +11.83% | +0.12% | 0.82x | 22.2 | 2026-12-20T13:27:04.626702+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | XRP/USD | 0.79756 | 72.442 | 58.470 | +0.58% | -0.21% | 10.44x | 1.1 | 2026-12-20T13:27:04.626702+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XBT/USD | 47209.8 | 70.489 | 57.507 | +0.36% | -0.40% | 10.22x | 0.0 | 2026-12-20T13:27:04.626702+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0510187 | 68.349 | 52.828 | +1.79% | +0.10% | 63.77x | 4.4 | 2026-12-20T13:27:04.626702+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 12 | ETH/USD | 1570.08 | 67.913 | 56.883 | +0.46% | -0.66% | 2.43x | 2.6 | 2026-12-20T13:27:04.626702+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 93.704 | 31.005 | +0.68% | 3.76x |
| 2 | STRK/USD | 76.268 | 0.04974 | +0.12% | 0.82x |
| 3 | PONS/USD | 70.117 | 0.1674 | +3.82% | 2.15x |
| 4 | ALGO/USD | 69.228 | 0.10906 | +0.41% | 8.02x |
| 5 | PIEVERSE/USD | 66.305 | 3.7908 | +1.02% | 5.07x |
| 6 | SOL/USD | 64.987 | 61.19 | -0.23% | 9.01x |
| 7 | EIGEN/USD | 60.313 | 0.0898 | +1.71% | 1.80x |
| 8 | HYPE/USD | 59.728 | 67.01 | +0.34% | 29.83x |
| 9 | XRP/USD | 58.470 | 0.79756 | -0.21% | 10.44x |
| 10 | XBT/USD | 57.507 | 47209.8 | -0.40% | 10.22x |
| 11 | ETH/USD | 56.883 | 1570.08 | -0.66% | 2.43x |
| 12 | XDG/USD | 52.828 | 0.0510187 | +0.10% | 63.77x |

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

- Persisted scans: 4785; predictions: 47063; observations: 2891301.
- Matured sampled outcomes across 1/6/24/48h: 138943; gap abstentions: 45731. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50629886700 · **Generation:** 4785 · **Legacy run:** 50629886700
**Main quote time:** 2026-12-20T13:27:10.902657+00:00 · **Legacy report time:** 2026-12-20T13:27:50.562405+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 31.005 | 112.11 | +0.68% | 3.76x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | PONS/USD ⭐ | 0.1674 | 100.72 | +3.82% | 2.15x | STRONG 100/100 | VERY_HIGH 83/100 | Watch |
| 3 | PIEVERSE/USD ⭐ | 3.7908 | 86.40 | +1.02% | 5.07x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 4 | ALGO/USD ⭐ | 0.10906 | 86.30 | +0.41% | 8.02x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SOL/USD | 61.19 | 78.84 | -0.23% | 9.01x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 6 | EIGEN/USD ⭐ | 0.0898 | 76.89 | +1.71% | 1.80x | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 7 | HYPE/USD ⭐ | 67.01 | 76.45 | +0.34% | 29.83x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | STRK/USD | 0.04974 | 75.11 | +0.12% | 0.82x | MODERATE 48/100 | VERY_HIGH 74/100 | Watch |
| 9 | XRP/USD | 0.79756 | 72.44 | -0.21% | 10.44x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 10 | XBT/USD | 47209.8 | 70.49 | -0.40% | 10.22x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 11 | XDG/USD ⭐ | 0.0510187 | 68.35 | +0.10% | 63.77x | STRONG 89/100 | HIGH 55/100 | Watch |
| 12 | ETH/USD | 1570.08 | 67.91 | -0.66% | 2.43x | MODERATE 64/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 30.913 | 95.04 | +0.68% | 3.76x | 9289 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10896 | 86.84 | +0.41% | 8.02x | 6942 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PONS/USD ⭐ | 0.1674 | 86.32 | +3.82% | 2.15x | 3688 | STRONG 100/100 | VERY_HIGH 77/100 | Watch |
| 4 | PIEVERSE/USD ⭐ | 3.7908 | 83.34 | +1.02% | 5.07x | 3423 | STRONG 97/100 | VERY_HIGH 72/100 | Watch |
| 5 | EIGEN/USD ⭐ | 0.0898 | 80.25 | +1.71% | 1.80x | 3375 | STRONG 85/100 | VERY_HIGH 72/100 | Watch |
| 6 | NIGHT/USD | 0.04022 | 77.67 | +0.53% | 1.48x | 12964 | STRONG 84/100 | HIGH 55/100 | Watch |
| 7 | XDG/USD ⭐ | 0.0510049 | 72.26 | +0.10% | 63.77x | 5660 | STRONG 91/100 | HIGH 55/100 | Watch |
| 8 | HYPE/USD ⭐ | 67 | 67.25 | +0.34% | 29.83x | 7605 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 9 | PEARL/USD | 1.505 | 66.18 | +1.60% | 1.19x | 7681 | MODERATE 58/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** VVV/USD, PONS/USD, PIEVERSE/USD, ALGO/USD, EIGEN/USD, HYPE/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
