# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T21:05:23.571636+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47424123203
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 53aca7dd78dcc13f455b82a091c9205db3c8539f (atomic ledger/results publication)
**Ledger generation:** 3043 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 603; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09654 | 92.231 | 72.071 | +2.73% | +3.45% | 1.29x | 4.1 | 2026-12-04T21:05:17.483436+00:00 | Not calibrated | STRONG 81/100 | HIGH 65/100 | Watch | WATCH |
| 2 | ZEC/USD | 975.92 | 90.172 | 73.673 | +3.46% | +1.74% | 1.78x | 11.1 | 2026-12-04T21:05:17.483436+00:00 | Not calibrated | STRONG 85/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | XDC/USD | 0.02557 | 80.324 | 83.967 | +6.54% | +0.31% | 0.48x | 3.9 | 2026-12-04T21:05:17.483436+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PAXG/USD | 3755.29 | 60.397 | 61.873 | +1.26% | -0.12% | 0.91x | 1.2 | 2026-12-04T21:05:17.483436+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ARB/USD | 0.1228 | 55.513 | 50.743 | +2.33% | +1.57% | 0.69x | 16.3 | 2026-12-04T21:05:17.483436+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XAUT/USD | 3759 | 50.224 | 54.818 | +1.40% | -0.01% | 0.55x | 0.3 | 2026-12-04T21:05:17.483436+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | VVV/USD | 22.898 | 48.166 | 53.004 | +1.01% | +0.38% | 0.33x | 9.2 | 2026-12-04T21:05:17.483436+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | WIF/USD | 0.1377 | 37.532 | 35.246 | +2.00% | +1.77% | 0.34x | 21.8 | 2026-12-04T21:05:17.483436+00:00 | Not calibrated | WEAK 39/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | XPL/USD | 0.04631 | 36.805 | 38.772 | +1.31% | +1.05% | 0.28x | 6.5 | 2026-12-04T21:05:17.483436+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 83.967 | 0.02557 | +0.31% | 0.48x |
| 2 | ZEC/USD | 73.673 | 975.92 | +1.74% | 1.78x |
| 3 | ALGO/USD | 72.071 | 0.09654 | +3.45% | 1.29x |
| 4 | PAXG/USD | 61.873 | 3755.29 | -0.12% | 0.91x |
| 5 | XAUT/USD | 54.818 | 3759 | -0.01% | 0.55x |
| 6 | VVV/USD | 53.004 | 22.898 | +0.38% | 0.33x |
| 7 | ARB/USD | 50.743 | 0.1228 | +1.57% | 0.69x |
| 8 | XPL/USD | 38.772 | 0.04631 | +1.05% | 0.28x |
| 9 | WIF/USD | 35.246 | 0.1377 | +1.77% | 0.34x |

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

- Persisted scans: 3043; predictions: 27683; observations: 1845575.
- Matured sampled outcomes across 1/6/24/48h: 76425; gap abstentions: 30474. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47424123203 · **Generation:** 3043 · **Legacy run:** 47424123203
**Main quote time:** 2026-12-04T21:05:23.571636+00:00 · **Legacy report time:** 2026-12-04T21:05:51.539150+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09654 | 92.23 | +3.45% | 1.29x | STRONG 91/100 | HIGH 65/100 | Watch |
| 2 | ZEC/USD ⭐ | 975.92 | 90.17 | +1.74% | 1.78x | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 3 | XDC/USD | 0.02557 | 80.32 | +0.31% | 0.48x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 4 | PAXG/USD | 3755.29 | 60.40 | -0.12% | 0.91x | WEAK 35/100 | HIGH 68/100 | Watch |
| 5 | ARB/USD | 0.1228 | 55.51 | +1.57% | 0.69x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 6 | XAUT/USD | 3759 | 50.22 | -0.01% | 0.55x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | VVV/USD | 22.898 | 48.17 | +0.38% | 0.33x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 8 | WIF/USD | 0.1377 | 37.53 | +1.77% | 0.34x | WEAK 39/100 | EXTREME 87/100 | Do nothing |
| 9 | XPL/USD | 0.04631 | 36.81 | +1.05% | 0.28x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 977.2 | 88.46 | +1.74% | 1.78x | 73228 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.09654 | 78.99 | +3.45% | 1.29x | 31552 | STRONG 84/100 | HIGH 65/100 | Watch |

**Same-run overlap:** ALGO/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
