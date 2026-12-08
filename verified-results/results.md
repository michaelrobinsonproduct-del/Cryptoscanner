# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T21:59:51.184725+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48170457728
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4c425cc5ac93796a5b3c5dfad5fafeb275b5b230 (atomic ledger/results publication)
**Ledger generation:** 3458 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 592; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 344.65 | 117.791 | 98.113 | +9.12% | +0.94% | 4.04x | 3.8 | 2026-12-08T21:59:42.915772+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 3.73e-06 | 77.291 | 71.656 | +3.90% | -0.95% | 2.04x | 5.4 | 2026-12-08T21:59:42.915772+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HYPE/USD | 59.27 | 73.586 | 72.207 | +2.58% | -0.10% | 1.19x | 1.7 | 2026-12-08T21:59:42.915772+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ZEC/USD | 762.81 | 72.297 | 75.561 | +3.13% | -0.11% | 0.73x | 2.8 | 2026-12-08T21:59:42.915772+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.9471 | 63.259 | 57.287 | +0.67% | -0.66% | 1.93x | 4.8 | 2026-12-08T21:59:42.915772+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ANTS/USD | 0.294 | 62.541 | 69.845 | +6.72% | -0.10% | 0.32x | 17.0 | 2026-12-08T21:59:42.915772+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | SOL/USD | 59.83 | 60.705 | 62.811 | +1.24% | +0.39% | 0.60x | 1.7 | 2026-12-08T21:59:42.915772+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0487425 | 58.595 | 57.879 | +0.42% | -0.00% | 1.07x | 0.1 | 2026-12-08T21:59:42.915772+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 9 | KAS/USD | 0.02693 | 58.531 | 45.568 | +1.58% | -0.41% | 4.31x | 3.7 | 2026-12-08T21:59:42.915772+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 10 | XRP/USD | 0.79129 | 57.584 | 58.931 | +0.57% | +0.26% | 0.73x | 0.1 | 2026-12-08T21:59:42.915772+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | LTC/USD | 35.24 | 50.384 | 57.777 | +0.60% | -0.23% | 0.37x | 2.8 | 2026-12-08T21:59:42.915772+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.269082 | 41.122 | 44.175 | +1.21% | +0.03% | 0.68x | 1.3 | 2026-12-08T21:59:42.915772+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 98.113 | 344.65 | +0.94% | 4.04x |
| 2 | ZEC/USD | 75.561 | 762.81 | -0.11% | 0.73x |
| 3 | HYPE/USD | 72.207 | 59.27 | -0.10% | 1.19x |
| 4 | PEPE/USD | 71.656 | 3.73e-06 | -0.95% | 2.04x |
| 5 | ANTS/USD | 69.845 | 0.294 | -0.10% | 0.32x |
| 6 | SOL/USD | 62.811 | 59.83 | +0.39% | 0.60x |
| 7 | XRP/USD | 58.931 | 0.79129 | +0.26% | 0.73x |
| 8 | XDG/USD | 57.879 | 0.0487425 | -0.00% | 1.07x |
| 9 | LTC/USD | 57.777 | 35.24 | -0.23% | 0.37x |
| 10 | NEAR/USD | 57.287 | 2.9471 | -0.66% | 1.93x |
| 11 | KAS/USD | 45.568 | 0.02693 | -0.41% | 4.31x |
| 12 | TRX/USD | 44.175 | 0.269082 | +0.03% | 0.68x |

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

- Persisted scans: 3458; predictions: 32411; observations: 2096737.
- Matured sampled outcomes across 1/6/24/48h: 91975; gap abstentions: 34974. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48170457728 · **Generation:** 3458 · **Legacy run:** 48170457728
**Main quote time:** 2026-12-08T21:59:51.184725+00:00 · **Legacy report time:** 2026-12-08T22:00:20.038516+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 344.65 | 117.79 | +0.94% | 4.04x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD | 3.73e-06 | 77.29 | -0.95% | 2.04x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | HYPE/USD | 59.27 | 73.59 | -0.10% | 1.19x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 4 | ZEC/USD | 762.81 | 72.30 | -0.11% | 0.73x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 5 | NEAR/USD | 2.9471 | 63.26 | -0.66% | 1.93x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 6 | ANTS/USD | 0.294 | 62.54 | -0.10% | 0.32x | WEAK 31/100 | EXTREME 87/100 | Do nothing |
| 7 | SOL/USD | 59.83 | 60.70 | +0.39% | 0.60x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 8 | XDG/USD | 0.0487425 | 58.59 | -0.00% | 1.07x | WEAK 39/100 | HIGH 68/100 | Watch |
| 9 | KAS/USD | 0.02693 | 58.53 | -0.41% | 4.31x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 10 | XRP/USD | 0.79129 | 57.58 | +0.26% | 0.73x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 11 | LTC/USD | 35.24 | 50.38 | -0.23% | 0.37x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TRX/USD | 0.269082 | 41.12 | +0.03% | 0.68x | WEAK 41/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
