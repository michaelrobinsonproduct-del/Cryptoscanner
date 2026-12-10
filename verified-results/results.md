# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T19:19:53.935417+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48625771033
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 326a7892a07d87f75c6e7521fde7d58ee609cab6 (atomic ledger/results publication)
**Ledger generation:** 3711 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 591; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.099137 | 103.537 | 85.478 | +6.44% | +0.61% | 4.11x | 3.4 | 2026-12-10T19:19:47.960488+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | GRASS/USD | 0.3013 | 80.791 | 71.479 | +6.39% | +1.11% | 1.38x | 16.6 | 2026-12-10T19:19:47.960488+00:00 | Not calibrated | STRONG 80/100 | HIGH 66/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.0979 | 75.185 | 74.971 | +4.07% | -1.26% | 1.65x | 1.0 | 2026-12-10T19:19:47.960488+00:00 | Not calibrated | MODERATE 58/100 | HIGH 65/100 | Do nothing | WATCH |
| 4 | JTO/USD | 0.15964 | 55.208 | 53.774 | +3.93% | -0.13% | 1.21x | 9.4 | 2026-12-10T19:19:47.960488+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 5 | FET/USD | 0.0891 | 53.444 | 54.497 | +2.53% | -0.45% | 1.12x | 11.2 | 2026-12-10T19:19:47.960488+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | STRK/USD | 0.04429 | 51.611 | 57.636 | +2.81% | -1.60% | 1.20x | 9.0 | 2026-12-10T19:19:47.960488+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 7 | MORPHO/USD | 1.29159 | 49.500 | 33.305 | +0.70% | +0.24% | 3.77x | 6.1 | 2026-12-10T19:19:47.960488+00:00 | Not calibrated | STRONG 80/100 | HIGH 67/100 | Watch | WATCH |
| 8 | XPL/USD | 0.02538 | 43.837 | 53.280 | +3.30% | -0.86% | 0.49x | 7.9 | 2026-12-10T19:19:47.960488+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | DGAI/USD | 0.76845 | 28.566 | 31.664 | +0.51% | -0.22% | 0.80x | 32.2 | 2026-12-10T19:19:47.960488+00:00 | Not calibrated | WEAK 9/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 10 | AKE/USD | 0.00055793 | 24.052 | 29.997 | +2.33% | +0.51% | 0.15x | 35.5 | 2026-12-10T19:19:47.960488+00:00 | Not calibrated | WEAK 27/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 85.478 | 0.099137 | +0.61% | 4.11x |
| 2 | ALGO/USD | 74.971 | 0.0979 | -1.26% | 1.65x |
| 3 | GRASS/USD | 71.479 | 0.3013 | +1.11% | 1.38x |
| 4 | STRK/USD | 57.636 | 0.04429 | -1.60% | 1.20x |
| 5 | FET/USD | 54.497 | 0.0891 | -0.45% | 1.12x |
| 6 | JTO/USD | 53.774 | 0.15964 | -0.13% | 1.21x |
| 7 | XPL/USD | 53.280 | 0.02538 | -0.86% | 0.49x |
| 8 | MORPHO/USD | 33.305 | 1.29159 | +0.24% | 3.77x |
| 9 | DGAI/USD | 31.664 | 0.76845 | -0.22% | 0.80x |
| 10 | AKE/USD | 29.997 | 0.00055793 | +0.51% | 0.15x |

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

- Persisted scans: 3711; predictions: 34915; observations: 2247173.
- Matured sampled outcomes across 1/6/24/48h: 98545; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 652 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48625771033 · **Generation:** 3711 · **Legacy run:** 48625771033
**Main quote time:** 2026-12-10T19:19:53.935417+00:00 · **Legacy report time:** 2026-12-10T19:20:44.245749+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD | 0.099137 | 103.54 | +0.61% | 4.11x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | GRASS/USD ⭐ | 0.3013 | 80.79 | +1.11% | 1.38x | STRONG 90/100 | HIGH 66/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.0979 | 75.18 | -1.26% | 1.65x | MODERATE 68/100 | HIGH 65/100 | Do nothing |
| 4 | JTO/USD ⭐ | 0.15964 | 55.21 | -0.13% | 1.21x | MODERATE 48/100 | VERY_HIGH 80/100 | Watch |
| 5 | FET/USD ⭐ | 0.0891 | 53.44 | -0.45% | 1.12x | WEAK 42/100 | VERY_HIGH 74/100 | Watch |
| 6 | STRK/USD | 0.04429 | 51.61 | -1.60% | 1.20x | WEAK 36/100 | VERY_HIGH 72/100 | Do nothing |
| 7 | MORPHO/USD | 1.29159 | 49.50 | +0.24% | 3.77x | STRONG 80/100 | HIGH 67/100 | Watch |
| 8 | XPL/USD | 0.02538 | 43.84 | -0.86% | 0.49x | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | DGAI/USD | 0.76845 | 28.57 | -0.22% | 0.80x | WEAK 9/100 | VERY_HIGH 80/100 | Do nothing |
| 10 | AKE/USD | 0.00055793 | 24.05 | +0.51% | 0.15x | WEAK 27/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09842 | 91.09 | +0.93% | 3.45x | 8729 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | GRASS/USD ⭐ | 0.2999 | 68.54 | +0.20% | 1.46x | 1811 | MODERATE 69/100 | VERY_HIGH 72/100 | Watch |
| 3 | JTO/USD ⭐ | 0.15964 | 67.82 | +0.66% | 1.32x | 2017 | STRONG 84/100 | VERY_HIGH 73/100 | Watch |
| 4 | FET/USD ⭐ | 0.0891 | 60.25 | +0.11% | 1.02x | 6604 | MODERATE 55/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** GRASS/USD, ALGO/USD, JTO/USD, FET/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
