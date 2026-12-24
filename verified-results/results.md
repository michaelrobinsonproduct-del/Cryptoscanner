# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T11:40:48.960004+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51576448480
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2b5de60d1a8fe99b3a50d8a9af5f34ed766b51c5 (atomic ledger/results publication)
**Ledger generation:** 5268 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1328 | 98.632 | 82.500 | +5.40% | +0.23% | 7.53x | 7.5 | 2026-12-24T11:40:42.451769+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 34.109 | 98.051 | 87.674 | +5.27% | +0.21% | 1.93x | 8.5 | 2026-12-24T11:40:42.451769+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 750.18 | 95.336 | 90.617 | +5.40% | +0.56% | 1.19x | 4.4 | 2026-12-24T11:40:42.451769+00:00 | Not calibrated | STRONG 83/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XBT/USD | 48297.9 | 90.260 | 74.250 | +2.75% | +0.28% | 2.46x | 0.0 | 2026-12-24T11:40:42.451769+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | STRK/USD | 0.06005 | 87.300 | 69.792 | +9.10% | +1.09% | 2.20x | 30.0 | 2026-12-24T11:40:42.451769+00:00 | Not calibrated | STRONG 89/100 | HIGH 67/100 | Consider small entry | WATCH |
| 6 | HYPE/USD | 69.27 | 82.002 | 65.991 | +1.67% | +0.20% | 3.64x | 1.4 | 2026-12-24T11:40:42.451769+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | LIGHTER/USD | 2.48 | 81.507 | 77.810 | +7.50% | +0.85% | 0.94x | 4.0 | 2026-12-24T11:40:42.451769+00:00 | Not calibrated | STRONG 71/100 | HIGH 67/100 | Watch | WATCH |
| 8 | XRP/USD | 0.78828 | 81.147 | 67.603 | +1.81% | +0.18% | 2.26x | 0.1 | 2026-12-24T11:40:42.451769+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 9 | PUMP/USD | 0.002996 | 77.293 | 83.946 | +7.31% | -0.03% | 0.35x | 10.0 | 2026-12-24T11:40:42.451769+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | INJ/USD | 5.306 | 75.992 | 72.520 | +6.21% | +0.17% | 1.26x | 9.4 | 2026-12-24T11:40:42.451769+00:00 | Not calibrated | MODERATE 63/100 | HIGH 60/100 | Watch | WATCH |
| 11 | SUI/USD | 0.581 | 74.957 | 58.576 | +1.38% | +0.28% | 24.25x | 1.7 | 2026-12-24T11:40:42.451769+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | ETH/USD | 1561.46 | 74.855 | 71.915 | +2.42% | +0.04% | 1.28x | 0.1 | 2026-12-24T11:40:42.451769+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 90.617 | 750.18 | +0.56% | 1.19x |
| 2 | VVV/USD | 87.674 | 34.109 | +0.21% | 1.93x |
| 3 | PUMP/USD | 83.946 | 0.002996 | -0.03% | 0.35x |
| 4 | ENA/USD | 82.500 | 0.1328 | +0.23% | 7.53x |
| 5 | LIGHTER/USD | 77.810 | 2.48 | +0.85% | 0.94x |
| 6 | XBT/USD | 74.250 | 48297.9 | +0.28% | 2.46x |
| 7 | INJ/USD | 72.520 | 5.306 | +0.17% | 1.26x |
| 8 | ETH/USD | 71.915 | 1561.46 | +0.04% | 1.28x |
| 9 | STRK/USD | 69.792 | 0.06005 | +1.09% | 2.20x |
| 10 | XRP/USD | 67.603 | 0.78828 | +0.18% | 2.26x |
| 11 | HYPE/USD | 65.991 | 69.27 | +0.20% | 3.64x |
| 12 | SUI/USD | 58.576 | 0.581 | +0.28% | 24.25x |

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

- Persisted scans: 5268; predictions: 50958; observations: 3181417.
- Matured sampled outcomes across 1/6/24/48h: 150604; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1102 (sampled only; not a success-rate estimate).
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

**Writer:** 51576448480 · **Generation:** 5268 · **Legacy run:** 51576448480
**Main quote time:** 2026-12-24T11:40:48.960004+00:00 · **Legacy report time:** 2026-12-24T11:41:50.665414+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1328 | 98.63 | +0.23% | 7.53x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 34.109 | 98.05 | +0.21% | 1.93x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD ⭐ | 750.18 | 95.34 | +0.56% | 1.19x | STRONG 93/100 | HIGH 62/100 | Watch |
| 4 | XBT/USD ⭐ | 48297.9 | 90.26 | +0.28% | 2.46x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | STRK/USD ⭐ | 0.06005 | 87.30 | +1.09% | 2.20x | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 6 | HYPE/USD ⭐ | 69.27 | 82.00 | +0.20% | 3.64x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | LIGHTER/USD | 2.48 | 81.51 | +0.85% | 0.94x | STRONG 71/100 | HIGH 67/100 | Watch |
| 8 | XRP/USD ⭐ | 0.78828 | 81.15 | +0.18% | 2.26x | STRONG 96/100 | HIGH 55/100 | Watch |
| 9 | PUMP/USD | 0.002996 | 77.29 | -0.03% | 0.35x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |
| 10 | INJ/USD ⭐ | 5.306 | 75.99 | +0.17% | 1.26x | STRONG 73/100 | HIGH 60/100 | Watch |
| 11 | SUI/USD | 0.581 | 74.96 | +0.28% | 24.25x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 12 | ETH/USD | 1561.46 | 74.86 | +0.04% | 1.28x | MODERATE 62/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 750.69 | 100.00 | +0.56% | 1.19x | 40373 | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | XBT/USD ⭐ | 48306.9 | 91.89 | +0.28% | 2.46x | 140337 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ENA/USD ⭐ | 0.1328 | 89.77 | +0.23% | 7.53x | 5908 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | VVV/USD ⭐ | 34.109 | 89.36 | +0.21% | 1.93x | 10302 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | STRK/USD ⭐ | 0.05969 | 83.74 | +1.09% | 2.20x | 5405 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 6 | CC/USD | 0.08245 | 83.69 | +0.65% | 5.95x | 5719 | STRONG 97/100 | HIGH 60/100 | Consider small entry |
| 7 | XRP/USD ⭐ | 0.78889 | 80.00 | +0.18% | 2.26x | 21986 | STRONG 95/100 | HIGH 55/100 | Watch |
| 8 | HYPE/USD ⭐ | 69.26 | 77.62 | +0.20% | 3.64x | 11898 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | INJ/USD ⭐ | 5.306 | 73.56 | +0.17% | 1.26x | 2607 | STRONG 72/100 | HIGH 60/100 | Watch |

**Same-run overlap:** ENA/USD, VVV/USD, ZEC/USD, XBT/USD, STRK/USD, HYPE/USD, XRP/USD, INJ/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
