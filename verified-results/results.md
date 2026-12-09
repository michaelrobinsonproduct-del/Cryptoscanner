# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T13:19:11.797488+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48310111775
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7402310d4ea2143757afee6706eed0fc49585b27 (atomic ledger/results publication)
**Ledger generation:** 3548 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 63.27 | 110.090 | 99.209 | +6.66% | +0.61% | 1.79x | 1.6 | 2026-12-09T13:19:05.590718+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XRP/USD | 0.81242 | 91.058 | 74.749 | +3.03% | +0.26% | 2.91x | 3.0 | 2026-12-09T13:19:05.590718+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 49612.6 | 89.882 | 88.787 | +4.90% | -0.16% | 1.19x | 1.1 | 2026-12-09T13:19:05.590718+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ETH/USD | 1473.33 | 79.027 | 74.585 | +3.15% | +0.01% | 1.44x | 4.9 | 2026-12-09T13:19:05.590718+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SOL/USD | 62.07 | 78.184 | 81.421 | +4.00% | +0.21% | 0.57x | 3.2 | 2026-12-09T13:19:05.590718+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | LTC/USD | 36 | 77.348 | 73.458 | +3.03% | +0.42% | 1.18x | 5.6 | 2026-12-09T13:19:05.590718+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 7 | TRUST/USD | 0.07448 | 73.934 | 81.055 | +5.87% | -0.40% | 0.49x | 13.4 | 2026-12-09T13:19:05.590718+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | XMR/USD | 355.54 | 71.565 | 68.497 | +2.51% | +0.09% | 1.26x | 8.2 | 2026-12-09T13:19:05.590718+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 9 | LINK/USD | 7.45431 | 71.189 | 71.817 | +2.59% | -0.09% | 0.98x | 2.7 | 2026-12-09T13:19:05.590718+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ANTS/USD | 0.3216 | 69.074 | 75.315 | +6.70% | -0.16% | 0.45x | 9.3 | 2026-12-09T13:19:05.590718+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | ZEC/USD | 792.34 | 62.258 | 69.383 | +2.94% | +0.28% | 0.15x | 12.4 | 2026-12-09T13:19:05.590718+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5983 | 54.345 | 54.871 | +1.30% | -0.05% | 0.97x | 1.7 | 2026-12-09T13:19:05.590718+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 99.209 | 63.27 | +0.61% | 1.79x |
| 2 | XBT/USD | 88.787 | 49612.6 | -0.16% | 1.19x |
| 3 | SOL/USD | 81.421 | 62.07 | +0.21% | 0.57x |
| 4 | TRUST/USD | 81.055 | 0.07448 | -0.40% | 0.49x |
| 5 | ANTS/USD | 75.315 | 0.3216 | -0.16% | 0.45x |
| 6 | XRP/USD | 74.749 | 0.81242 | +0.26% | 2.91x |
| 7 | ETH/USD | 74.585 | 1473.33 | +0.01% | 1.44x |
| 8 | LTC/USD | 73.458 | 36 | +0.42% | 1.18x |
| 9 | LINK/USD | 71.817 | 7.45431 | -0.09% | 0.98x |
| 10 | ZEC/USD | 69.383 | 792.34 | +0.28% | 0.15x |
| 11 | XMR/USD | 68.497 | 355.54 | +0.09% | 1.26x |
| 12 | SUI/USD | 54.871 | 0.5983 | -0.05% | 0.97x |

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

- Persisted scans: 3548; predictions: 33304; observations: 2150293.
- Matured sampled outcomes across 1/6/24/48h: 93627; gap abstentions: 36061. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48310111775 · **Generation:** 3548 · **Legacy run:** 48310111775
**Main quote time:** 2026-12-09T13:19:11.797488+00:00 · **Legacy report time:** 2026-12-09T13:19:49.484792+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63.27 | 110.09 | +0.61% | 1.79x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.81242 | 91.06 | +0.26% | 2.91x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD | 49612.6 | 89.88 | -0.16% | 1.19x | MODERATE 55/100 | HIGH 68/100 | Watch |
| 4 | ETH/USD | 1473.33 | 79.03 | +0.01% | 1.44x | STRONG 75/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD | 62.07 | 78.18 | +0.21% | 0.57x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 6 | LTC/USD ⭐ | 36 | 77.35 | +0.42% | 1.18x | STRONG 84/100 | HIGH 62/100 | Watch |
| 7 | TRUST/USD | 0.07448 | 73.93 | -0.40% | 0.49x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |
| 8 | XMR/USD | 355.54 | 71.57 | +0.09% | 1.26x | MODERATE 61/100 | HIGH 55/100 | Watch |
| 9 | LINK/USD | 7.45431 | 71.19 | -0.09% | 0.98x | WEAK 41/100 | HIGH 68/100 | Watch |
| 10 | ANTS/USD | 0.3216 | 69.07 | -0.16% | 0.45x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |
| 11 | ZEC/USD | 792.34 | 62.26 | +0.28% | 0.15x | MODERATE 56/100 | VERY_HIGH 76/100 | Watch |
| 12 | SUI/USD | 0.5983 | 54.34 | -0.05% | 0.97x | WEAK 32/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63.15 | 98.62 | +0.61% | 1.79x | 13502 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.81257 | 95.82 | +0.26% | 2.91x | 28336 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | LTC/USD ⭐ | 36.04 | 80.65 | +0.42% | 1.18x | 13788 | STRONG 85/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HYPE/USD, XRP/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
