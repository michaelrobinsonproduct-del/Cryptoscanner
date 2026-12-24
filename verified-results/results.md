# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T06:30:17.032514+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51526264430
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2abdda5f6069c5c14c84e90bb423739e8bd07261 (atomic ledger/results publication)
**Ledger generation:** 5245 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 723.36 | 75.321 | 63.471 | +1.63% | -0.38% | 2.38x | 5.9 | 2026-12-24T06:30:08.313298+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XRP/USD | 0.78941 | 65.232 | 68.624 | +1.96% | +0.32% | 0.50x | 0.1 | 2026-12-24T06:30:08.313298+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ETH/USD | 1546.43 | 63.564 | 64.400 | +1.44% | +0.12% | 0.86x | 1.3 | 2026-12-24T06:30:08.313298+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XBT/USD | 47807.3 | 60.184 | 66.944 | +1.71% | +0.12% | 0.26x | 0.0 | 2026-12-24T06:30:08.313298+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | LTC/USD | 42.56 | 58.929 | 49.121 | +0.69% | +0.50% | 1.73x | 4.7 | 2026-12-24T06:30:08.313298+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PAXG/USD | 3629.18 | 57.216 | 42.253 | +1.00% | -0.01% | 20.67x | 0.0 | 2026-12-24T06:30:08.313298+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 7 | TRX/USD | 0.285241 | 56.333 | 41.797 | +0.33% | -0.09% | 4.15x | 0.5 | 2026-12-24T06:30:08.313298+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 8 | LINK/USD | 7.75612 | 55.474 | 42.938 | +0.59% | -0.13% | 2.32x | 0.2 | 2026-12-24T06:30:08.313298+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | TAO/USD | 170.7199 | 55.408 | 59.324 | +1.16% | -0.29% | 0.76x | 7.6 | 2026-12-24T06:30:08.313298+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | XDG/USD | 0.0502595 | 55.320 | 60.857 | +1.05% | +0.23% | 0.33x | 3.0 | 2026-12-24T06:30:08.313298+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SOL/USD | 59.71 | 53.744 | 60.670 | +0.93% | +0.15% | 0.23x | 1.7 | 2026-12-24T06:30:08.313298+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | HYPE/USD | 68.94 | 52.767 | 62.597 | +1.19% | -0.42% | 0.23x | 1.5 | 2026-12-24T06:30:08.313298+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XRP/USD | 68.624 | 0.78941 | +0.32% | 0.50x |
| 2 | XBT/USD | 66.944 | 47807.3 | +0.12% | 0.26x |
| 3 | ETH/USD | 64.400 | 1546.43 | +0.12% | 0.86x |
| 4 | ZEC/USD | 63.471 | 723.36 | -0.38% | 2.38x |
| 5 | HYPE/USD | 62.597 | 68.94 | -0.42% | 0.23x |
| 6 | XDG/USD | 60.857 | 0.0502595 | +0.23% | 0.33x |
| 7 | SOL/USD | 60.670 | 59.71 | +0.15% | 0.23x |
| 8 | TAO/USD | 59.324 | 170.7199 | -0.29% | 0.76x |
| 9 | LTC/USD | 49.121 | 42.56 | +0.50% | 1.73x |
| 10 | LINK/USD | 42.938 | 7.75612 | -0.13% | 2.32x |
| 11 | PAXG/USD | 42.253 | 3629.18 | -0.01% | 20.67x |
| 12 | TRX/USD | 41.797 | 0.285241 | -0.09% | 4.15x |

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

- Persisted scans: 5245; predictions: 50682; observations: 3167548.
- Matured sampled outcomes across 1/6/24/48h: 149636; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1091 (sampled only; not a success-rate estimate).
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

**Writer:** 51526264430 · **Generation:** 5245 · **Legacy run:** 51526264430
**Main quote time:** 2026-12-24T06:30:17.032514+00:00 · **Legacy report time:** 2026-12-24T06:31:04.311137+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 723.36 | 75.32 | -0.38% | 2.38x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | XRP/USD | 0.78941 | 65.23 | +0.32% | 0.50x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 3 | ETH/USD | 1546.43 | 63.56 | +0.12% | 0.86x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 4 | XBT/USD | 47807.3 | 60.18 | +0.12% | 0.26x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 5 | LTC/USD ⭐ | 42.56 | 58.93 | +0.50% | 1.73x | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 6 | PAXG/USD | 3629.18 | 57.22 | -0.01% | 20.67x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 7 | TRX/USD | 0.285241 | 56.33 | -0.09% | 4.15x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 8 | LINK/USD | 7.75612 | 55.47 | -0.13% | 2.32x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | TAO/USD | 170.7199 | 55.41 | -0.29% | 0.76x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 10 | XDG/USD | 0.0502595 | 55.32 | +0.23% | 0.33x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 11 | SOL/USD | 59.71 | 53.74 | +0.15% | 0.23x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 12 | HYPE/USD | 68.94 | 52.77 | -0.42% | 0.23x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HBAR/USD | 0.04622 | 56.69 | +0.26% | 3.49x | 3547 | STRONG 83/100 | HIGH 60/100 | Watch |
| 2 | LTC/USD ⭐ | 42.57 | 55.24 | +0.50% | 1.73x | 11742 | STRONG 83/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
