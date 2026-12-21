# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T11:13:11.243128+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50786504955
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4e23020c526efb3d88d9edb58e87cd87849073d3 (atomic ledger/results publication)
**Ledger generation:** 4876 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENSO/USD | 0.3263 | 81.614 | 56.908 | +4.62% | +2.06% | 2.44x | 12.3 | 2026-12-21T11:13:06.772688+00:00 | Not calibrated | STRONG 91/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | PROS/USD | 0.6865 | 61.274 | 41.360 | +2.86% | +0.98% | 2.64x | 21.9 | 2026-12-21T11:13:06.772688+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | INJ/USD | 4.933 | 49.736 | 37.658 | +0.67% | -0.58% | 5.88x | 6.1 | 2026-12-21T11:13:06.772688+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 4 | CC/USD | 0.07637 | 46.414 | 29.440 | +0.34% | +0.39% | 2.60x | 10.5 | 2026-12-21T11:13:06.772688+00:00 | Not calibrated | STRONG 73/100 | HIGH 66/100 | Watch | WATCH |
| 5 | AUD/USD | 0.64879 | 45.316 | 38.904 | +0.37% | -0.02% | 1.65x | 2.0 | 2026-12-21T11:13:06.772688+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 6 | DRIFT/USD | 0.006163 | 34.233 | 50.717 | +4.44% | -2.94% | 0.82x | 22.8 | 2026-12-21T11:13:06.772688+00:00 | Not calibrated | WEAK 12/100 | EXTREME 96/100 | Do nothing | WATCH |
| 7 | AKE/USD | 0.000402 | 33.909 | 24.904 | +1.52% | -1.20% | 2.94x | 35.1 | 2026-12-21T11:13:06.772688+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | PIEVERSE/USD | 3.8541 | 33.123 | 41.332 | +2.29% | -0.49% | 0.43x | 16.4 | 2026-12-21T11:13:06.772688+00:00 | Not calibrated | WEAK 17/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENSO/USD | 56.908 | 0.3263 | +2.06% | 2.44x |
| 2 | DRIFT/USD | 50.717 | 0.006163 | -2.94% | 0.82x |
| 3 | PROS/USD | 41.360 | 0.6865 | +0.98% | 2.64x |
| 4 | PIEVERSE/USD | 41.332 | 3.8541 | -0.49% | 0.43x |
| 5 | AUD/USD | 38.904 | 0.64879 | -0.02% | 1.65x |
| 6 | INJ/USD | 37.658 | 4.933 | -0.58% | 5.88x |
| 7 | CC/USD | 29.440 | 0.07637 | +0.39% | 2.60x |
| 8 | AKE/USD | 24.904 | 0.000402 | -1.20% | 2.94x |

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

- Persisted scans: 4876; predictions: 47776; observations: 2946224.
- Matured sampled outcomes across 1/6/24/48h: 140877; gap abstentions: 47252. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50786504955 · **Generation:** 4876 · **Legacy run:** 50786504955
**Main quote time:** 2026-12-21T11:13:11.243128+00:00 · **Legacy report time:** 2026-12-21T11:13:56.299678+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENSO/USD ⭐ | 0.3263 | 81.61 | +2.06% | 2.44x | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 2 | PROS/USD ⭐ | 0.6865 | 61.27 | +0.98% | 2.64x | STRONG 86/100 | VERY_HIGH 72/100 | Watch |
| 3 | INJ/USD | 4.933 | 49.74 | -0.58% | 5.88x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 4 | CC/USD ⭐ | 0.07637 | 46.41 | +0.39% | 2.60x | STRONG 83/100 | HIGH 66/100 | Consider small entry |
| 5 | AUD/USD | 0.64879 | 45.32 | -0.02% | 1.65x | WEAK 43/100 | HIGH 61/100 | Watch |
| 6 | DRIFT/USD | 0.006163 | 34.23 | -2.94% | 0.82x | WEAK 12/100 | EXTREME 96/100 | Do nothing |
| 7 | AKE/USD | 0.000402 | 33.91 | -1.20% | 2.94x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | PIEVERSE/USD | 3.8541 | 33.12 | -0.49% | 0.43x | WEAK 17/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENSO/USD ⭐ | 0.3284 | 74.05 | +2.06% | 2.44x | 1640 | STRONG 97/100 | VERY_HIGH 73/100 | Watch |
| 2 | PROS/USD ⭐ | 0.6865 | 67.22 | +0.98% | 2.64x | 5334 | STRONG 89/100 | VERY_HIGH 72/100 | Watch |
| 3 | CC/USD ⭐ | 0.07637 | 33.20 | +0.39% | 2.60x | 2415 | STRONG 82/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** ENSO/USD, PROS/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
