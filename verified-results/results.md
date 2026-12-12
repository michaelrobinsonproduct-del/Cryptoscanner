# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T12:30:15.526810+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48973879208
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b31115873156654acd2e6b223b19b84834f9ee2a (atomic ledger/results publication)
**Ledger generation:** 3899 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 742.11 | 82.636 | 77.285 | +3.51% | -0.46% | 1.77x | 4.6 | 2026-12-12T12:30:08.178005+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 47682.1 | 71.523 | 66.167 | +1.60% | -0.01% | 1.54x | 0.0 | 2026-12-12T12:30:08.178005+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XRP/USD | 0.78256 | 70.028 | 62.148 | +1.09% | -0.10% | 1.84x | 1.0 | 2026-12-12T12:30:08.178005+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ENA/USD | 0.0982 | 67.630 | 54.153 | +1.97% | -0.30% | 7.17x | 10.2 | 2026-12-12T12:30:08.178005+00:00 | Not calibrated | MODERATE 59/100 | HIGH 67/100 | Watch | WATCH |
| 5 | TRX/USD | 0.271631 | 63.441 | 50.632 | +1.49% | +0.09% | 2.24x | 1.1 | 2026-12-12T12:30:08.178005+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 6 | LTC/USD | 39.11 | 62.240 | 61.870 | +1.16% | +0.57% | 0.75x | 2.6 | 2026-12-12T12:30:08.178005+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ETH/USD | 1464.37 | 60.952 | 62.489 | +1.07% | -0.03% | 0.86x | 0.1 | 2026-12-12T12:30:08.178005+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XLM/USD | 0.12393 | 60.070 | 46.658 | +0.45% | -0.32% | 3.26x | 5.6 | 2026-12-12T12:30:08.178005+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SOL/USD | 58.13 | 59.136 | 64.403 | +1.47% | +0.10% | 0.42x | 1.7 | 2026-12-12T12:30:08.178005+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | HBAR/USD | 0.04709 | 56.898 | 42.004 | +0.99% | -0.02% | 5.08x | 2.1 | 2026-12-12T12:30:08.178005+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.621e-06 | 53.826 | 38.688 | +0.61% | +0.03% | 4.56x | 5.5 | 2026-12-12T12:30:08.178005+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 12 | HYPE/USD | 60.22 | 51.338 | 58.969 | +0.69% | +0.07% | 0.20x | 1.7 | 2026-12-12T12:30:08.178005+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 77.285 | 742.11 | -0.46% | 1.77x |
| 2 | XBT/USD | 66.167 | 47682.1 | -0.01% | 1.54x |
| 3 | SOL/USD | 64.403 | 58.13 | +0.10% | 0.42x |
| 4 | ETH/USD | 62.489 | 1464.37 | -0.03% | 0.86x |
| 5 | XRP/USD | 62.148 | 0.78256 | -0.10% | 1.84x |
| 6 | LTC/USD | 61.870 | 39.11 | +0.57% | 0.75x |
| 7 | HYPE/USD | 58.969 | 60.22 | +0.07% | 0.20x |
| 8 | ENA/USD | 54.153 | 0.0982 | -0.30% | 7.17x |
| 9 | TRX/USD | 50.632 | 0.271631 | +0.09% | 2.24x |
| 10 | XLM/USD | 46.658 | 0.12393 | -0.32% | 3.26x |
| 11 | HBAR/USD | 42.004 | 0.04709 | -0.02% | 5.08x |
| 12 | PEPE/USD | 38.688 | 3.621e-06 | +0.03% | 4.56x |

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

- Persisted scans: 3899; predictions: 37025; observations: 2359584.
- Matured sampled outcomes across 1/6/24/48h: 107217; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 813 (sampled only; not a success-rate estimate).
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

**Writer:** 48973879208 · **Generation:** 3899 · **Legacy run:** 48973879208
**Main quote time:** 2026-12-12T12:30:15.526810+00:00 · **Legacy report time:** 2026-12-12T12:30:52.346387+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 742.11 | 82.64 | -0.46% | 1.77x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD | 47682.1 | 71.52 | -0.01% | 1.54x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 3 | XRP/USD | 0.78256 | 70.03 | -0.10% | 1.84x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 4 | ENA/USD | 0.0982 | 67.63 | -0.30% | 7.17x | MODERATE 59/100 | HIGH 67/100 | Watch |
| 5 | TRX/USD ⭐ | 0.271631 | 63.44 | +0.09% | 2.24x | STRONG 87/100 | HIGH 55/100 | Watch |
| 6 | LTC/USD | 39.11 | 62.24 | +0.57% | 0.75x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 7 | ETH/USD | 1464.37 | 60.95 | -0.03% | 0.86x | WEAK 35/100 | HIGH 68/100 | Watch |
| 8 | XLM/USD | 0.12393 | 60.07 | -0.32% | 3.26x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 9 | SOL/USD | 58.13 | 59.14 | +0.10% | 0.42x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 10 | HBAR/USD | 0.04709 | 56.90 | -0.02% | 5.08x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 11 | PEPE/USD | 3.621e-06 | 53.83 | +0.03% | 4.56x | STRONG 72/100 | HIGH 55/100 | Watch |
| 12 | HYPE/USD | 60.22 | 51.34 | +0.07% | 0.20x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRX/USD ⭐ | 0.271668 | 64.09 | +0.09% | 2.24x | 4629 | STRONG 87/100 | HIGH 55/100 | Watch |

**Same-run overlap:** TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
