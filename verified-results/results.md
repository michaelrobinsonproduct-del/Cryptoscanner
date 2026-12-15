# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T07:54:06.026529+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49491480632
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c8d80e7f12110460df4f4e218207ed7da1e2890b (atomic ledger/results publication)
**Ledger generation:** 4224 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00776 | 72.496 | 79.543 | +6.74% | -0.39% | 0.49x | 12.9 | 2026-12-15T07:53:59.248697+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | QNT/USD | 113.75 | 62.895 | 57.140 | +2.30% | +0.03% | 1.56x | 5.3 | 2026-12-15T07:53:59.248697+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ICNT/USD | 0.4499 | 61.724 | 51.477 | +3.14% | +1.50% | 1.28x | 15.6 | 2026-12-15T07:53:59.248697+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XAUT/USD | 3690.3 | 57.052 | 41.224 | +1.19% | +0.17% | 3.56x | 0.3 | 2026-12-15T07:53:59.248697+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 5 | STRK/USD | 0.0429 | 52.467 | 43.666 | +1.35% | +1.15% | 1.31x | 16.4 | 2026-12-15T07:53:59.248697+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PAXG/USD | 3688.43 | 52.133 | 45.074 | +1.26% | +0.23% | 1.59x | 1.2 | 2026-12-15T07:53:59.248697+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 7 | INJ/USD | 4.692 | 49.772 | 48.212 | +1.49% | -0.32% | 1.31x | 6.4 | 2026-12-15T07:53:59.248697+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SAPIEN/USD | 0.04064 | 48.732 | 66.177 | +5.78% | -3.84% | 1.18x | 12.3 | 2026-12-15T07:53:59.248697+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 9 | ALGO/USD | 0.0928 | 43.949 | 56.146 | +1.98% | -0.53% | 0.04x | 7.5 | 2026-12-15T07:53:59.248697+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | SYN/USD | 0.073 | 37.376 | 30.538 | +1.81% | +1.37% | 1.00x | 27.4 | 2026-12-15T07:53:59.248697+00:00 | Not calibrated | WEAK 39/100 | EXTREME 86/100 | Do nothing | WATCH |
| 11 | CC/USD | 0.07068 | 35.278 | 40.848 | +1.04% | +0.09% | 0.40x | 7.1 | 2026-12-15T07:53:59.248697+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TRUST/USD | 0.08187 | 19.626 | 28.111 | +0.68% | -0.50% | 0.40x | 18.3 | 2026-12-15T07:53:59.248697+00:00 | Not calibrated | WEAK 10/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 79.543 | 0.00776 | -0.39% | 0.49x |
| 2 | SAPIEN/USD | 66.177 | 0.04064 | -3.84% | 1.18x |
| 3 | QNT/USD | 57.140 | 113.75 | +0.03% | 1.56x |
| 4 | ALGO/USD | 56.146 | 0.0928 | -0.53% | 0.04x |
| 5 | ICNT/USD | 51.477 | 0.4499 | +1.50% | 1.28x |
| 6 | INJ/USD | 48.212 | 4.692 | -0.32% | 1.31x |
| 7 | PAXG/USD | 45.074 | 3688.43 | +0.23% | 1.59x |
| 8 | STRK/USD | 43.666 | 0.0429 | +1.15% | 1.31x |
| 9 | XAUT/USD | 41.224 | 3690.3 | +0.17% | 3.56x |
| 10 | CC/USD | 40.848 | 0.07068 | +0.09% | 0.40x |
| 11 | SYN/USD | 30.538 | 0.073 | +1.37% | 1.00x |
| 12 | TRUST/USD | 28.111 | 0.08187 | -0.50% | 0.40x |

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

- Persisted scans: 4224; predictions: 40604; observations: 2555194.
- Matured sampled outcomes across 1/6/24/48h: 121282; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 980 (sampled only; not a success-rate estimate).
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

**Writer:** 49491480632 · **Generation:** 4224 · **Legacy run:** 49491480632
**Main quote time:** 2026-12-15T07:54:06.026529+00:00 · **Legacy report time:** 2026-12-15T07:54:30.419955+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00776 | 72.50 | -0.39% | 0.49x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 2 | QNT/USD | 113.75 | 62.89 | +0.03% | 1.56x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 3 | ICNT/USD ⭐ | 0.4499 | 61.72 | +1.50% | 1.28x | STRONG 71/100 | HIGH 61/100 | Watch |
| 4 | XAUT/USD ⭐ | 3690.3 | 57.05 | +0.17% | 3.56x | STRONG 84/100 | HIGH 60/100 | Watch |
| 5 | STRK/USD ⭐ | 0.0429 | 52.47 | +1.15% | 1.31x | STRONG 76/100 | HIGH 61/100 | Watch |
| 6 | PAXG/USD ⭐ | 3688.43 | 52.13 | +0.23% | 1.59x | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 7 | INJ/USD | 4.692 | 49.77 | -0.32% | 1.31x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 8 | SAPIEN/USD | 0.04064 | 48.73 | -3.84% | 1.18x | WEAK 29/100 | VERY_HIGH 83/100 | Do nothing |
| 9 | ALGO/USD | 0.0928 | 43.95 | -0.53% | 0.04x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | SYN/USD | 0.073 | 37.38 | +1.37% | 1.00x | WEAK 39/100 | EXTREME 86/100 | Do nothing |
| 11 | CC/USD | 0.07068 | 35.28 | +0.09% | 0.40x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 12 | TRUST/USD | 0.08187 | 19.63 | -0.50% | 0.40x | WEAK 10/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ICNT/USD ⭐ | 0.4505 | 71.31 | +1.50% | 1.28x | 6912 | STRONG 76/100 | HIGH 61/100 | Watch |
| 2 | XAUT/USD ⭐ | 3689.5 | 51.19 | +0.17% | 3.56x | 1491 | STRONG 81/100 | HIGH 60/100 | Watch |
| 3 | PAXG/USD ⭐ | 3688.43 | 49.65 | +0.23% | 1.59x | 1696 | STRONG 80/100 | HIGH 55/100 | Consider small entry |
| 4 | STRK/USD ⭐ | 0.04265 | 43.17 | +1.15% | 1.31x | 6889 | MODERATE 67/100 | HIGH 67/100 | Watch |
| 5 | CAP/USD | 0.12858 | 34.84 | +0.17% | 1.54x | 9803 | MODERATE 52/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ICNT/USD, XAUT/USD, STRK/USD, PAXG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
