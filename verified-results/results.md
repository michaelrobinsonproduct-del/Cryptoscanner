# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T16:15:47.506960+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47372794130
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 66087dbba2c53e84c5b9bab786e32adc4a87de0f (atomic ledger/results publication)
**Ledger generation:** 3019 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 600; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02592 | 77.460 | 84.931 | +8.00% | -1.00% | 0.75x | 3.9 | 2026-12-04T16:15:42.461569+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09684 | 76.784 | 70.180 | +3.05% | -1.41% | 2.36x | 12.4 | 2026-12-04T16:15:42.461569+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 3 | STABLE/USD | 0.02269 | 73.489 | 59.368 | +4.80% | -0.18% | 2.84x | 13.2 | 2026-12-04T16:15:42.461569+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | PAXG/USD | 3731.81 | 69.874 | 52.954 | +0.62% | +0.58% | 2.40x | 1.9 | 2026-12-04T16:15:42.461569+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XAUT/USD | 3734.7 | 67.826 | 50.200 | +0.74% | +0.53% | 4.19x | 0.5 | 2026-12-04T16:15:42.461569+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 6 | GBP/USD | 1.29989 | 53.585 | 56.539 | +0.26% | -0.01% | 0.71x | 0.5 | 2026-12-04T16:15:42.461569+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | ASTER/USD | 0.40298 | 46.093 | 34.720 | +0.29% | +0.84% | 1.72x | 8.4 | 2026-12-04T16:15:42.461569+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 8 | WIF/USD | 0.1356 | 28.598 | 27.463 | +0.44% | +0.00% | 1.11x | 14.8 | 2026-12-04T16:15:42.461569+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 9 | MEGA/USD | 0.03728 | 20.168 | 30.229 | +1.22% | -0.40% | 0.19x | 18.8 | 2026-12-04T16:15:42.461569+00:00 | Not calibrated | WEAK 10/100 | EXTREME 94/100 | Do nothing | WATCH |
| 10 | RARE/USD | 0.01098 | 14.983 | 21.525 | +1.29% | -0.27% | 0.48x | 36.5 | 2026-12-04T16:15:42.461569+00:00 | Not calibrated | WEAK 0/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 84.931 | 0.02592 | -1.00% | 0.75x |
| 2 | ALGO/USD | 70.180 | 0.09684 | -1.41% | 2.36x |
| 3 | STABLE/USD | 59.368 | 0.02269 | -0.18% | 2.84x |
| 4 | GBP/USD | 56.539 | 1.29989 | -0.01% | 0.71x |
| 5 | PAXG/USD | 52.954 | 3731.81 | +0.58% | 2.40x |
| 6 | XAUT/USD | 50.200 | 3734.7 | +0.53% | 4.19x |
| 7 | ASTER/USD | 34.720 | 0.40298 | +0.84% | 1.72x |
| 8 | MEGA/USD | 30.229 | 0.03728 | -0.40% | 0.19x |
| 9 | WIF/USD | 27.463 | 0.1356 | +0.00% | 1.11x |
| 10 | RARE/USD | 21.525 | 0.01098 | -0.27% | 0.48x |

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

- Persisted scans: 3019; predictions: 27487; observations: 1831157.
- Matured sampled outcomes across 1/6/24/48h: 75699; gap abstentions: 30138. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47372794130 · **Generation:** 3019 · **Legacy run:** 47372794130
**Main quote time:** 2026-12-04T16:15:47.506960+00:00 · **Legacy report time:** 2026-12-04T16:16:15.798869+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02592 | 77.46 | -1.00% | 0.75x | WEAK 44/100 | HIGH 68/100 | Watch |
| 2 | ALGO/USD | 0.09684 | 76.78 | -1.41% | 2.36x | MODERATE 63/100 | VERY_HIGH 71/100 | Do nothing |
| 3 | STABLE/USD | 0.02269 | 73.49 | -0.18% | 2.84x | MODERATE 62/100 | VERY_HIGH 72/100 | Watch |
| 4 | PAXG/USD ⭐ | 3731.81 | 69.87 | +0.58% | 2.40x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XAUT/USD ⭐ | 3734.7 | 67.83 | +0.53% | 4.19x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 6 | GBP/USD | 1.29989 | 53.59 | -0.01% | 0.71x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | ASTER/USD ⭐ | 0.40298 | 46.09 | +0.84% | 1.72x | STRONG 78/100 | HIGH 55/100 | Consider small entry |
| 8 | WIF/USD | 0.1356 | 28.60 | +0.00% | 1.11x | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing |
| 9 | MEGA/USD | 0.03728 | 20.17 | -0.40% | 0.19x | WEAK 10/100 | EXTREME 94/100 | Do nothing |
| 10 | RARE/USD | 0.01098 | 14.98 | -0.27% | 0.48x | WEAK 0/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XAUT/USD ⭐ | 3734.7 | 62.50 | +0.53% | 4.19x | 5075 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 2 | PAXG/USD ⭐ | 3734.11 | 60.30 | +0.58% | 2.40x | 5498 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | ASTER/USD ⭐ | 0.40318 | 35.58 | +0.84% | 1.72x | 7101 | MODERATE 68/100 | HIGH 61/100 | Watch |

**Same-run overlap:** PAXG/USD, XAUT/USD, ASTER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
