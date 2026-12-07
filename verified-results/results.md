# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T10:28:06.448581+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47799837651
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 8076299b48b283f8436a9d95f83cd9c9aa344625 (atomic ledger/results publication)
**Ledger generation:** 3376 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.81068 | 108.557 | 91.700 | +5.39% | +0.37% | 10.03x | 2.1 | 2026-12-07T10:27:57.646165+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1493.17 | 80.976 | 84.928 | +4.37% | -0.12% | 0.67x | 1.3 | 2026-12-07T10:27:57.646165+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XMR/USD | 318.05 | 78.984 | 87.725 | +6.65% | -0.48% | 0.37x | 24.5 | 2026-12-07T10:27:57.646165+00:00 | Not calibrated | WEAK 34/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | XDG/USD | 0.0503406 | 78.493 | 73.342 | +2.74% | +0.09% | 1.47x | 1.7 | 2026-12-07T10:27:57.646165+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XBT/USD | 47935.9 | 76.974 | 78.371 | +3.34% | +0.04% | 0.84x | 0.0 | 2026-12-07T10:27:57.646165+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 6 | TRX/USD | 0.266739 | 76.867 | 61.511 | +1.11% | +0.07% | 3.11x | 2.0 | 2026-12-07T10:27:57.646165+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ADA/USD | 0.131333 | 74.966 | 65.678 | +1.90% | +0.06% | 1.90x | 5.2 | 2026-12-07T10:27:57.646165+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.669e-06 | 73.878 | 84.192 | +4.56% | -0.62% | 0.28x | 5.5 | 2026-12-07T10:27:57.646165+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | PONS/USD | 0.0994 | 70.581 | 69.105 | +6.20% | -1.09% | 1.69x | 10.1 | 2026-12-07T10:27:57.646165+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 83/100 | Watch | WATCH |
| 10 | SOL/USD | 62.46 | 70.331 | 69.195 | +2.14% | -0.19% | 1.21x | 1.6 | 2026-12-07T10:27:57.646165+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 11 | VVV/USD | 24.594 | 69.494 | 79.615 | +4.81% | -0.38% | 0.18x | 6.9 | 2026-12-07T10:27:57.646165+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XLM/USD | 0.122829 | 68.963 | 69.603 | +2.65% | +0.44% | 0.71x | 6.0 | 2026-12-07T10:27:57.646165+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XRP/USD | 91.700 | 0.81068 | +0.37% | 10.03x |
| 2 | XMR/USD | 87.725 | 318.05 | -0.48% | 0.37x |
| 3 | ETH/USD | 84.928 | 1493.17 | -0.12% | 0.67x |
| 4 | PEPE/USD | 84.192 | 3.669e-06 | -0.62% | 0.28x |
| 5 | VVV/USD | 79.615 | 24.594 | -0.38% | 0.18x |
| 6 | XBT/USD | 78.371 | 47935.9 | +0.04% | 0.84x |
| 7 | XDG/USD | 73.342 | 0.0503406 | +0.09% | 1.47x |
| 8 | XLM/USD | 69.603 | 0.122829 | +0.44% | 0.71x |
| 9 | SOL/USD | 69.195 | 62.46 | -0.19% | 1.21x |
| 10 | PONS/USD | 69.105 | 0.0994 | -1.09% | 1.69x |
| 11 | ADA/USD | 65.678 | 0.131333 | +0.06% | 1.90x |
| 12 | TRX/USD | 61.511 | 0.266739 | +0.07% | 3.11x |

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

- Persisted scans: 3376; predictions: 31436; observations: 2047672.
- Matured sampled outcomes across 1/6/24/48h: 89189; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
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

**Writer:** 47799837651 · **Generation:** 3376 · **Legacy run:** 47799837651
**Main quote time:** 2026-12-07T10:28:06.448581+00:00 · **Legacy report time:** 2026-12-07T10:28:41.116979+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.81068 | 108.56 | +0.37% | 10.03x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD | 1493.17 | 80.98 | -0.12% | 0.67x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 3 | XMR/USD | 318.05 | 78.98 | -0.48% | 0.37x | WEAK 34/100 | EXTREME 88/100 | Do nothing |
| 4 | XDG/USD ⭐ | 0.0503406 | 78.49 | +0.09% | 1.47x | STRONG 84/100 | HIGH 55/100 | Watch |
| 5 | XBT/USD | 47935.9 | 76.97 | +0.04% | 0.84x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 6 | TRX/USD | 0.266739 | 76.87 | +0.07% | 3.11x | STRONG 83/100 | HIGH 55/100 | Watch |
| 7 | ADA/USD | 0.131333 | 74.97 | +0.06% | 1.90x | STRONG 72/100 | HIGH 55/100 | Watch |
| 8 | PEPE/USD | 3.669e-06 | 73.88 | -0.62% | 0.28x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 9 | PONS/USD | 0.0994 | 70.58 | -1.09% | 1.69x | MODERATE 50/100 | VERY_HIGH 83/100 | Watch |
| 10 | SOL/USD | 62.46 | 70.33 | -0.19% | 1.21x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 11 | VVV/USD | 24.594 | 69.49 | -0.38% | 0.18x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 12 | XLM/USD | 0.122829 | 68.96 | +0.44% | 0.71x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.80962 | 100.00 | +0.37% | 10.03x | 48309 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0502523 | 72.74 | +0.09% | 1.47x | 15061 | STRONG 81/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XRP/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
