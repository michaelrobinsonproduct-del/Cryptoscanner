# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T02:20:25.204075+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51489619343
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2e164c1595a88d0938f8ec2098bb7d263b6eb258 (atomic ledger/results publication)
**Ledger generation:** 5223 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 68.43 | 72.498 | 57.352 | +0.44% | +0.03% | 5.86x | 1.5 | 2026-12-24T02:20:18.632070+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XBT/USD | 47167.2 | 63.873 | 57.411 | +0.35% | +0.06% | 1.62x | 0.0 | 2026-12-24T02:20:18.632070+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03674 | 58.021 | 43.429 | +0.82% | -0.08% | 6.03x | 5.4 | 2026-12-24T02:20:18.632070+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LINK/USD | 7.78172 | 52.473 | 43.931 | +0.92% | +0.16% | 1.78x | 2.3 | 2026-12-24T02:20:18.632070+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TAO/USD | 170.0172 | 52.411 | 57.065 | +0.74% | +0.41% | 0.33x | 6.2 | 2026-12-24T02:20:18.632070+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ETH/USD | 1532.28 | 51.526 | 58.517 | +0.51% | -0.01% | 0.31x | 0.1 | 2026-12-24T02:20:18.632070+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | UNI/USD | 4.4185 | 47.063 | 43.178 | +1.39% | +0.90% | 0.94x | 4.3 | 2026-12-24T02:20:18.632070+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.4443 | 43.051 | 41.364 | +0.84% | +0.73% | 0.80x | 1.4 | 2026-12-24T02:20:18.632070+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |
| 9 | ONDO/USD | 0.16322 | 43.013 | 40.453 | +1.01% | +0.41% | 1.05x | 10.4 | 2026-12-24T02:20:18.632070+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 10 | VVV/USD | 32.646 | 40.690 | 45.654 | +0.76% | +0.12% | 0.45x | 13.5 | 2026-12-24T02:20:18.632070+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.899e-06 | 38.820 | 39.556 | +0.36% | -0.03% | 0.94x | 5.1 | 2026-12-24T02:20:18.632070+00:00 | Not calibrated | WEAK 24/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | DGAI/USD | 0.72461 | 37.759 | 33.565 | +0.54% | +0.67% | 1.08x | 27.2 | 2026-12-24T02:20:18.632070+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 58.517 | 1532.28 | -0.01% | 0.31x |
| 2 | XBT/USD | 57.411 | 47167.2 | +0.06% | 1.62x |
| 3 | HYPE/USD | 57.352 | 68.43 | +0.03% | 5.86x |
| 4 | TAO/USD | 57.065 | 170.0172 | +0.41% | 0.33x |
| 5 | VVV/USD | 45.654 | 32.646 | +0.12% | 0.45x |
| 6 | LINK/USD | 43.931 | 7.78172 | +0.16% | 1.78x |
| 7 | NIGHT/USD | 43.429 | 0.03674 | -0.08% | 6.03x |
| 8 | UNI/USD | 43.178 | 4.4185 | +0.90% | 0.94x |
| 9 | PEARL/USD | 41.364 | 1.4443 | +0.73% | 0.80x |
| 10 | ONDO/USD | 40.453 | 0.16322 | +0.41% | 1.05x |
| 11 | PEPE/USD | 39.556 | 3.899e-06 | -0.03% | 0.94x |
| 12 | DGAI/USD | 33.565 | 0.72461 | +0.67% | 1.08x |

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

- Persisted scans: 5223; predictions: 50439; observations: 3154292.
- Matured sampled outcomes across 1/6/24/48h: 148902; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1076 (sampled only; not a success-rate estimate).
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

**Writer:** 51489619343 · **Generation:** 5223 · **Legacy run:** 51489619343
**Main quote time:** 2026-12-24T02:20:25.204075+00:00 · **Legacy report time:** 2026-12-24T02:21:18.860849+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 68.43 | 72.50 | +0.03% | 5.86x | STRONG 81/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD ⭐ | 47167.2 | 63.87 | +0.06% | 1.62x | STRONG 77/100 | HIGH 55/100 | Watch |
| 3 | NIGHT/USD | 0.03674 | 58.02 | -0.08% | 6.03x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 4 | LINK/USD ⭐ | 7.78172 | 52.47 | +0.16% | 1.78x | STRONG 71/100 | HIGH 55/100 | Watch |
| 5 | TAO/USD | 170.0172 | 52.41 | +0.41% | 0.33x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 6 | ETH/USD | 1532.28 | 51.53 | -0.01% | 0.31x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | UNI/USD | 4.4185 | 47.06 | +0.90% | 0.94x | MODERATE 54/100 | HIGH 67/100 | Watch |
| 8 | PEARL/USD | 1.4443 | 43.05 | +0.73% | 0.80x | MODERATE 52/100 | HIGH 67/100 | Watch |
| 9 | ONDO/USD | 0.16322 | 43.01 | +0.41% | 1.05x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 10 | VVV/USD | 32.646 | 40.69 | +0.12% | 0.45x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 11 | PEPE/USD | 3.899e-06 | 38.82 | -0.03% | 0.94x | WEAK 24/100 | HIGH 68/100 | Do nothing |
| 12 | DGAI/USD | 0.72461 | 37.76 | +0.67% | 1.08x | WEAK 44/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47173 | 58.90 | +0.06% | 1.62x | 139926 | STRONG 74/100 | HIGH 55/100 | Watch |
| 2 | LINK/USD ⭐ | 7.78172 | 54.61 | +0.16% | 1.78x | 3558 | STRONG 72/100 | HIGH 55/100 | Watch |
| 3 | AVAX/USD | 5.856 | 50.14 | +0.07% | 3.10x | 3825 | STRONG 70/100 | HIGH 55/100 | Watch |
| 4 | TRX/USD | 0.2846 | 44.08 | +0.07% | 1.45x | 4869 | MODERATE 57/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
