# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T17:01:32.178422+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47381182064
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** bb19b48afceda06b3da7845e786c756658aa8dc2 (atomic ledger/results publication)
**Ledger generation:** 3023 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 600; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02586 | 81.904 | 79.188 | +7.75% | -0.08% | 1.31x | 15.5 | 2026-12-04T17:01:26.503419+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 2 | MEGA/USD | 0.03772 | 60.378 | 42.713 | +2.42% | +0.53% | 2.94x | 10.6 | 2026-12-04T17:01:26.503419+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09497 | 58.788 | 56.657 | +1.06% | +0.00% | 1.21x | 11.6 | 2026-12-04T17:01:26.503419+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 2.8413 | 56.840 | 62.099 | +10.81% | +0.43% | 0.26x | 32.5 | 2026-12-04T17:01:26.503419+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | XAUT/USD | 3746.5 | 56.310 | 52.193 | +1.06% | +0.40% | 1.21x | 0.3 | 2026-12-04T17:01:26.503419+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 6 | GBP/USD | 1.30012 | 53.061 | 56.779 | +0.28% | +0.03% | 0.61x | 0.3 | 2026-12-04T17:01:26.503419+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ASTER/USD | 0.40315 | 49.710 | 33.805 | +0.33% | +0.93% | 2.13x | 10.4 | 2026-12-04T17:01:26.503419+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 8 | PAXG/USD | 3743.98 | 48.576 | 54.987 | +0.95% | +0.40% | 0.16x | 1.3 | 2026-12-04T17:01:26.503419+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ARB/USD | 0.1223 | 46.326 | 46.720 | +1.92% | +1.41% | 0.26x | 16.4 | 2026-12-04T17:01:26.503419+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | STABLE/USD | 0.02255 | 39.241 | 41.422 | +4.16% | +0.00% | 0.78x | 40.0 | 2026-12-04T17:01:26.503419+00:00 | Not calibrated | WEAK 25/100 | EXTREME 89/100 | Do nothing | WATCH |
| 11 | XPL/USD | 0.04619 | 36.749 | 35.841 | +1.05% | +0.74% | 0.72x | 8.7 | 2026-12-04T17:01:26.503419+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 79.188 | 0.02586 | -0.08% | 1.31x |
| 2 | PIEVERSE/USD | 62.099 | 2.8413 | +0.43% | 0.26x |
| 3 | GBP/USD | 56.779 | 1.30012 | +0.03% | 0.61x |
| 4 | ALGO/USD | 56.657 | 0.09497 | +0.00% | 1.21x |
| 5 | PAXG/USD | 54.987 | 3743.98 | +0.40% | 0.16x |
| 6 | XAUT/USD | 52.193 | 3746.5 | +0.40% | 1.21x |
| 7 | ARB/USD | 46.720 | 0.1223 | +1.41% | 0.26x |
| 8 | MEGA/USD | 42.713 | 0.03772 | +0.53% | 2.94x |
| 9 | STABLE/USD | 41.422 | 0.02255 | +0.00% | 0.78x |
| 10 | XPL/USD | 35.841 | 0.04619 | +0.74% | 0.72x |
| 11 | ASTER/USD | 33.805 | 0.40315 | +0.93% | 2.13x |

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

- Persisted scans: 3023; predictions: 27521; observations: 1833557.
- Matured sampled outcomes across 1/6/24/48h: 75805; gap abstentions: 30198. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47381182064 · **Generation:** 3023 · **Legacy run:** 47381182064
**Main quote time:** 2026-12-04T17:01:32.178422+00:00 · **Legacy report time:** 2026-12-04T17:01:59.967773+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02586 | 81.90 | -0.08% | 1.31x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 2 | MEGA/USD ⭐ | 0.03772 | 60.38 | +0.53% | 2.94x | STRONG 90/100 | VERY_HIGH 73/100 | Watch |
| 3 | ALGO/USD | 0.09497 | 58.79 | +0.00% | 1.21x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 4 | PIEVERSE/USD | 2.8413 | 56.84 | +0.43% | 0.26x | MODERATE 48/100 | EXTREME 87/100 | Do nothing |
| 5 | XAUT/USD ⭐ | 3746.5 | 56.31 | +0.40% | 1.21x | STRONG 73/100 | HIGH 62/100 | Watch |
| 6 | GBP/USD | 1.30012 | 53.06 | +0.03% | 0.61x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 7 | ASTER/USD ⭐ | 0.40315 | 49.71 | +0.93% | 2.13x | STRONG 85/100 | HIGH 61/100 | Consider small entry |
| 8 | PAXG/USD | 3743.98 | 48.58 | +0.40% | 0.16x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 9 | ARB/USD | 0.1223 | 46.33 | +1.41% | 0.26x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 10 | STABLE/USD | 0.02255 | 39.24 | +0.00% | 0.78x | WEAK 25/100 | EXTREME 89/100 | Do nothing |
| 11 | XPL/USD | 0.04619 | 36.75 | +0.74% | 0.72x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XAUT/USD ⭐ | 3746.5 | 60.18 | +0.40% | 1.21x | 4925 | STRONG 75/100 | HIGH 62/100 | Watch |
| 2 | MEGA/USD ⭐ | 0.03781 | 52.08 | +0.53% | 2.94x | 1216 | STRONG 86/100 | VERY_HIGH 73/100 | Watch |
| 3 | ASTER/USD ⭐ | 0.40315 | 41.34 | +0.93% | 2.13x | 6877 | STRONG 86/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** MEGA/USD, XAUT/USD, ASTER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
