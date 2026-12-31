# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T04:01:00.634424+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52897256927
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 49570765571fe7ce25e81b585bb714bb9bf110ee (atomic ledger/results publication)
**Ledger generation:** 6014 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DASH/USD | 36.11 | 108.479 | 87.816 | +5.54% | +1.13% | 2.58x | 11.9 | 2026-12-31T04:00:52.790330+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.6558 | 94.462 | 84.112 | +4.19% | -0.93% | 4.55x | 0.4 | 2026-12-31T04:00:52.790330+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SUI/USD | 0.5747 | 92.698 | 78.455 | +3.48% | +0.30% | 2.28x | 1.7 | 2026-12-31T04:00:52.790330+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | CC/USD | 0.10567 | 90.313 | 97.636 | +8.57% | -0.53% | 0.53x | 4.7 | 2026-12-31T04:00:52.790330+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | HYPE/USD | 69.51 | 89.582 | 88.895 | +5.05% | +0.35% | 0.90x | 2.9 | 2026-12-31T04:00:52.790330+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.003705 | 87.022 | 92.323 | +6.40% | +0.57% | 0.18x | 8.1 | 2026-12-31T04:00:52.790330+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XBT/USD | 51111.6 | 83.995 | 71.305 | +2.33% | +0.13% | 2.21x | 0.0 | 2026-12-31T04:00:52.790330+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PENGU/USD | 0.003775 | 82.807 | 87.946 | +6.28% | -0.13% | 0.55x | 5.3 | 2026-12-31T04:00:52.790330+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ZEC/USD | 1001.63 | 82.049 | 73.968 | +2.90% | +1.37% | 1.12x | 2.7 | 2026-12-31T04:00:52.790330+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 10 | STRK/USD | 0.08203 | 80.499 | 85.303 | +11.47% | -0.04% | 0.54x | 29.4 | 2026-12-31T04:00:52.790330+00:00 | Not calibrated | WEAK 35/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | ETH/USD | 1644.67 | 73.970 | 76.390 | +3.14% | +0.05% | 0.73x | 1.2 | 2026-12-31T04:00:52.790330+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XLM/USD | 0.11117 | 71.390 | 73.247 | +2.67% | -0.11% | 0.87x | 0.9 | 2026-12-31T04:00:52.790330+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 97.636 | 0.10567 | -0.53% | 0.53x |
| 2 | PUMP/USD | 92.323 | 0.003705 | +0.57% | 0.18x |
| 3 | HYPE/USD | 88.895 | 69.51 | +0.35% | 0.90x |
| 4 | PENGU/USD | 87.946 | 0.003775 | -0.13% | 0.55x |
| 5 | DASH/USD | 87.816 | 36.11 | +1.13% | 2.58x |
| 6 | STRK/USD | 85.303 | 0.08203 | -0.04% | 0.54x |
| 7 | NEAR/USD | 84.112 | 2.6558 | -0.93% | 4.55x |
| 8 | SUI/USD | 78.455 | 0.5747 | +0.30% | 2.28x |
| 9 | ETH/USD | 76.390 | 1644.67 | +0.05% | 0.73x |
| 10 | ZEC/USD | 73.968 | 1001.63 | +1.37% | 1.12x |
| 11 | XLM/USD | 73.247 | 0.11117 | -0.11% | 0.87x |
| 12 | XBT/USD | 71.305 | 51111.6 | +0.13% | 2.21x |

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

- Persisted scans: 6014; predictions: 58188; observations: 3632001.
- Matured sampled outcomes across 1/6/24/48h: 178241; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1190 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52897256927 · **Generation:** 6014 · **Legacy run:** 52897256927
**Main quote time:** 2026-12-31T04:01:00.634424+00:00 · **Legacy report time:** 2026-12-31T04:01:51.180714+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DASH/USD ⭐ | 36.11 | 108.48 | +1.13% | 2.58x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | NEAR/USD | 2.6558 | 94.46 | -0.93% | 4.55x | STRONG 77/100 | HIGH 61/100 | Watch |
| 3 | SUI/USD ⭐ | 0.5747 | 92.70 | +0.30% | 2.28x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | CC/USD | 0.10567 | 90.31 | -0.53% | 0.53x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 5 | HYPE/USD | 69.51 | 89.58 | +0.35% | 0.90x | STRONG 75/100 | HIGH 62/100 | Watch |
| 6 | PUMP/USD | 0.003705 | 87.02 | +0.57% | 0.18x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 7 | XBT/USD ⭐ | 51111.6 | 83.99 | +0.13% | 2.21x | STRONG 97/100 | HIGH 55/100 | Watch |
| 8 | PENGU/USD | 0.003775 | 82.81 | -0.13% | 0.55x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 9 | ZEC/USD | 1001.63 | 82.05 | +1.37% | 1.12x | STRONG 76/100 | HIGH 62/100 | Watch |
| 10 | STRK/USD | 0.08203 | 80.50 | -0.04% | 0.54x | WEAK 35/100 | EXTREME 88/100 | Do nothing |
| 11 | ETH/USD | 1644.67 | 73.97 | +0.05% | 0.73x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | XLM/USD | 0.11117 | 71.39 | -0.11% | 0.87x | WEAK 41/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DASH/USD ⭐ | 36.134 | 94.73 | +1.13% | 2.58x | 8856 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.5748 | 92.95 | +0.30% | 2.28x | 8011 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 51160.3 | 86.30 | +0.13% | 2.21x | 162740 | STRONG 98/100 | HIGH 55/100 | Watch |
| 4 | LINK/USD | 7.8492 | 78.11 | +0.13% | 1.60x | 8626 | STRONG 74/100 | HIGH 55/100 | Watch |

**Same-run overlap:** DASH/USD, SUI/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
