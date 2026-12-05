# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T23:42:42.124892+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47583160099
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 0a1afa2b387d593995803fef7a3426cb590d0374 (atomic ledger/results publication)
**Ledger generation:** 3178 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 2.992e-06 | 110.145 | 96.654 | +7.59% | +0.17% | 2.26x | 6.7 | 2026-12-05T23:42:35.459000+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XLM/USD | 0.115703 | 98.202 | 98.133 | +11.53% | +0.66% | 0.68x | 3.7 | 2026-12-05T23:42:35.459000+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | VVV/USD | 23.335 | 89.096 | 96.142 | +7.94% | +0.01% | 0.29x | 7.7 | 2026-12-05T23:42:35.459000+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | TON/USD | 0.766 | 87.149 | 75.400 | +11.50% | -0.65% | 2.73x | 13.1 | 2026-12-05T23:42:35.459000+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 5 | ENA/USD | 0.0877 | 85.958 | 71.528 | +3.18% | -0.11% | 3.00x | 11.4 | 2026-12-05T23:42:35.459000+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |
| 6 | SKY/USD | 0.0427 | 79.640 | 74.408 | +6.75% | -1.95% | 5.49x | 9.4 | 2026-12-05T23:42:35.459000+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 7 | TRUMP/USD | 0.7404 | 76.024 | 75.668 | +7.43% | -0.24% | 1.16x | 6.8 | 2026-12-05T23:42:35.459000+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | BILL/USD | 0.003479 | 68.636 | 71.266 | +9.40% | +0.32% | 0.58x | 11.4 | 2026-12-05T23:42:35.459000+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | ATOM/USD | 0.9897 | 59.289 | 57.569 | +4.55% | +0.35% | 1.00x | 15.2 | 2026-12-05T23:42:35.459000+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5563 | 58.185 | 55.094 | +0.27% | +0.33% | 1.15x | 3.6 | 2026-12-05T23:42:35.459000+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 11 | SHIB/USD | 2.964e-06 | 52.582 | 36.904 | +0.47% | +0.14% | 3.84x | 3.4 | 2026-12-05T23:42:35.459000+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 12 | SEI/USD | 0.02925 | 37.933 | 42.182 | +2.13% | +0.90% | 0.13x | 13.7 | 2026-12-05T23:42:35.459000+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XLM/USD | 98.133 | 0.115703 | +0.66% | 0.68x |
| 2 | PEPE/USD | 96.654 | 2.992e-06 | +0.17% | 2.26x |
| 3 | VVV/USD | 96.142 | 23.335 | +0.01% | 0.29x |
| 4 | TRUMP/USD | 75.668 | 0.7404 | -0.24% | 1.16x |
| 5 | TON/USD | 75.400 | 0.766 | -0.65% | 2.73x |
| 6 | SKY/USD | 74.408 | 0.0427 | -1.95% | 5.49x |
| 7 | ENA/USD | 71.528 | 0.0877 | -0.11% | 3.00x |
| 8 | BILL/USD | 71.266 | 0.003479 | +0.32% | 0.58x |
| 9 | ATOM/USD | 57.569 | 0.9897 | +0.35% | 1.00x |
| 10 | SUI/USD | 55.094 | 0.5563 | +0.33% | 1.15x |
| 11 | SEI/USD | 42.182 | 0.02925 | +0.90% | 0.13x |
| 12 | SHIB/USD | 36.904 | 2.964e-06 | +0.14% | 3.84x |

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

- Persisted scans: 3178; predictions: 29097; observations: 1927392.
- Matured sampled outcomes across 1/6/24/48h: 81070; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 439 (sampled only; not a success-rate estimate).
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

**Writer:** 47583160099 · **Generation:** 3178 · **Legacy run:** 47583160099
**Main quote time:** 2026-12-05T23:42:42.124892+00:00 · **Legacy report time:** 2026-12-05T23:43:17.867168+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 2.992e-06 | 110.14 | +0.17% | 2.26x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XLM/USD | 0.115703 | 98.20 | +0.66% | 0.68x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 3 | VVV/USD | 23.335 | 89.10 | +0.01% | 0.29x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 4 | TON/USD | 0.766 | 87.15 | -0.65% | 2.73x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 5 | ENA/USD | 0.0877 | 85.96 | -0.11% | 3.00x | MODERATE 68/100 | HIGH 67/100 | Watch |
| 6 | SKY/USD | 0.0427 | 79.64 | -1.95% | 5.49x | STRONG 70/100 | VERY_HIGH 70/100 | Do nothing |
| 7 | TRUMP/USD | 0.7404 | 76.02 | -0.24% | 1.16x | MODERATE 48/100 | VERY_HIGH 73/100 | Watch |
| 8 | BILL/USD | 0.003479 | 68.64 | +0.32% | 0.58x | MODERATE 59/100 | VERY_HIGH 81/100 | Watch |
| 9 | ATOM/USD | 0.9897 | 59.29 | +0.35% | 1.00x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |
| 10 | SUI/USD | 0.5563 | 58.19 | +0.33% | 1.15x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 11 | SHIB/USD | 2.964e-06 | 52.58 | +0.14% | 3.84x | STRONG 71/100 | HIGH 60/100 | Watch |
| 12 | SEI/USD | 0.02925 | 37.93 | +0.90% | 0.13x | WEAK 44/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 2.99e-06 | 92.19 | +0.17% | 2.26x | 12575 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | MEGA/USD | 0.03898 | 88.28 | +0.44% | 11.18x | 8581 | STRONG 84/100 | VERY_HIGH 77/100 | Watch |

**Same-run overlap:** PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
