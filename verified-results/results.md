# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T08:05:48.782923+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52078337111
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 58c4371c4c2b1b9e620d25e6e2a807659be625bb (atomic ledger/results publication)
**Ledger generation:** 5553 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06466 | 77.499 | 73.470 | +5.98% | +0.02% | 1.40x | 13.9 | 2026-12-27T08:05:40.492548+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 807.45 | 70.815 | 56.586 | +0.47% | -0.15% | 4.76x | 3.5 | 2026-12-27T08:05:40.492548+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 49525.7 | 58.175 | 58.222 | +0.46% | +0.06% | 0.96x | 0.0 | 2026-12-27T08:05:40.492548+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 4 | SOL/USD | 60.2 | 57.708 | 57.440 | +0.47% | -0.05% | 1.05x | 1.7 | 2026-12-27T08:05:40.492548+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ETH/USD | 1588.34 | 57.087 | 58.557 | +0.65% | +0.05% | 0.83x | 2.0 | 2026-12-27T08:05:40.492548+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ADA/USD | 0.127401 | 52.362 | 37.213 | +0.32% | +0.03% | 6.81x | 4.4 | 2026-12-27T08:05:40.492548+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.699 | 51.166 | 50.001 | +1.44% | -0.15% | 1.19x | 6.6 | 2026-12-27T08:05:40.492548+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XRP/USD | 0.80613 | 48.979 | 56.430 | +0.26% | -0.01% | 0.26x | 0.7 | 2026-12-27T08:05:40.492548+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | NIGHT/USD | 0.03893 | 46.066 | 47.717 | +1.54% | -0.71% | 1.19x | 5.1 | 2026-12-27T08:05:40.492548+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | SUI/USD | 0.573 | 41.063 | 46.781 | +0.49% | -0.03% | 0.45x | 1.7 | 2026-12-27T08:05:40.492548+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ALGO/USD | 0.10746 | 39.990 | 48.343 | +1.22% | +0.23% | 0.05x | 1.9 | 2026-12-27T08:05:40.492548+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | UNI/USD | 4.5966 | 38.898 | 45.352 | +1.16% | +0.52% | 0.10x | 5.2 | 2026-12-27T08:05:40.492548+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 73.470 | 0.06466 | +0.02% | 1.40x |
| 2 | ETH/USD | 58.557 | 1588.34 | +0.05% | 0.83x |
| 3 | XBT/USD | 58.222 | 49525.7 | +0.06% | 0.96x |
| 4 | SOL/USD | 57.440 | 60.2 | -0.05% | 1.05x |
| 5 | ZEC/USD | 56.586 | 807.45 | -0.15% | 4.76x |
| 6 | XRP/USD | 56.430 | 0.80613 | -0.01% | 0.26x |
| 7 | DGAI/USD | 50.001 | 0.699 | -0.15% | 1.19x |
| 8 | ALGO/USD | 48.343 | 0.10746 | +0.23% | 0.05x |
| 9 | NIGHT/USD | 47.717 | 0.03893 | -0.71% | 1.19x |
| 10 | SUI/USD | 46.781 | 0.573 | -0.03% | 0.45x |
| 11 | UNI/USD | 45.352 | 4.5966 | +0.52% | 0.10x |
| 12 | ADA/USD | 37.213 | 0.127401 | +0.03% | 6.81x |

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

- Persisted scans: 5553; predictions: 53512; observations: 3353307.
- Matured sampled outcomes across 1/6/24/48h: 162247; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52078337111 · **Generation:** 5553 · **Legacy run:** 52078337111
**Main quote time:** 2026-12-27T08:05:48.782923+00:00 · **Legacy report time:** 2026-12-27T08:06:11.918688+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.06466 | 77.50 | +0.02% | 1.40x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 807.45 | 70.81 | -0.15% | 4.76x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD | 49525.7 | 58.17 | +0.06% | 0.96x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 4 | SOL/USD | 60.2 | 57.71 | -0.05% | 1.05x | WEAK 39/100 | HIGH 68/100 | Watch |
| 5 | ETH/USD | 1588.34 | 57.09 | +0.05% | 0.83x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 6 | ADA/USD | 0.127401 | 52.36 | +0.03% | 6.81x | STRONG 71/100 | HIGH 55/100 | Watch |
| 7 | DGAI/USD | 0.699 | 51.17 | -0.15% | 1.19x | WEAK 36/100 | HIGH 68/100 | Watch |
| 8 | XRP/USD | 0.80613 | 48.98 | -0.01% | 0.26x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | NIGHT/USD | 0.03893 | 46.07 | -0.71% | 1.19x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 10 | SUI/USD | 0.573 | 41.06 | -0.03% | 0.45x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ALGO/USD | 0.10746 | 39.99 | +0.23% | 0.05x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 12 | UNI/USD | 4.5966 | 38.90 | +0.52% | 0.10x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD | 1.2379 | 48.85 | +0.48% | 1.02x | 2194 | WEAK 44/100 | EXTREME 89/100 | Do nothing |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
