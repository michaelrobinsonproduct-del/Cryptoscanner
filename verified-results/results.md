# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T21:00:27.965955+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47568121604
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 84fb76735bc0a2aa62dc93d988e2ce276dec6a75 (atomic ledger/results publication)
**Ledger generation:** 3165 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HBAR/USD | 0.04653 | 110.902 | 91.689 | +5.70% | +0.84% | 2.66x | 6.5 | 2026-12-05T21:00:19.760633+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XLM/USD | 0.10972 | 107.257 | 92.827 | +5.76% | +0.93% | 1.98x | 5.0 | 2026-12-05T21:00:19.760633+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PEPE/USD | 3.004e-06 | 98.445 | 96.664 | +8.02% | +0.60% | 0.88x | 6.7 | 2026-12-05T21:00:19.760633+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 4 | VVV/USD | 23.253 | 92.128 | 96.773 | +7.56% | +0.06% | 0.51x | 6.5 | 2026-12-05T21:00:19.760633+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SKY/USD | 0.04331 | 71.713 | 73.922 | +8.28% | +0.28% | 0.64x | 11.6 | 2026-12-05T21:00:19.760633+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.7428 | 71.103 | 77.093 | +7.78% | -0.34% | 0.57x | 8.1 | 2026-12-05T21:00:19.760633+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | ATOM/USD | 0.9792 | 69.189 | 52.189 | +3.44% | +0.40% | 4.02x | 13.3 | 2026-12-05T21:00:19.760633+00:00 | Not calibrated | STRONG 85/100 | HIGH 66/100 | Watch | WATCH |
| 8 | ENA/USD | 0.0871 | 63.924 | 66.540 | +2.47% | -0.11% | 0.80x | 11.5 | 2026-12-05T21:00:19.760633+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 9 | CC/USD | 0.06674 | 63.760 | 68.081 | +3.39% | +0.53% | 0.30x | 10.5 | 2026-12-05T21:00:19.760633+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | PIEVERSE/USD | 2.9992 | 62.710 | 62.863 | +8.27% | +1.03% | 0.47x | 29.4 | 2026-12-05T21:00:19.760633+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | ICP/USD | 1.528 | 48.272 | 40.844 | +0.86% | +0.46% | 1.51x | 13.1 | 2026-12-05T21:00:19.760633+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 12 | WIF/USD | 0.1156 | 29.814 | 33.043 | +0.43% | -0.09% | 0.72x | 8.6 | 2026-12-05T21:00:19.760633+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 96.773 | 23.253 | +0.06% | 0.51x |
| 2 | PEPE/USD | 96.664 | 3.004e-06 | +0.60% | 0.88x |
| 3 | XLM/USD | 92.827 | 0.10972 | +0.93% | 1.98x |
| 4 | HBAR/USD | 91.689 | 0.04653 | +0.84% | 2.66x |
| 5 | TRUMP/USD | 77.093 | 0.7428 | -0.34% | 0.57x |
| 6 | SKY/USD | 73.922 | 0.04331 | +0.28% | 0.64x |
| 7 | CC/USD | 68.081 | 0.06674 | +0.53% | 0.30x |
| 8 | ENA/USD | 66.540 | 0.0871 | -0.11% | 0.80x |
| 9 | PIEVERSE/USD | 62.863 | 2.9992 | +1.03% | 0.47x |
| 10 | ATOM/USD | 52.189 | 0.9792 | +0.40% | 4.02x |
| 11 | ICP/USD | 40.844 | 1.528 | +0.46% | 1.51x |
| 12 | WIF/USD | 33.043 | 0.1156 | -0.09% | 0.72x |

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

- Persisted scans: 3165; predictions: 28942; observations: 1919501.
- Matured sampled outcomes across 1/6/24/48h: 80529; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 432 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47568121604 · **Generation:** 3165 · **Legacy run:** 47568121604
**Main quote time:** 2026-12-05T21:00:27.965955+00:00 · **Legacy report time:** 2026-12-05T21:00:58.048388+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HBAR/USD ⭐ | 0.04653 | 110.90 | +0.84% | 2.66x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XLM/USD ⭐ | 0.10972 | 107.26 | +0.93% | 1.98x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PEPE/USD | 3.004e-06 | 98.44 | +0.60% | 0.88x | STRONG 79/100 | HIGH 62/100 | Watch |
| 4 | VVV/USD | 23.253 | 92.13 | +0.06% | 0.51x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 5 | SKY/USD | 0.04331 | 71.71 | +0.28% | 0.64x | MODERATE 61/100 | VERY_HIGH 81/100 | Watch |
| 6 | TRUMP/USD | 0.7428 | 71.10 | -0.34% | 0.57x | WEAK 41/100 | VERY_HIGH 81/100 | Watch |
| 7 | ATOM/USD ⭐ | 0.9792 | 69.19 | +0.40% | 4.02x | STRONG 95/100 | HIGH 66/100 | Consider small entry |
| 8 | ENA/USD | 0.0871 | 63.92 | -0.11% | 0.80x | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing |
| 9 | CC/USD | 0.06674 | 63.76 | +0.53% | 0.30x | MODERATE 57/100 | VERY_HIGH 76/100 | Watch |
| 10 | PIEVERSE/USD | 2.9992 | 62.71 | +1.03% | 0.47x | MODERATE 51/100 | EXTREME 87/100 | Do nothing |
| 11 | ICP/USD | 1.528 | 48.27 | +0.46% | 1.51x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 12 | WIF/USD | 0.1156 | 29.81 | -0.09% | 0.72x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HBAR/USD ⭐ | 0.04653 | 100.00 | +0.84% | 2.66x | 34698 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XLM/USD ⭐ | 0.10966 | 94.67 | +0.93% | 1.98x | 31051 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | MEGA/USD | 0.03693 | 75.91 | +0.30% | 1.12x | 5724 | MODERATE 58/100 | VERY_HIGH 84/100 | Watch |
| 4 | ATOM/USD ⭐ | 0.9792 | 75.37 | +0.40% | 4.02x | 4945 | STRONG 98/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** HBAR/USD, XLM/USD, ATOM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
