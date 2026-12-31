# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T21:36:24.824841+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53041309263
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7286b81f65f097e8c6ea349eb7afff9c3a1c0570 (atomic ledger/results publication)
**Ledger generation:** 6088 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 1052.03 | 115.052 | 95.199 | +8.08% | +0.97% | 9.95x | 9.6 | 2026-12-31T21:36:18.477597+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.00373 | 106.344 | 90.419 | +7.12% | +2.56% | 1.31x | 13.4 | 2026-12-31T21:36:18.477597+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HYPE/USD | 71.2 | 95.451 | 98.595 | +7.60% | +0.32% | 0.52x | 2.8 | 2026-12-31T21:36:18.477597+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | CC/USD | 0.10139 | 94.957 | 81.736 | +4.17% | +0.70% | 1.97x | 4.9 | 2026-12-31T21:36:18.477597+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | STRK/USD | 0.07686 | 80.558 | 78.930 | +4.44% | +1.31% | 0.51x | 14.3 | 2026-12-31T21:36:18.477597+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ATOM/USD | 0.9576 | 75.889 | 58.261 | +4.56% | +0.53% | 5.46x | 12.5 | 2026-12-31T21:36:18.477597+00:00 | Not calibrated | STRONG 88/100 | HIGH 66/100 | Consider small entry | WATCH |
| 7 | XMR/USD | 397.81 | 64.784 | 48.765 | +0.34% | +0.20% | 2.77x | 5.0 | 2026-12-31T21:36:18.477597+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.739 | 56.801 | 56.654 | +3.11% | +0.15% | 0.94x | 20.1 | 2026-12-31T21:36:18.477597+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | PENGU/USD | 0.003576 | 54.209 | 40.944 | +0.68% | +1.05% | 1.80x | 2.8 | 2026-12-31T21:36:18.477597+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 10 | PAXG/USD | 3551.7 | 52.100 | 49.191 | +1.27% | -0.01% | 1.30x | 1.7 | 2026-12-31T21:36:18.477597+00:00 | Not calibrated | WEAK 36/100 | HIGH 61/100 | Watch | WATCH |
| 11 | QNT/USD | 114.65 | 45.803 | 49.201 | +1.14% | +0.77% | 0.27x | 5.2 | 2026-12-31T21:36:18.477597+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 98.595 | 71.2 | +0.32% | 0.52x |
| 2 | ZEC/USD | 95.199 | 1052.03 | +0.97% | 9.95x |
| 3 | PUMP/USD | 90.419 | 0.00373 | +2.56% | 1.31x |
| 4 | CC/USD | 81.736 | 0.10139 | +0.70% | 1.97x |
| 5 | STRK/USD | 78.930 | 0.07686 | +1.31% | 0.51x |
| 6 | ATOM/USD | 58.261 | 0.9576 | +0.53% | 5.46x |
| 7 | DGAI/USD | 56.654 | 0.739 | +0.15% | 0.94x |
| 8 | QNT/USD | 49.201 | 114.65 | +0.77% | 0.27x |
| 9 | PAXG/USD | 49.191 | 3551.7 | -0.01% | 1.30x |
| 10 | XMR/USD | 48.765 | 397.81 | +0.20% | 2.77x |
| 11 | PENGU/USD | 40.944 | 0.003576 | +1.05% | 1.80x |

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

- Persisted scans: 6088; predictions: 59025; observations: 3676786.
- Matured sampled outcomes across 1/6/24/48h: 182360; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1316 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53041309263 · **Generation:** 6088 · **Legacy run:** 53041309263
**Main quote time:** 2026-12-31T21:36:24.824841+00:00 · **Legacy report time:** 2026-12-31T21:37:02.295863+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 1052.03 | 115.05 | +0.97% | 9.95x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.00373 | 106.34 | +2.56% | 1.31x | STRONG 100/100 | HIGH 61/100 | Watch |
| 3 | HYPE/USD | 71.2 | 95.45 | +0.32% | 0.52x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 4 | CC/USD ⭐ | 0.10139 | 94.96 | +0.70% | 1.97x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | STRK/USD | 0.07686 | 80.56 | +1.31% | 0.51x | MODERATE 65/100 | VERY_HIGH 76/100 | Watch |
| 6 | ATOM/USD ⭐ | 0.9576 | 75.89 | +0.53% | 5.46x | STRONG 98/100 | HIGH 66/100 | Consider small entry |
| 7 | XMR/USD | 397.81 | 64.78 | +0.20% | 2.77x | STRONG 87/100 | HIGH 55/100 | Watch |
| 8 | DGAI/USD | 0.739 | 56.80 | +0.15% | 0.94x | WEAK 38/100 | VERY_HIGH 74/100 | Watch |
| 9 | PENGU/USD | 0.003576 | 54.21 | +1.05% | 1.80x | STRONG 72/100 | HIGH 55/100 | Watch |
| 10 | PAXG/USD | 3551.7 | 52.10 | -0.01% | 1.30x | WEAK 36/100 | HIGH 61/100 | Watch |
| 11 | QNT/USD | 114.65 | 45.80 | +0.77% | 0.27x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.10151 | 100.00 | +0.70% | 1.97x | 21374 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 1052.27 | 95.91 | +0.97% | 9.95x | 53219 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | PUMP/USD ⭐ | 0.00373 | 92.20 | +2.56% | 1.31x | 8019 | STRONG 96/100 | HIGH 61/100 | Watch |
| 4 | ATOM/USD ⭐ | 0.9576 | 81.12 | +0.53% | 5.46x | 2917 | STRONG 100/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, PUMP/USD, CC/USD, ATOM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
