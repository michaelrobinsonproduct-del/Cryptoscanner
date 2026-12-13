# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T09:45:50.392091+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49093853335
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 42a53065e4a4a7496f8e2e2152cc0b44fbc6c402 (atomic ledger/results publication)
**Ledger generation:** 3992 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | KAS/USD | 0.02487 | 84.505 | 73.105 | +11.62% | +0.61% | 1.84x | 20.1 | 2026-12-13T09:45:41.632629+00:00 | Not calibrated | STRONG 77/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 727.15 | 74.682 | 65.978 | +1.84% | +0.10% | 1.82x | 3.8 | 2026-12-13T09:45:41.632629+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 3 | UNI/USD | 4.0001 | 74.378 | 76.305 | +5.64% | +0.10% | 0.76x | 6.3 | 2026-12-13T09:45:41.632629+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 4 | HYPE/USD | 60.91 | 72.514 | 73.306 | +2.73% | -0.07% | 0.95x | 1.6 | 2026-12-13T09:45:41.632629+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ICNT/USD | 0.3101 | 72.312 | 74.934 | +9.50% | -0.29% | 0.88x | 9.7 | 2026-12-13T09:45:41.632629+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | ETH/USD | 1487.75 | 66.090 | 69.490 | +2.07% | +0.01% | 0.66x | 0.1 | 2026-12-13T09:45:41.632629+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | VVV/USD | 23.538 | 65.943 | 73.579 | +5.70% | +0.22% | 0.13x | 8.9 | 2026-12-13T09:45:41.632629+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SOL/USD | 58.01 | 61.538 | 65.418 | +1.61% | +0.02% | 0.60x | 1.7 | 2026-12-13T09:45:41.632629+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PIEVERSE/USD | 4.5292 | 60.109 | 68.324 | +6.12% | -1.24% | 0.80x | 14.8 | 2026-12-13T09:45:41.632629+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 10 | LTC/USD | 40.66 | 59.821 | 66.948 | +2.06% | +0.12% | 0.23x | 4.9 | 2026-12-13T09:45:41.632629+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.5116 | 58.762 | 65.271 | +1.55% | +0.10% | 0.30x | 1.2 | 2026-12-13T09:45:41.632629+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XBT/USD | 48234.2 | 57.629 | 64.276 | +1.33% | -0.13% | 0.40x | 0.0 | 2026-12-13T09:45:41.632629+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | UNI/USD | 76.305 | 4.0001 | +0.10% | 0.76x |
| 2 | ICNT/USD | 74.934 | 0.3101 | -0.29% | 0.88x |
| 3 | VVV/USD | 73.579 | 23.538 | +0.22% | 0.13x |
| 4 | HYPE/USD | 73.306 | 60.91 | -0.07% | 0.95x |
| 5 | KAS/USD | 73.105 | 0.02487 | +0.61% | 1.84x |
| 6 | ETH/USD | 69.490 | 1487.75 | +0.01% | 0.66x |
| 7 | PIEVERSE/USD | 68.324 | 4.5292 | -1.24% | 0.80x |
| 8 | LTC/USD | 66.948 | 40.66 | +0.12% | 0.23x |
| 9 | ZEC/USD | 65.978 | 727.15 | +0.10% | 1.82x |
| 10 | SOL/USD | 65.418 | 58.01 | +0.02% | 0.60x |
| 11 | NEAR/USD | 65.271 | 2.5116 | +0.10% | 0.30x |
| 12 | XBT/USD | 64.276 | 48234.2 | -0.13% | 0.40x |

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

- Persisted scans: 3992; predictions: 38132; observations: 2415540.
- Matured sampled outcomes across 1/6/24/48h: 111679; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 929 (sampled only; not a success-rate estimate).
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

**Writer:** 49093853335 · **Generation:** 3992 · **Legacy run:** 49093853335
**Main quote time:** 2026-12-13T09:45:50.392091+00:00 · **Legacy report time:** 2026-12-13T09:46:34.144483+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | KAS/USD ⭐ | 0.02487 | 84.51 | +0.61% | 1.84x | STRONG 87/100 | HIGH 67/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 727.15 | 74.68 | +0.10% | 1.82x | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | UNI/USD | 4.0001 | 74.38 | +0.10% | 0.76x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 4 | HYPE/USD | 60.91 | 72.51 | -0.07% | 0.95x | WEAK 41/100 | HIGH 68/100 | Watch |
| 5 | ICNT/USD | 0.3101 | 72.31 | -0.29% | 0.88x | WEAK 41/100 | VERY_HIGH 73/100 | Watch |
| 6 | ETH/USD | 1487.75 | 66.09 | +0.01% | 0.66x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 7 | VVV/USD | 23.538 | 65.94 | +0.22% | 0.13x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 8 | SOL/USD | 58.01 | 61.54 | +0.02% | 0.60x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 9 | PIEVERSE/USD | 4.5292 | 60.11 | -1.24% | 0.80x | WEAK 30/100 | VERY_HIGH 83/100 | Do nothing |
| 10 | LTC/USD | 40.66 | 59.82 | +0.12% | 0.23x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 11 | NEAR/USD | 2.5116 | 58.76 | +0.10% | 0.30x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 12 | XBT/USD | 48234.2 | 57.63 | -0.13% | 0.40x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | KAS/USD ⭐ | 0.02487 | 80.06 | +0.61% | 1.84x | 4235 | STRONG 90/100 | HIGH 61/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 727.89 | 75.10 | +0.10% | 1.82x | 11586 | STRONG 83/100 | HIGH 55/100 | Watch |
| 3 | DGAI/USD | 0.85003 | 73.97 | +0.35% | 1.00x | 37012 | STRONG 72/100 | HIGH 62/100 | Watch |

**Same-run overlap:** KAS/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
