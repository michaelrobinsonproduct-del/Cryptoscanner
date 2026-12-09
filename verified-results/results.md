# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T17:00:31.622562+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48354974279
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 27ab8509be7db9dfea36849766a738b15442be40 (atomic ledger/results publication)
**Ledger generation:** 3567 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 50696.7 | 100.434 | 99.990 | +7.20% | -0.10% | 1.09x | 0.0 | 2026-12-09T17:00:23.523074+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 2 | HYPE/USD | 63.28 | 90.477 | 99.210 | +6.68% | -0.09% | 0.17x | 1.6 | 2026-12-09T17:00:23.523074+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ETH/USD | 1507.18 | 86.166 | 93.020 | +5.52% | -0.30% | 0.46x | 1.2 | 2026-12-09T17:00:23.523074+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | LINK/USD | 7.49463 | 86.160 | 73.078 | +3.15% | -0.38% | 3.22x | 7.9 | 2026-12-09T17:00:23.523074+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 61.98 | 78.213 | 81.170 | +3.85% | -0.42% | 0.91x | 1.6 | 2026-12-09T17:00:23.523074+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XRP/USD | 0.81111 | 77.749 | 75.001 | +2.87% | -0.52% | 1.53x | 0.1 | 2026-12-09T17:00:23.523074+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ZRO/USD | 0.68 | 77.549 | 68.346 | +6.58% | -1.16% | 3.24x | 29.4 | 2026-12-09T17:00:23.523074+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 8 | DOT/USD | 0.5393 | 73.360 | 59.564 | +2.76% | -0.24% | 26.86x | 3.7 | 2026-12-09T17:00:23.523074+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ADA/USD | 0.130826 | 72.227 | 71.990 | +2.59% | -0.34% | 1.20x | 2.3 | 2026-12-09T17:00:23.523074+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 10 | LTC/USD | 36.27 | 71.542 | 78.889 | +3.81% | -0.25% | 0.39x | 5.5 | 2026-12-09T17:00:23.523074+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0495513 | 65.702 | 68.964 | +2.12% | -0.47% | 0.91x | 1.7 | 2026-12-09T17:00:23.523074+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 12 | SUI/USD | 0.6005 | 61.260 | 64.070 | +1.68% | -0.56% | 1.00x | 1.7 | 2026-12-09T17:00:23.523074+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.990 | 50696.7 | -0.10% | 1.09x |
| 2 | HYPE/USD | 99.210 | 63.28 | -0.09% | 0.17x |
| 3 | ETH/USD | 93.020 | 1507.18 | -0.30% | 0.46x |
| 4 | SOL/USD | 81.170 | 61.98 | -0.42% | 0.91x |
| 5 | LTC/USD | 78.889 | 36.27 | -0.25% | 0.39x |
| 6 | XRP/USD | 75.001 | 0.81111 | -0.52% | 1.53x |
| 7 | LINK/USD | 73.078 | 7.49463 | -0.38% | 3.22x |
| 8 | ADA/USD | 71.990 | 0.130826 | -0.34% | 1.20x |
| 9 | XDG/USD | 68.964 | 0.0495513 | -0.47% | 0.91x |
| 10 | ZRO/USD | 68.346 | 0.68 | -1.16% | 3.24x |
| 11 | SUI/USD | 64.070 | 0.6005 | -0.56% | 1.00x |
| 12 | DOT/USD | 59.564 | 0.5393 | -0.24% | 26.86x |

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

- Persisted scans: 3567; predictions: 33532; observations: 2161634.
- Matured sampled outcomes across 1/6/24/48h: 94099; gap abstentions: 36325. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 48354974279 · **Generation:** 3567 · **Legacy run:** 48354974279
**Main quote time:** 2026-12-09T17:00:31.622562+00:00 · **Legacy report time:** 2026-12-09T17:01:03.975985+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 50696.7 | 100.43 | -0.10% | 1.09x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 2 | HYPE/USD | 63.28 | 90.48 | -0.09% | 0.17x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 3 | ETH/USD | 1507.18 | 86.17 | -0.30% | 0.46x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 4 | LINK/USD | 7.49463 | 86.16 | -0.38% | 3.22x | STRONG 73/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD | 61.98 | 78.21 | -0.42% | 0.91x | WEAK 44/100 | HIGH 68/100 | Watch |
| 6 | XRP/USD | 0.81111 | 77.75 | -0.52% | 1.53x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 7 | ZRO/USD | 0.68 | 77.55 | -1.16% | 3.24x | MODERATE 59/100 | VERY_HIGH 77/100 | Watch |
| 8 | DOT/USD | 0.5393 | 73.36 | -0.24% | 26.86x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 9 | ADA/USD | 0.130826 | 72.23 | -0.34% | 1.20x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 10 | LTC/USD | 36.27 | 71.54 | -0.25% | 0.39x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 11 | XDG/USD | 0.0495513 | 65.70 | -0.47% | 0.91x | WEAK 38/100 | HIGH 68/100 | Watch |
| 12 | SUI/USD | 0.6005 | 61.26 | -0.56% | 1.00x | WEAK 41/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.002479 | 81.15 | +0.08% | 2.81x | 2818 | STRONG 81/100 | HIGH 66/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
