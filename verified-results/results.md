# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T04:14:32.113712+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48711112503
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9238a16e28dc3927f85c73835b0add2261e29469 (atomic ledger/results publication)
**Ledger generation:** 3756 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.121182 | 93.405 | 71.541 | +3.32% | +1.37% | 8.15x | 4.1 | 2026-12-11T04:14:24.055840+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.09966 | 89.978 | 72.448 | +3.21% | +0.51% | 3.40x | 10.0 | 2026-12-11T04:14:24.055840+00:00 | Not calibrated | STRONG 95/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | SUI/USD | 0.5787 | 76.610 | 58.991 | +1.49% | +0.52% | 36.95x | 3.5 | 2026-12-11T04:14:24.055840+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ZEC/USD | 750.13 | 75.972 | 56.638 | +0.31% | +0.87% | 5.05x | 1.1 | 2026-12-11T04:14:24.055840+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | LTC/USD | 36.92 | 75.499 | 69.580 | +2.47% | +0.58% | 1.30x | 5.4 | 2026-12-11T04:14:24.055840+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 58.23 | 73.906 | 57.523 | +0.48% | +0.28% | 2.57x | 1.7 | 2026-12-11T04:14:24.055840+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | NEAR/USD | 2.6364 | 59.430 | 57.858 | +0.68% | +0.68% | 0.82x | 3.8 | 2026-12-11T04:14:24.055840+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0476306 | 55.495 | 53.403 | +1.57% | +0.50% | 0.96x | 0.5 | 2026-12-11T04:14:24.055840+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XMR/USD | 349.01 | 55.150 | 58.349 | +1.61% | -0.11% | 0.73x | 8.0 | 2026-12-11T04:14:24.055840+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | STRK/USD | 0.04321 | 54.555 | 56.428 | +2.54% | -0.35% | 0.99x | 6.9 | 2026-12-11T04:14:24.055840+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | ETH/USD | 1457.55 | 53.225 | 59.466 | +0.64% | +0.32% | 0.21x | 0.1 | 2026-12-11T04:14:24.055840+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XRP/USD | 0.78369 | 52.715 | 57.968 | +0.43% | +0.26% | 0.34x | 0.1 | 2026-12-11T04:14:24.055840+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 72.448 | 0.09966 | +0.51% | 3.40x |
| 2 | XLM/USD | 71.541 | 0.121182 | +1.37% | 8.15x |
| 3 | LTC/USD | 69.580 | 36.92 | +0.58% | 1.30x |
| 4 | ETH/USD | 59.466 | 1457.55 | +0.32% | 0.21x |
| 5 | SUI/USD | 58.991 | 0.5787 | +0.52% | 36.95x |
| 6 | XMR/USD | 58.349 | 349.01 | -0.11% | 0.73x |
| 7 | XRP/USD | 57.968 | 0.78369 | +0.26% | 0.34x |
| 8 | NEAR/USD | 57.858 | 2.6364 | +0.68% | 0.82x |
| 9 | SOL/USD | 57.523 | 58.23 | +0.28% | 2.57x |
| 10 | ZEC/USD | 56.638 | 750.13 | +0.87% | 5.05x |
| 11 | STRK/USD | 56.428 | 0.04321 | -0.35% | 0.99x |
| 12 | XDG/USD | 53.403 | 0.0476306 | +0.50% | 0.96x |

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

- Persisted scans: 3756; predictions: 35326; observations: 2273927.
- Matured sampled outcomes across 1/6/24/48h: 100468; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 674 (sampled only; not a success-rate estimate).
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

**Writer:** 48711112503 · **Generation:** 3756 · **Legacy run:** 48711112503
**Main quote time:** 2026-12-11T04:14:32.113712+00:00 · **Legacy report time:** 2026-12-11T04:15:04.875225+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.121182 | 93.40 | +1.37% | 8.15x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.09966 | 89.98 | +0.51% | 3.40x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.5787 | 76.61 | +0.52% | 36.95x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ZEC/USD | 750.13 | 75.97 | +0.87% | 5.05x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 5 | LTC/USD ⭐ | 36.92 | 75.50 | +0.58% | 1.30x | STRONG 93/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD | 58.23 | 73.91 | +0.28% | 2.57x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 7 | NEAR/USD | 2.6364 | 59.43 | +0.68% | 0.82x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 8 | XDG/USD | 0.0476306 | 55.50 | +0.50% | 0.96x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 9 | XMR/USD | 349.01 | 55.15 | -0.11% | 0.73x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | STRK/USD | 0.04321 | 54.56 | -0.35% | 0.99x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 11 | ETH/USD | 1457.55 | 53.23 | +0.32% | 0.21x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | XRP/USD | 0.78369 | 52.72 | +0.26% | 0.34x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.121177 | 95.32 | +2.20% | 14.81x | 8115 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.09966 | 83.23 | +0.63% | 2.46x | 14397 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | LTC/USD ⭐ | 36.94 | 74.43 | +0.58% | 1.30x | 14329 | STRONG 92/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD ⭐ | 0.5788 | 74.27 | +0.82% | 28.16x | 4769 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD | 46953.2 | 57.31 | +0.72% | 1.31x | 139748 | STRONG 74/100 | HIGH 55/100 | Watch |
| 6 | CAP/USD | 0.102416 | 55.50 | +0.55% | 1.25x | 9910 | MODERATE 53/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** XLM/USD, ALGO/USD, SUI/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
