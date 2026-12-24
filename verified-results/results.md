# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T10:20:19.801271+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51563413046
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bfd9814986714488323b648f1d5de50810d56ccd (atomic ledger/results publication)
**Ledger generation:** 5261 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003034 | 87.842 | 85.421 | +8.67% | +0.03% | 1.23x | 6.6 | 2026-12-24T10:20:10.794396+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ZEC/USD | 748.23 | 86.409 | 82.405 | +5.13% | -1.25% | 2.03x | 17.0 | 2026-12-24T10:20:10.794396+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 3 | STRK/USD | 0.05885 | 81.151 | 77.471 | +6.92% | +1.20% | 0.77x | 13.6 | 2026-12-24T10:20:10.794396+00:00 | Not calibrated | MODERATE 66/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1328 | 80.324 | 81.569 | +5.40% | +0.99% | 0.38x | 7.5 | 2026-12-24T10:20:10.794396+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | VVV/USD | 33.909 | 80.112 | 83.471 | +4.66% | -0.51% | 0.92x | 8.3 | 2026-12-24T10:20:10.794396+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 6 | HYPE/USD | 69.41 | 76.666 | 67.431 | +1.88% | -0.30% | 2.07x | 1.4 | 2026-12-24T10:20:10.794396+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ARB/USD | 0.1132 | 70.347 | 71.442 | +5.40% | +0.44% | 0.67x | 8.8 | 2026-12-24T10:20:10.794396+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ETH/USD | 1565.24 | 67.913 | 73.396 | +2.67% | -0.36% | 0.63x | 0.6 | 2026-12-24T10:20:10.794396+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XBT/USD | 48159.2 | 67.762 | 72.184 | +2.46% | -0.16% | 0.64x | 0.0 | 2026-12-24T10:20:10.794396+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | SOL/USD | 60.39 | 66.361 | 68.726 | +2.08% | -0.13% | 0.83x | 1.7 | 2026-12-24T10:20:10.794396+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XRP/USD | 0.78719 | 59.031 | 66.173 | +1.67% | -0.17% | 0.37x | 1.0 | 2026-12-24T10:20:10.794396+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | PAXG/USD | 3624.54 | 56.834 | 42.241 | +0.87% | -0.08% | 5.26x | 0.0 | 2026-12-24T10:20:10.794396+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 85.421 | 0.003034 | +0.03% | 1.23x |
| 2 | VVV/USD | 83.471 | 33.909 | -0.51% | 0.92x |
| 3 | ZEC/USD | 82.405 | 748.23 | -1.25% | 2.03x |
| 4 | ENA/USD | 81.569 | 0.1328 | +0.99% | 0.38x |
| 5 | STRK/USD | 77.471 | 0.05885 | +1.20% | 0.77x |
| 6 | ETH/USD | 73.396 | 1565.24 | -0.36% | 0.63x |
| 7 | XBT/USD | 72.184 | 48159.2 | -0.16% | 0.64x |
| 8 | ARB/USD | 71.442 | 0.1132 | +0.44% | 0.67x |
| 9 | SOL/USD | 68.726 | 60.39 | -0.13% | 0.83x |
| 10 | HYPE/USD | 67.431 | 69.41 | -0.30% | 2.07x |
| 11 | XRP/USD | 66.173 | 0.78719 | -0.17% | 0.37x |
| 12 | PAXG/USD | 42.241 | 3624.54 | -0.08% | 5.26x |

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

- Persisted scans: 5261; predictions: 50874; observations: 3177196.
- Matured sampled outcomes across 1/6/24/48h: 150347; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1094 (sampled only; not a success-rate estimate).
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

**Writer:** 51563413046 · **Generation:** 5261 · **Legacy run:** 51563413046
**Main quote time:** 2026-12-24T10:20:19.801271+00:00 · **Legacy report time:** 2026-12-24T10:20:58.891971+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.003034 | 87.84 | +0.03% | 1.23x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 2 | ZEC/USD | 748.23 | 86.41 | -1.25% | 2.03x | MODERATE 68/100 | VERY_HIGH 71/100 | Do nothing |
| 3 | STRK/USD | 0.05885 | 81.15 | +1.20% | 0.77x | MODERATE 66/100 | HIGH 68/100 | Watch |
| 4 | ENA/USD | 0.1328 | 80.32 | +0.99% | 0.38x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 5 | VVV/USD | 33.909 | 80.11 | -0.51% | 0.92x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 6 | HYPE/USD | 69.41 | 76.67 | -0.30% | 2.07x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 7 | ARB/USD | 0.1132 | 70.35 | +0.44% | 0.67x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 8 | ETH/USD | 1565.24 | 67.91 | -0.36% | 0.63x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 9 | XBT/USD | 48159.2 | 67.76 | -0.16% | 0.64x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 10 | SOL/USD | 60.39 | 66.36 | -0.13% | 0.83x | WEAK 38/100 | HIGH 68/100 | Watch |
| 11 | XRP/USD | 0.78719 | 59.03 | -0.17% | 0.37x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 12 | PAXG/USD | 3624.54 | 56.83 | -0.08% | 5.26x | MODERATE 58/100 | HIGH 66/100 | Watch |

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
