# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T10:42:54.731999+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52095670638
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e583d3ec0dbe147306beac87129340d0e46d4f66 (atomic ledger/results publication)
**Ledger generation:** 5564 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 60.3 | 74.108 | 58.610 | +0.63% | +0.10% | 3.44x | 1.7 | 2026-12-27T10:42:46.147787+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XBT/USD | 49723.2 | 65.742 | 61.026 | +0.86% | +0.03% | 1.46x | 0.0 | 2026-12-27T10:42:46.147787+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ETH/USD | 1591.28 | 62.083 | 60.806 | +0.83% | +0.04% | 1.11x | 0.1 | 2026-12-27T10:42:46.147787+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 4 | STRK/USD | 0.06344 | 61.144 | 62.131 | +3.98% | +0.09% | 0.85x | 7.9 | 2026-12-27T10:42:46.147787+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 5 | UNI/USD | 4.6496 | 45.726 | 54.483 | +2.32% | -0.06% | 0.15x | 5.8 | 2026-12-27T10:42:46.147787+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | ALGO/USD | 0.10842 | 44.511 | 52.511 | +2.13% | +0.11% | 0.14x | 5.5 | 2026-12-27T10:42:46.147787+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03912 | 43.827 | 51.263 | +2.03% | +0.21% | 0.15x | 5.1 | 2026-12-27T10:42:46.147787+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.69239 | 42.597 | 43.807 | +0.48% | +0.04% | 0.86x | 5.1 | 2026-12-27T10:42:46.147787+00:00 | Not calibrated | WEAK 41/100 | HIGH 62/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5754 | 41.951 | 48.315 | +0.91% | +0.16% | 0.29x | 1.7 | 2026-12-27T10:42:46.147787+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRX/USD | 0.287089 | 40.871 | 36.145 | +0.48% | -0.02% | 1.48x | 0.8 | 2026-12-27T10:42:46.147787+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 11 | XLM/USD | 0.115997 | 39.923 | 43.316 | +0.43% | +0.11% | 0.60x | 0.8 | 2026-12-27T10:42:46.147787+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | RIVER/USD | 1.2451 | 39.919 | 45.016 | +2.90% | +0.42% | 0.28x | 15.3 | 2026-12-27T10:42:46.147787+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 62.131 | 0.06344 | +0.09% | 0.85x |
| 2 | XBT/USD | 61.026 | 49723.2 | +0.03% | 1.46x |
| 3 | ETH/USD | 60.806 | 1591.28 | +0.04% | 1.11x |
| 4 | SOL/USD | 58.610 | 60.3 | +0.10% | 3.44x |
| 5 | UNI/USD | 54.483 | 4.6496 | -0.06% | 0.15x |
| 6 | ALGO/USD | 52.511 | 0.10842 | +0.11% | 0.14x |
| 7 | NIGHT/USD | 51.263 | 0.03912 | +0.21% | 0.15x |
| 8 | SUI/USD | 48.315 | 0.5754 | +0.16% | 0.29x |
| 9 | RIVER/USD | 45.016 | 1.2451 | +0.42% | 0.28x |
| 10 | DGAI/USD | 43.807 | 0.69239 | +0.04% | 0.86x |
| 11 | XLM/USD | 43.316 | 0.115997 | +0.11% | 0.60x |
| 12 | TRX/USD | 36.145 | 0.287089 | -0.02% | 1.48x |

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

- Persisted scans: 5564; predictions: 53644; observations: 3359951.
- Matured sampled outcomes across 1/6/24/48h: 162585; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52095670638 · **Generation:** 5564 · **Legacy run:** 52095670638
**Main quote time:** 2026-12-27T10:42:54.731999+00:00 · **Legacy report time:** 2026-12-27T10:43:19.552506+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 60.3 | 74.11 | +0.10% | 3.44x | STRONG 92/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD | 49723.2 | 65.74 | +0.03% | 1.46x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD | 1591.28 | 62.08 | +0.04% | 1.11x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 4 | STRK/USD | 0.06344 | 61.14 | +0.09% | 0.85x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 5 | UNI/USD | 4.6496 | 45.73 | -0.06% | 0.15x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | ALGO/USD | 0.10842 | 44.51 | +0.11% | 0.14x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 7 | NIGHT/USD | 0.03912 | 43.83 | +0.21% | 0.15x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 8 | DGAI/USD | 0.69239 | 42.60 | +0.04% | 0.86x | WEAK 41/100 | HIGH 62/100 | Watch |
| 9 | SUI/USD | 0.5754 | 41.95 | +0.16% | 0.29x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRX/USD | 0.287089 | 40.87 | -0.02% | 1.48x | WEAK 40/100 | HIGH 66/100 | Watch |
| 11 | XLM/USD | 0.115997 | 39.92 | +0.11% | 0.60x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 12 | RIVER/USD | 1.2451 | 39.92 | +0.42% | 0.28x | MODERATE 45/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 60.3 | 64.59 | +0.10% | 3.44x | 22131 | STRONG 87/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
