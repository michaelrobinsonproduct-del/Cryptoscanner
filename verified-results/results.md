# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T05:55:08.684888+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46362163852
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** c9842ab7d13aa0f1d3baa6b78e2f3be2d9aff019 (atomic ledger/results publication)
**Ledger generation:** 2405 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.986 | 76.923 | 61.387 | +1.08% | +0.11% | 8.39x | 2.3 | 2026-11-30T05:55:00.881926+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.523e-06 | 66.252 | 52.243 | +1.50% | -0.20% | 5.89x | 5.7 | 2026-11-30T05:55:00.881926+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XRP/USD | 0.94387 | 66.055 | 59.515 | +0.65% | +0.24% | 1.53x | 0.1 | 2026-11-30T05:55:00.881926+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 4 | AVAX/USD | 6.423 | 59.197 | 44.119 | +0.58% | +0.02% | 3.00x | 3.1 | 2026-11-30T05:55:00.881926+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ZEC/USD | 759.6 | 58.808 | 62.049 | +1.22% | -0.23% | 0.79x | 3.0 | 2026-11-30T05:55:00.881926+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | HYPE/USD | 66.92 | 58.807 | 65.303 | +1.58% | -0.37% | 0.54x | 1.5 | 2026-11-30T05:55:00.881926+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XDG/USD | 0.0576198 | 54.884 | 55.900 | +0.32% | +0.11% | 0.84x | 0.4 | 2026-11-30T05:55:00.881926+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SOL/USD | 71.83 | 54.378 | 59.309 | +0.72% | +0.10% | 0.46x | 1.4 | 2026-11-30T05:55:00.881926+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ETH/USD | 1672.68 | 54.105 | 62.645 | +1.10% | -0.04% | 0.17x | 0.1 | 2026-11-30T05:55:00.881926+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | SUI/USD | 0.6574 | 51.664 | 56.161 | +0.27% | +0.29% | 0.41x | 1.5 | 2026-11-30T05:55:00.881926+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | AAVE/USD | 92.72 | 47.015 | 43.221 | +1.21% | +0.00% | 1.38x | 4.3 | 2026-11-30T05:55:00.881926+00:00 | Not calibrated | MODERATE 59/100 | HIGH 55/100 | Watch | WATCH |
| 12 | SENT/USD | 0.024477 | 43.966 | 46.951 | +2.60% | +0.36% | 0.52x | 4.5 | 2026-11-30T05:55:00.881926+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 65.303 | 66.92 | -0.37% | 0.54x |
| 2 | ETH/USD | 62.645 | 1672.68 | -0.04% | 0.17x |
| 3 | ZEC/USD | 62.049 | 759.6 | -0.23% | 0.79x |
| 4 | NEAR/USD | 61.387 | 2.986 | +0.11% | 8.39x |
| 5 | XRP/USD | 59.515 | 0.94387 | +0.24% | 1.53x |
| 6 | SOL/USD | 59.309 | 71.83 | +0.10% | 0.46x |
| 7 | SUI/USD | 56.161 | 0.6574 | +0.29% | 0.41x |
| 8 | XDG/USD | 55.900 | 0.0576198 | +0.11% | 0.84x |
| 9 | PEPE/USD | 52.243 | 3.523e-06 | -0.20% | 5.89x |
| 10 | SENT/USD | 46.951 | 0.024477 | +0.36% | 0.52x |
| 11 | AVAX/USD | 44.119 | 6.423 | +0.02% | 3.00x |
| 12 | AAVE/USD | 43.221 | 92.72 | +0.00% | 1.38x |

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

- Persisted scans: 2405; predictions: 21209; observations: 1457059.
- Matured sampled outcomes across 1/6/24/48h: 54639; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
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

**Writer:** 46362163852 · **Generation:** 2405 · **Legacy run:** 46362163852
**Main quote time:** 2026-11-30T05:55:08.684888+00:00 · **Legacy report time:** 2026-11-30T05:56:13.539059+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.986 | 76.92 | +0.11% | 8.39x | STRONG 93/100 | HIGH 55/100 | Watch |
| 2 | PEPE/USD | 3.523e-06 | 66.25 | -0.20% | 5.89x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 3 | XRP/USD ⭐ | 0.94387 | 66.05 | +0.24% | 1.53x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 4 | AVAX/USD | 6.423 | 59.20 | +0.02% | 3.00x | STRONG 75/100 | HIGH 55/100 | Watch |
| 5 | ZEC/USD | 759.6 | 58.81 | -0.23% | 0.79x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 6 | HYPE/USD | 66.92 | 58.81 | -0.37% | 0.54x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XDG/USD | 0.0576198 | 54.88 | +0.11% | 0.84x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 8 | SOL/USD | 71.83 | 54.38 | +0.10% | 0.46x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 9 | ETH/USD | 1672.68 | 54.11 | -0.04% | 0.17x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | SUI/USD | 0.6574 | 51.66 | +0.29% | 0.41x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 11 | AAVE/USD | 92.72 | 47.02 | +0.00% | 1.38x | MODERATE 59/100 | HIGH 55/100 | Watch |
| 12 | SENT/USD | 0.024477 | 43.97 | +0.36% | 0.52x | MODERATE 52/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.9885 | 67.60 | +0.11% | 8.39x | 13826 | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD ⭐ | 0.94299 | 59.86 | +0.24% | 1.53x | 21671 | STRONG 85/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NEAR/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
