# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T01:10:33.266004+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47591161860
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 9e6ba09ebbff5f6599b7efb9e7d09ee3f25b1a74 (atomic ledger/results publication)
**Ledger generation:** 3184 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LINK/USD | 7.30812 | 67.557 | 56.218 | +0.51% | -0.00% | 2.13x | 4.7 | 2026-12-06T01:10:25.773479+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SOL/USD | 57.27 | 67.349 | 62.166 | +1.27% | -0.05% | 1.54x | 3.5 | 2026-12-06T01:10:25.773479+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 3 | TAO/USD | 144.9961 | 67.254 | 54.130 | +0.60% | -0.38% | 3.86x | 10.2 | 2026-12-06T01:10:25.773479+00:00 | Not calibrated | MODERATE 59/100 | HIGH 67/100 | Watch | WATCH |
| 4 | BNB/USD | 426.02 | 67.116 | 53.847 | +0.30% | -0.35% | 3.00x | 1.9 | 2026-12-06T01:10:25.773479+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | AAVE/USD | 76.88 | 62.023 | 48.515 | +0.80% | -0.30% | 8.32x | 7.8 | 2026-12-06T01:10:25.773479+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 6 | AVAX/USD | 5.372 | 61.878 | 55.433 | +0.47% | -0.15% | 1.72x | 3.7 | 2026-12-06T01:10:25.773479+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 7 | STRK/USD | 0.06481 | 61.455 | 55.169 | +2.01% | +1.90% | 0.68x | 27.9 | 2026-12-06T01:10:25.773479+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | SHX/USD | 0.002969 | 58.751 | 42.051 | +1.54% | +0.34% | 38.66x | 3.4 | 2026-12-06T01:10:25.773479+00:00 | Not calibrated | STRONG 84/100 | HIGH 60/100 | Watch | WATCH |
| 9 | XMR/USD | 250.45 | 52.053 | 56.867 | +1.18% | -0.31% | 0.67x | 12.8 | 2026-12-06T01:10:25.773479+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | PEPE/USD | 3.024e-06 | 51.489 | 54.446 | +0.60% | +0.17% | 0.62x | 3.3 | 2026-12-06T01:10:25.773479+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | BCH/USD | 158.72 | 50.363 | 43.058 | +0.54% | -0.06% | 1.76x | 10.1 | 2026-12-06T01:10:25.773479+00:00 | Not calibrated | WEAK 40/100 | HIGH 67/100 | Watch | WATCH |
| 12 | MEGA/USD | 0.0392 | 49.803 | 33.008 | +0.49% | +0.36% | 4.31x | 30.7 | 2026-12-06T01:10:25.773479+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SOL/USD | 62.166 | 57.27 | -0.05% | 1.54x |
| 2 | XMR/USD | 56.867 | 250.45 | -0.31% | 0.67x |
| 3 | LINK/USD | 56.218 | 7.30812 | -0.00% | 2.13x |
| 4 | AVAX/USD | 55.433 | 5.372 | -0.15% | 1.72x |
| 5 | STRK/USD | 55.169 | 0.06481 | +1.90% | 0.68x |
| 6 | PEPE/USD | 54.446 | 3.024e-06 | +0.17% | 0.62x |
| 7 | TAO/USD | 54.130 | 144.9961 | -0.38% | 3.86x |
| 8 | BNB/USD | 53.847 | 426.02 | -0.35% | 3.00x |
| 9 | AAVE/USD | 48.515 | 76.88 | -0.30% | 8.32x |
| 10 | BCH/USD | 43.058 | 158.72 | -0.06% | 1.76x |
| 11 | SHX/USD | 42.051 | 0.002969 | +0.34% | 38.66x |
| 12 | MEGA/USD | 33.008 | 0.0392 | +0.36% | 4.31x |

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

- Persisted scans: 3184; predictions: 29169; observations: 1931034.
- Matured sampled outcomes across 1/6/24/48h: 81361; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 444 (sampled only; not a success-rate estimate).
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

**Writer:** 47591161860 · **Generation:** 3184 · **Legacy run:** 47591161860
**Main quote time:** 2026-12-06T01:10:33.266004+00:00 · **Legacy report time:** 2026-12-06T01:11:02.256821+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD | 7.30812 | 67.56 | -0.00% | 2.13x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 2 | SOL/USD | 57.27 | 67.35 | -0.05% | 1.54x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 3 | TAO/USD | 144.9961 | 67.25 | -0.38% | 3.86x | MODERATE 59/100 | HIGH 67/100 | Watch |
| 4 | BNB/USD | 426.02 | 67.12 | -0.35% | 3.00x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | AAVE/USD | 76.88 | 62.02 | -0.30% | 8.32x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 6 | AVAX/USD | 5.372 | 61.88 | -0.15% | 1.72x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 7 | STRK/USD | 0.06481 | 61.46 | +1.90% | 0.68x | MODERATE 51/100 | VERY_HIGH 82/100 | Watch |
| 8 | SHX/USD | 0.002969 | 58.75 | +0.34% | 38.66x | STRONG 84/100 | HIGH 60/100 | Watch |
| 9 | XMR/USD | 250.45 | 52.05 | -0.31% | 0.67x | WEAK 26/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | PEPE/USD | 3.024e-06 | 51.49 | +0.17% | 0.62x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 11 | BCH/USD | 158.72 | 50.36 | -0.06% | 1.76x | WEAK 40/100 | HIGH 67/100 | Watch |
| 12 | MEGA/USD | 0.0392 | 49.80 | +0.36% | 4.31x | STRONG 70/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DRV/USD | 0.33609 | 55.34 | +0.30% | 1.78x | 8837 | MODERATE 63/100 | HIGH 67/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
