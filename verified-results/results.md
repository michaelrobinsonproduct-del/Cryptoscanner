# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T01:29:01.023302+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46334704602
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 00debdbab3a03677a078e0ab9b6a0bc75abde154 (atomic ledger/results publication)
**Ledger generation:** 2379 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.9691 | 72.323 | 56.702 | +0.51% | +0.12% | 4.44x | 3.7 | 2026-11-30T01:28:54.211153+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.514e-06 | 70.804 | 54.244 | +1.24% | +0.31% | 2.75x | 2.8 | 2026-11-30T01:28:54.211153+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 767 | 63.652 | 64.983 | +2.21% | +0.44% | 0.65x | 11.0 | 2026-11-30T01:28:54.211153+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | XTZ/USD | 0.22604 | 57.584 | 41.919 | +2.10% | +0.13% | 2.94x | 7.5 | 2026-11-30T01:28:54.211153+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 5 | XMR/USD | 410.61 | 55.730 | 56.764 | +0.70% | -0.56% | 1.18x | 6.3 | 2026-11-30T01:28:54.211153+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 6 | AKT/USD | 0.4759 | 50.488 | 35.068 | +0.78% | +0.08% | 4.45x | 4.2 | 2026-11-30T01:28:54.211153+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 7 | DCR/USD | 10.424 | 49.365 | 32.584 | +0.43% | +0.36% | 11.74x | 2.9 | 2026-11-30T01:28:54.211153+00:00 | Not calibrated | STRONG 80/100 | HIGH 67/100 | Watch | WATCH |
| 8 | SENT/USD | 0.024639 | 47.587 | 50.480 | +3.28% | -0.20% | 0.81x | 7.3 | 2026-11-30T01:28:54.211153+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | ENA/USD | 0.1 | 45.253 | 37.666 | +0.70% | +0.40% | 1.56x | 10.0 | 2026-11-30T01:28:54.211153+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 10 | QNT/USD | 136.99 | 36.483 | 38.764 | +0.70% | +0.33% | 0.61x | 7.3 | 2026-11-30T01:28:54.211153+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | WLD/USD | 0.2428 | 36.222 | 35.616 | +0.62% | +0.08% | 1.02x | 4.1 | 2026-11-30T01:28:54.211153+00:00 | Not calibrated | WEAK 43/100 | HIGH 67/100 | Watch | WATCH |
| 12 | VIRTUAL/USD | 0.3523 | 30.328 | 30.754 | +0.37% | +0.09% | 0.91x | 5.7 | 2026-11-30T01:28:54.211153+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 64.983 | 767 | +0.44% | 0.65x |
| 2 | XMR/USD | 56.764 | 410.61 | -0.56% | 1.18x |
| 3 | NEAR/USD | 56.702 | 2.9691 | +0.12% | 4.44x |
| 4 | PEPE/USD | 54.244 | 3.514e-06 | +0.31% | 2.75x |
| 5 | SENT/USD | 50.480 | 0.024639 | -0.20% | 0.81x |
| 6 | XTZ/USD | 41.919 | 0.22604 | +0.13% | 2.94x |
| 7 | QNT/USD | 38.764 | 136.99 | +0.33% | 0.61x |
| 8 | ENA/USD | 37.666 | 0.1 | +0.40% | 1.56x |
| 9 | WLD/USD | 35.616 | 0.2428 | +0.08% | 1.02x |
| 10 | AKT/USD | 35.068 | 0.4759 | +0.08% | 4.45x |
| 11 | DCR/USD | 32.584 | 10.424 | +0.36% | 11.74x |
| 12 | VIRTUAL/USD | 30.754 | 0.3523 | +0.09% | 0.91x |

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

- Persisted scans: 2379; predictions: 20909; observations: 1441225.
- Matured sampled outcomes across 1/6/24/48h: 53542; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 46334704602 · **Generation:** 2379 · **Legacy run:** 46334704602
**Main quote time:** 2026-11-30T01:29:01.023302+00:00 · **Legacy report time:** 2026-11-30T01:29:53.120104+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.9691 | 72.32 | +0.12% | 4.44x | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.514e-06 | 70.80 | +0.31% | 2.75x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD | 767 | 63.65 | +0.44% | 0.65x | MODERATE 57/100 | VERY_HIGH 76/100 | Watch |
| 4 | XTZ/USD ⭐ | 0.22604 | 57.58 | +0.13% | 2.94x | STRONG 84/100 | HIGH 67/100 | Watch |
| 5 | XMR/USD | 410.61 | 55.73 | -0.56% | 1.18x | WEAK 38/100 | HIGH 68/100 | Watch |
| 6 | AKT/USD | 0.4759 | 50.49 | +0.08% | 4.45x | STRONG 70/100 | HIGH 60/100 | Watch |
| 7 | DCR/USD | 10.424 | 49.36 | +0.36% | 11.74x | STRONG 80/100 | HIGH 67/100 | Watch |
| 8 | SENT/USD | 0.024639 | 47.59 | -0.20% | 0.81x | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | ENA/USD | 0.1 | 45.25 | +0.40% | 1.56x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 10 | QNT/USD | 136.99 | 36.48 | +0.33% | 0.61x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 11 | WLD/USD ⭐ | 0.2428 | 36.22 | +0.08% | 1.02x | MODERATE 53/100 | HIGH 67/100 | Watch |
| 12 | VIRTUAL/USD | 0.3523 | 30.33 | +0.09% | 0.91x | WEAK 35/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.514e-06 | 58.64 | +0.31% | 2.75x | 8163 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.966 | 56.44 | +0.12% | 4.44x | 12793 | STRONG 83/100 | HIGH 55/100 | Watch |
| 3 | XTZ/USD ⭐ | 0.22604 | 50.46 | +0.13% | 2.94x | 1977 | STRONG 75/100 | VERY_HIGH 73/100 | Watch |
| 4 | WLD/USD ⭐ | 0.2428 | 38.54 | +0.08% | 1.02x | 4988 | MODERATE 54/100 | HIGH 67/100 | Watch |

**Same-run overlap:** NEAR/USD, PEPE/USD, XTZ/USD, WLD/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
