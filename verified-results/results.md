# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T16:50:30.826412+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47543761592
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** a2c0fe458c682bfd92cd0c202ba93b2e7965df0c (atomic ledger/results publication)
**Ledger generation:** 3145 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TON/USD | 0.742 | 90.667 | 79.836 | +8.01% | +2.90% | 0.63x | 13.5 | 2026-12-05T16:50:23.931064+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | VVV/USD | 22.655 | 83.369 | 82.809 | +4.79% | +1.73% | 0.19x | 11.5 | 2026-12-05T16:50:23.931064+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ASTER/USD | 0.37655 | 83.034 | 80.713 | +10.60% | +1.10% | 0.68x | 10.4 | 2026-12-05T16:50:23.931064+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | PEPE/USD | 2.833e-06 | 77.254 | 62.785 | +1.87% | +2.09% | 1.40x | 10.6 | 2026-12-05T16:50:23.931064+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XLM/USD | 0.105948 | 73.613 | 67.760 | +2.13% | +1.32% | 0.93x | 4.2 | 2026-12-05T16:50:23.931064+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 6 | HBAR/USD | 0.0448 | 67.808 | 65.171 | +1.77% | +1.08% | 0.72x | 4.5 | 2026-12-05T16:50:23.931064+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | CT/USD | 0.1362 | 64.284 | 62.116 | +9.75% | +0.52% | 0.96x | 29.4 | 2026-12-05T16:50:23.931064+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | TRUMP/USD | 0.7028 | 63.001 | 40.035 | +1.97% | +2.88% | 1.86x | 20.0 | 2026-12-05T16:50:23.931064+00:00 | Not calibrated | STRONG 72/100 | HIGH 66/100 | Watch | WATCH |
| 9 | SKY/USD | 0.04129 | 60.055 | 52.240 | +3.23% | +1.57% | 0.99x | 12.1 | 2026-12-05T16:50:23.931064+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | BILL/USD | 0.003313 | 55.750 | 54.123 | +4.18% | +1.31% | 0.51x | 15.1 | 2026-12-05T16:50:23.931064+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | MEGA/USD | 0.03567 | 50.041 | 49.754 | +4.02% | +0.85% | 0.60x | 19.6 | 2026-12-05T16:50:23.931064+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | USELESS/USD | 0.07059 | 49.259 | 45.858 | +3.14% | +1.60% | 0.54x | 31.2 | 2026-12-05T16:50:23.931064+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 82.809 | 22.655 | +1.73% | 0.19x |
| 2 | ASTER/USD | 80.713 | 0.37655 | +1.10% | 0.68x |
| 3 | TON/USD | 79.836 | 0.742 | +2.90% | 0.63x |
| 4 | XLM/USD | 67.760 | 0.105948 | +1.32% | 0.93x |
| 5 | HBAR/USD | 65.171 | 0.0448 | +1.08% | 0.72x |
| 6 | PEPE/USD | 62.785 | 2.833e-06 | +2.09% | 1.40x |
| 7 | CT/USD | 62.116 | 0.1362 | +0.52% | 0.96x |
| 8 | BILL/USD | 54.123 | 0.003313 | +1.31% | 0.51x |
| 9 | SKY/USD | 52.240 | 0.04129 | +1.57% | 0.99x |
| 10 | MEGA/USD | 49.754 | 0.03567 | +0.85% | 0.60x |
| 11 | USELESS/USD | 45.858 | 0.07059 | +1.60% | 0.54x |
| 12 | TRUMP/USD | 40.035 | 0.7028 | +2.88% | 1.86x |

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

- Persisted scans: 3145; predictions: 28705; observations: 1907361.
- Matured sampled outcomes across 1/6/24/48h: 79623; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 423 (sampled only; not a success-rate estimate).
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

**Writer:** 47543761592 · **Generation:** 3145 · **Legacy run:** 47543761592
**Main quote time:** 2026-12-05T16:50:30.826412+00:00 · **Legacy report time:** 2026-12-05T16:50:59.445119+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TON/USD | 0.742 | 90.67 | +2.90% | 0.63x | STRONG 70/100 | VERY_HIGH 76/100 | Watch |
| 2 | VVV/USD | 22.655 | 83.37 | +1.73% | 0.19x | MODERATE 67/100 | VERY_HIGH 76/100 | Watch |
| 3 | ASTER/USD | 0.37655 | 83.03 | +1.10% | 0.68x | MODERATE 67/100 | VERY_HIGH 76/100 | Watch |
| 4 | PEPE/USD ⭐ | 2.833e-06 | 77.25 | +2.09% | 1.40x | STRONG 89/100 | HIGH 61/100 | Watch |
| 5 | XLM/USD | 0.105948 | 73.61 | +1.32% | 0.93x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 6 | HBAR/USD | 0.0448 | 67.81 | +1.08% | 0.72x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 7 | CT/USD | 0.1362 | 64.28 | +0.52% | 0.96x | MODERATE 52/100 | VERY_HIGH 79/100 | Watch |
| 8 | TRUMP/USD ⭐ | 0.7028 | 63.00 | +2.88% | 1.86x | STRONG 82/100 | HIGH 66/100 | Consider small entry |
| 9 | SKY/USD | 0.04129 | 60.06 | +1.57% | 0.99x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |
| 10 | BILL/USD | 0.003313 | 55.75 | +1.31% | 0.51x | MODERATE 53/100 | VERY_HIGH 81/100 | Watch |
| 11 | MEGA/USD | 0.03567 | 50.04 | +0.85% | 0.60x | MODERATE 50/100 | EXTREME 88/100 | Do nothing |
| 12 | USELESS/USD | 0.07059 | 49.26 | +1.60% | 0.54x | MODERATE 45/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.7028 | 72.97 | +2.88% | 1.86x | 4951 | STRONG 91/100 | HIGH 60/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 2.832e-06 | 66.89 | +2.09% | 1.40x | 16058 | STRONG 83/100 | HIGH 61/100 | Watch |
| 3 | GRASS/USD | 0.2517 | 52.66 | +1.61% | 1.19x | 1468 | MODERATE 46/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** PEPE/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
