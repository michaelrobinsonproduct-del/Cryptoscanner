# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T17:55:31.101430+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46477587539
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 441120eaab2e1ef82b8dacbe36114d1c241fdbcc (atomic ledger/results publication)
**Ledger generation:** 2475 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SKY/USD | 0.04904 | 78.407 | 64.625 | +4.67% | -0.24% | 3.43x | 8.2 | 2026-11-30T17:55:24.396895+00:00 | Not calibrated | MODERATE 69/100 | HIGH 66/100 | Watch | WATCH |
| 2 | 2Z/USD | 0.01731 | 77.611 | 70.906 | +10.40% | -1.15% | 2.25x | 11.6 | 2026-11-30T17:55:24.396895+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ZEC/USD | 775.14 | 72.893 | 75.928 | +3.29% | -0.07% | 0.73x | 4.3 | 2026-11-30T17:55:24.396895+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.7431 | 61.038 | 62.980 | +4.81% | +1.23% | 0.19x | 12.1 | 2026-11-30T17:55:24.396895+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.9829 | 60.941 | 60.317 | +0.97% | -0.02% | 1.07x | 3.0 | 2026-11-30T17:55:24.396895+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XNY/USD | 0.004789 | 55.999 | 62.248 | +7.02% | +0.19% | 0.28x | 27.2 | 2026-11-30T17:55:24.396895+00:00 | Not calibrated | WEAK 38/100 | EXTREME 94/100 | Do nothing | WATCH |
| 7 | XDG/USD | 0.0582418 | 53.115 | 63.473 | +1.40% | -0.25% | 0.09x | 2.7 | 2026-11-30T17:55:24.396895+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | SENT/USD | 0.024705 | 48.382 | 52.430 | +3.56% | +0.27% | 0.46x | 6.5 | 2026-11-30T17:55:24.396895+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | AVAX/USD | 6.422 | 47.641 | 46.169 | +0.56% | +0.03% | 1.13x | 4.7 | 2026-11-30T17:55:24.396895+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 10 | QNT/USD | 136.46 | 38.243 | 39.744 | +0.31% | -0.15% | 0.93x | 5.9 | 2026-11-30T17:55:24.396895+00:00 | Not calibrated | WEAK 24/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | DOT/USD | 0.641 | 35.878 | 42.750 | +1.63% | -0.09% | 0.36x | 3.1 | 2026-11-30T17:55:24.396895+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | CAP/USD | 0.094001 | 34.547 | 50.262 | +3.00% | -2.04% | 0.45x | 6.1 | 2026-11-30T17:55:24.396895+00:00 | Not calibrated | WEAK 22/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 75.928 | 775.14 | -0.07% | 0.73x |
| 2 | 2Z/USD | 70.906 | 0.01731 | -1.15% | 2.25x |
| 3 | SKY/USD | 64.625 | 0.04904 | -0.24% | 3.43x |
| 4 | XDG/USD | 63.473 | 0.0582418 | -0.25% | 0.09x |
| 5 | TRUMP/USD | 62.980 | 0.7431 | +1.23% | 0.19x |
| 6 | XNY/USD | 62.248 | 0.004789 | +0.19% | 0.28x |
| 7 | NEAR/USD | 60.317 | 2.9829 | -0.02% | 1.07x |
| 8 | SENT/USD | 52.430 | 0.024705 | +0.27% | 0.46x |
| 9 | CAP/USD | 50.262 | 0.094001 | -2.04% | 0.45x |
| 10 | AVAX/USD | 46.169 | 6.422 | +0.03% | 1.13x |
| 11 | DOT/USD | 42.750 | 0.641 | -0.09% | 0.36x |
| 12 | QNT/USD | 39.744 | 136.46 | -0.15% | 0.93x |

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

- Persisted scans: 2475; predictions: 22042; observations: 1499698.
- Matured sampled outcomes across 1/6/24/48h: 57210; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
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

**Writer:** 46477587539 · **Generation:** 2475 · **Legacy run:** 46477587539
**Main quote time:** 2026-11-30T17:55:31.101430+00:00 · **Legacy report time:** 2026-11-30T17:56:26.708995+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD | 0.04904 | 78.41 | -0.24% | 3.43x | MODERATE 69/100 | HIGH 66/100 | Watch |
| 2 | 2Z/USD | 0.01731 | 77.61 | -1.15% | 2.25x | MODERATE 64/100 | VERY_HIGH 76/100 | Watch |
| 3 | ZEC/USD | 775.14 | 72.89 | -0.07% | 0.73x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 4 | TRUMP/USD | 0.7431 | 61.04 | +1.23% | 0.19x | MODERATE 56/100 | VERY_HIGH 81/100 | Watch |
| 5 | NEAR/USD | 2.9829 | 60.94 | -0.02% | 1.07x | WEAK 40/100 | HIGH 68/100 | Watch |
| 6 | XNY/USD | 0.004789 | 56.00 | +0.19% | 0.28x | WEAK 38/100 | EXTREME 94/100 | Do nothing |
| 7 | XDG/USD | 0.0582418 | 53.12 | -0.25% | 0.09x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | SENT/USD | 0.024705 | 48.38 | +0.27% | 0.46x | MODERATE 54/100 | VERY_HIGH 82/100 | Watch |
| 9 | AVAX/USD | 6.422 | 47.64 | +0.03% | 1.13x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 10 | QNT/USD | 136.46 | 38.24 | -0.15% | 0.93x | WEAK 24/100 | HIGH 68/100 | Do nothing |
| 11 | DOT/USD | 0.641 | 35.88 | -0.09% | 0.36x | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | CAP/USD | 0.094001 | 34.55 | -2.04% | 0.45x | WEAK 22/100 | EXTREME 85/100 | Do nothing |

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
