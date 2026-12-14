# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T23:17:40.533876+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49417270307
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a53d09366a6397a302a2d8962309cde23891f6e1 (atomic ledger/results publication)
**Ledger generation:** 4172 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SAPIEN/USD | 0.03849 | 75.953 | 72.001 | +7.01% | +1.02% | 0.88x | 10.4 | 2026-12-14T23:17:35.628106+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | MON/USD | 0.00727 | 75.180 | 72.049 | +7.54% | +0.83% | 0.90x | 27.6 | 2026-12-14T23:17:35.628106+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | FIGHT/USD | 0.04089 | 73.790 | 66.666 | +8.12% | +0.39% | 1.52x | 24.4 | 2026-12-14T23:17:35.628106+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | STRK/USD | 0.04073 | 71.870 | 77.305 | +6.04% | -0.97% | 0.94x | 17.2 | 2026-12-14T23:17:35.628106+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | CRO/USD | 0.03577 | 65.048 | 64.095 | +8.49% | +0.37% | 0.91x | 28.0 | 2026-12-14T23:17:35.628106+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | XDC/USD | 0.02459 | 46.233 | 45.878 | +2.76% | +0.12% | 0.97x | 12.2 | 2026-12-14T23:17:35.628106+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | TRX/USD | 0.277729 | 38.212 | 41.264 | +0.55% | +0.02% | 0.68x | 1.2 | 2026-12-14T23:17:35.628106+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | CAP/USD | 0.128776 | 34.041 | 38.169 | +0.56% | -0.86% | 1.02x | 6.1 | 2026-12-14T23:17:35.628106+00:00 | Not calibrated | WEAK 27/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 77.305 | 0.04073 | -0.97% | 0.94x |
| 2 | MON/USD | 72.049 | 0.00727 | +0.83% | 0.90x |
| 3 | SAPIEN/USD | 72.001 | 0.03849 | +1.02% | 0.88x |
| 4 | FIGHT/USD | 66.666 | 0.04089 | +0.39% | 1.52x |
| 5 | CRO/USD | 64.095 | 0.03577 | +0.37% | 0.91x |
| 6 | XDC/USD | 45.878 | 0.02459 | +0.12% | 0.97x |
| 7 | TRX/USD | 41.264 | 0.277729 | +0.02% | 0.68x |
| 8 | CAP/USD | 38.169 | 0.128776 | -0.86% | 1.02x |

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

- Persisted scans: 4172; predictions: 40107; observations: 2523890.
- Matured sampled outcomes across 1/6/24/48h: 119568; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49417270307 · **Generation:** 4172 · **Legacy run:** 49417270307
**Main quote time:** 2026-12-14T23:17:40.533876+00:00 · **Legacy report time:** 2026-12-14T23:18:04.352399+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SAPIEN/USD | 0.03849 | 75.95 | +1.02% | 0.88x | MODERATE 63/100 | VERY_HIGH 73/100 | Watch |
| 2 | MON/USD | 0.00727 | 75.18 | +0.83% | 0.90x | MODERATE 58/100 | VERY_HIGH 74/100 | Watch |
| 3 | FIGHT/USD ⭐ | 0.04089 | 73.79 | +0.39% | 1.52x | STRONG 82/100 | VERY_HIGH 72/100 | Watch |
| 4 | STRK/USD | 0.04073 | 71.87 | -0.97% | 0.94x | WEAK 36/100 | VERY_HIGH 74/100 | Watch |
| 5 | CRO/USD | 0.03577 | 65.05 | +0.37% | 0.91x | MODERATE 53/100 | VERY_HIGH 79/100 | Watch |
| 6 | XDC/USD | 0.02459 | 46.23 | +0.12% | 0.97x | WEAK 38/100 | VERY_HIGH 73/100 | Watch |
| 7 | TRX/USD | 0.277729 | 38.21 | +0.02% | 0.68x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 8 | CAP/USD | 0.128776 | 34.04 | -0.86% | 1.02x | WEAK 27/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD ⭐ | 0.04089 | 74.74 | +0.39% | 1.52x | 2541 | STRONG 82/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** FIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
