# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T07:13:50.011262+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49996967709
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ea3aaebb0c70f026572e18da50b511186f30532e (atomic ledger/results publication)
**Ledger generation:** 4469 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | AAVE/USD | 92 | 99.888 | 90.149 | +6.60% | -0.30% | 2.13x | 4.3 | 2026-12-17T07:13:43.785916+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XLM/USD | 0.117866 | 99.262 | 81.117 | +3.92% | +0.63% | 11.41x | 2.6 | 2026-12-17T07:13:43.785916+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SUI/USD | 0.547 | 94.092 | 80.790 | +3.81% | +0.38% | 2.14x | 1.8 | 2026-12-17T07:13:43.785916+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ADA/USD | 0.124246 | 89.182 | 74.955 | +3.15% | -0.15% | 3.99x | 4.0 | 2026-12-17T07:13:43.785916+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LINK/USD | 7.35966 | 88.606 | 92.573 | +5.80% | -0.12% | 0.66x | 6.0 | 2026-12-17T07:13:43.785916+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.002527 | 87.578 | 70.195 | +4.34% | +0.48% | 4.05x | 4.0 | 2026-12-17T07:13:43.785916+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | PEPE/USD | 3.756e-06 | 81.787 | 75.507 | +3.39% | -0.63% | 1.95x | 2.7 | 2026-12-17T07:13:43.785916+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 8 | HYPE/USD | 65.45 | 76.038 | 74.514 | +3.01% | +0.38% | 0.96x | 3.1 | 2026-12-17T07:13:43.785916+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ETH/USD | 1405 | 75.134 | 78.760 | +3.40% | -0.02% | 0.65x | 0.1 | 2026-12-17T07:13:43.785916+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | TAO/USD | 157.2052 | 73.013 | 78.465 | +3.96% | -0.20% | 0.55x | 7.7 | 2026-12-17T07:13:43.785916+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | ENA/USD | 0.1076 | 72.796 | 81.236 | +5.18% | +0.00% | 0.16x | 9.3 | 2026-12-17T07:13:43.785916+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XBT/USD | 45090.8 | 71.976 | 72.654 | +2.52% | -0.08% | 0.97x | 0.0 | 2026-12-17T07:13:43.785916+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 92.573 | 7.35966 | -0.12% | 0.66x |
| 2 | AAVE/USD | 90.149 | 92 | -0.30% | 2.13x |
| 3 | ENA/USD | 81.236 | 0.1076 | +0.00% | 0.16x |
| 4 | XLM/USD | 81.117 | 0.117866 | +0.63% | 11.41x |
| 5 | SUI/USD | 80.790 | 0.547 | +0.38% | 2.14x |
| 6 | ETH/USD | 78.760 | 1405 | -0.02% | 0.65x |
| 7 | TAO/USD | 78.465 | 157.2052 | -0.20% | 0.55x |
| 8 | PEPE/USD | 75.507 | 3.756e-06 | -0.63% | 1.95x |
| 9 | ADA/USD | 74.955 | 0.124246 | -0.15% | 3.99x |
| 10 | HYPE/USD | 74.514 | 65.45 | +0.38% | 0.96x |
| 11 | XBT/USD | 72.654 | 45090.8 | -0.08% | 0.97x |
| 12 | PUMP/USD | 70.195 | 0.002527 | +0.48% | 4.05x |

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

- Persisted scans: 4469; predictions: 43500; observations: 2701522.
- Matured sampled outcomes across 1/6/24/48h: 128200; gap abstentions: 40889. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49996967709 · **Generation:** 4469 · **Legacy run:** 49996967709
**Main quote time:** 2026-12-17T07:13:50.011262+00:00 · **Legacy report time:** 2026-12-17T07:14:19.990871+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | AAVE/USD | 92 | 99.89 | -0.30% | 2.13x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | XLM/USD ⭐ | 0.117866 | 99.26 | +0.63% | 11.41x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.547 | 94.09 | +0.38% | 2.14x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ADA/USD | 0.124246 | 89.18 | -0.15% | 3.99x | STRONG 75/100 | HIGH 61/100 | Watch |
| 5 | LINK/USD | 7.35966 | 88.61 | -0.12% | 0.66x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 6 | PUMP/USD | 0.002527 | 87.58 | +0.48% | 4.05x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 7 | PEPE/USD | 3.756e-06 | 81.79 | -0.63% | 1.95x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 8 | HYPE/USD | 65.45 | 76.04 | +0.38% | 0.96x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 9 | ETH/USD | 1405 | 75.13 | -0.02% | 0.65x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 10 | TAO/USD | 157.2052 | 73.01 | -0.20% | 0.55x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 11 | ENA/USD | 0.1076 | 72.80 | +0.00% | 0.16x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 12 | XBT/USD | 45090.8 | 71.98 | -0.08% | 0.97x | WEAK 41/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.547 | 99.83 | +0.38% | 2.14x | 7938 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XLM/USD ⭐ | 0.117744 | 97.26 | +0.63% | 11.41x | 9596 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD | 25.71 | 86.84 | +1.16% | 1.61x | 9883 | STRONG 88/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XLM/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
