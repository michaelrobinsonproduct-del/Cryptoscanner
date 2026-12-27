# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T16:01:42.515242+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52133475064
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5e211e239339d66218e0061edf423259f9fe1e4c (atomic ledger/results publication)
**Ledger generation:** 5586 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 60.74 | 75.618 | 63.756 | +1.37% | +0.05% | 2.16x | 1.6 | 2026-12-27T16:01:36.732811+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ETH/USD | 1599.18 | 67.153 | 64.310 | +1.33% | +0.26% | 1.15x | 0.1 | 2026-12-27T16:01:36.732811+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.71747 | 65.083 | 65.128 | +4.12% | +0.51% | 0.74x | 13.8 | 2026-12-27T16:01:36.732811+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | UNI/USD | 4.6436 | 64.563 | 56.898 | +2.19% | +0.40% | 1.57x | 6.3 | 2026-12-27T16:01:36.732811+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XBT/USD | 49931.3 | 60.873 | 63.981 | +1.28% | +0.06% | 0.66x | 0.0 | 2026-12-27T16:01:36.732811+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SUI/USD | 0.5737 | 59.806 | 45.415 | +0.61% | -0.12% | 4.97x | 3.5 | 2026-12-27T16:01:36.732811+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ZEC/USD | 811.63 | 56.090 | 60.542 | +0.99% | +0.03% | 0.54x | 2.8 | 2026-12-27T16:01:36.732811+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.0392 | 52.643 | 53.889 | +2.24% | +0.23% | 0.76x | 5.1 | 2026-12-27T16:01:36.732811+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 9 | LTC/USD | 42.68 | 51.409 | 51.737 | +1.19% | +0.00% | 0.97x | 4.7 | 2026-12-27T16:01:36.732811+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |
| 10 | AVAX/USD | 5.789 | 50.741 | 36.635 | +0.59% | +0.00% | 2.41x | 3.5 | 2026-12-27T16:01:36.732811+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 11 | PUMP/USD | 0.003245 | 48.782 | 55.136 | +3.71% | -0.31% | 0.52x | 9.3 | 2026-12-27T16:01:36.732811+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | XMR/USD | 391.55 | 48.329 | 54.664 | +0.63% | -0.15% | 0.44x | 9.5 | 2026-12-27T16:01:36.732811+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 65.128 | 0.71747 | +0.51% | 0.74x |
| 2 | ETH/USD | 64.310 | 1599.18 | +0.26% | 1.15x |
| 3 | XBT/USD | 63.981 | 49931.3 | +0.06% | 0.66x |
| 4 | SOL/USD | 63.756 | 60.74 | +0.05% | 2.16x |
| 5 | ZEC/USD | 60.542 | 811.63 | +0.03% | 0.54x |
| 6 | UNI/USD | 56.898 | 4.6436 | +0.40% | 1.57x |
| 7 | PUMP/USD | 55.136 | 0.003245 | -0.31% | 0.52x |
| 8 | XMR/USD | 54.664 | 391.55 | -0.15% | 0.44x |
| 9 | NIGHT/USD | 53.889 | 0.0392 | +0.23% | 0.76x |
| 10 | LTC/USD | 51.737 | 42.68 | +0.00% | 0.97x |
| 11 | SUI/USD | 45.415 | 0.5737 | -0.12% | 4.97x |
| 12 | AVAX/USD | 36.635 | 5.789 | +0.00% | 2.41x |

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

- Persisted scans: 5586; predictions: 53904; observations: 3373239.
- Matured sampled outcomes across 1/6/24/48h: 163453; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52133475064 · **Generation:** 5586 · **Legacy run:** 52133475064
**Main quote time:** 2026-12-27T16:01:42.515242+00:00 · **Legacy report time:** 2026-12-27T16:02:11.484714+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD | 60.74 | 75.62 | +0.05% | 2.16x | STRONG 83/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1599.18 | 67.15 | +0.26% | 1.15x | STRONG 79/100 | HIGH 62/100 | Watch |
| 3 | DGAI/USD | 0.71747 | 65.08 | +0.51% | 0.74x | MODERATE 58/100 | VERY_HIGH 76/100 | Watch |
| 4 | UNI/USD ⭐ | 4.6436 | 64.56 | +0.40% | 1.57x | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD | 49931.3 | 60.87 | +0.06% | 0.66x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 6 | SUI/USD | 0.5737 | 59.81 | -0.12% | 4.97x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 7 | ZEC/USD | 811.63 | 56.09 | +0.03% | 0.54x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 8 | NIGHT/USD | 0.0392 | 52.64 | +0.23% | 0.76x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 9 | LTC/USD | 42.68 | 51.41 | +0.00% | 0.97x | MODERATE 46/100 | HIGH 62/100 | Watch |
| 10 | AVAX/USD | 5.789 | 50.74 | +0.00% | 2.41x | STRONG 70/100 | HIGH 60/100 | Watch |
| 11 | PUMP/USD | 0.003245 | 48.78 | -0.31% | 0.52x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | XMR/USD | 391.55 | 48.33 | -0.15% | 0.44x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1598.99 | 69.14 | +0.26% | 1.15x | 29829 | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | UNI/USD ⭐ | 4.6389 | 59.32 | +0.40% | 1.57x | 6425 | STRONG 85/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ETH/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
