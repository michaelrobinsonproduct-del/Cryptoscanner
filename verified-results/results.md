# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T23:42:54.671152+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46538560299
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** f749400be0a142323d65c8a2655a850ce3ccfdc4 (atomic ledger/results publication)
**Ledger generation:** 2509 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0594996 | 96.822 | 79.999 | +3.59% | +0.36% | 4.29x | 0.3 | 2026-11-30T23:42:46.759032+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.002801 | 96.522 | 76.823 | +5.22% | +0.94% | 5.49x | 7.1 | 2026-11-30T23:42:46.759032+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PEPE/USD | 3.616e-06 | 88.159 | 69.947 | +4.18% | +0.64% | 4.21x | 5.5 | 2026-11-30T23:42:46.759032+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | NEAR/USD | 3.1216 | 88.033 | 92.609 | +5.67% | +0.67% | 0.21x | 4.2 | 2026-11-30T23:42:46.759032+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | HYPE/USD | 67.61 | 86.838 | 72.642 | +2.63% | -0.03% | 2.43x | 1.5 | 2026-11-30T23:42:46.759032+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 6 | LTC/USD | 44.05 | 77.685 | 61.090 | +1.03% | +0.32% | 2.70x | 2.3 | 2026-11-30T23:42:46.759032+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ETH/USD | 1665.2 | 75.024 | 59.480 | +0.64% | +0.11% | 10.89x | 0.1 | 2026-11-30T23:42:46.759032+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SKY/USD | 0.04993 | 74.349 | 76.500 | +6.57% | +1.30% | 0.14x | 10.0 | 2026-11-30T23:42:46.759032+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | XRP/USD | 0.94401 | 74.060 | 59.090 | +0.67% | +0.20% | 2.40x | 1.2 | 2026-11-30T23:42:46.759032+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SOL/USD | 72.65 | 73.731 | 67.366 | +1.86% | +0.60% | 1.34x | 1.4 | 2026-11-30T23:42:46.759032+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 11 | DOT/USD | 0.662 | 73.486 | 67.958 | +4.96% | +0.17% | 1.47x | 1.5 | 2026-11-30T23:42:46.759032+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 12 | SPACE/USD | 0.006024 | 70.072 | 71.993 | +11.31% | +0.18% | 0.72x | 10.0 | 2026-11-30T23:42:46.759032+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 92.609 | 3.1216 | +0.67% | 0.21x |
| 2 | XDG/USD | 79.999 | 0.0594996 | +0.36% | 4.29x |
| 3 | PUMP/USD | 76.823 | 0.002801 | +0.94% | 5.49x |
| 4 | SKY/USD | 76.500 | 0.04993 | +1.30% | 0.14x |
| 5 | HYPE/USD | 72.642 | 67.61 | -0.03% | 2.43x |
| 6 | SPACE/USD | 71.993 | 0.006024 | +0.18% | 0.72x |
| 7 | PEPE/USD | 69.947 | 3.616e-06 | +0.64% | 4.21x |
| 8 | DOT/USD | 67.958 | 0.662 | +0.17% | 1.47x |
| 9 | SOL/USD | 67.366 | 72.65 | +0.60% | 1.34x |
| 10 | LTC/USD | 61.090 | 44.05 | +0.32% | 2.70x |
| 11 | ETH/USD | 59.480 | 1665.2 | +0.11% | 10.89x |
| 12 | XRP/USD | 59.090 | 0.94401 | +0.20% | 2.40x |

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

- Persisted scans: 2509; predictions: 22404; observations: 1520438.
- Matured sampled outcomes across 1/6/24/48h: 58585; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 195 (sampled only; not a success-rate estimate).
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

**Writer:** 46538560299 · **Generation:** 2509 · **Legacy run:** 46538560299
**Main quote time:** 2026-11-30T23:42:54.671152+00:00 · **Legacy report time:** 2026-11-30T23:44:01.894659+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0594996 | 96.82 | +0.36% | 4.29x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.002801 | 96.52 | +0.94% | 5.49x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PEPE/USD ⭐ | 3.616e-06 | 88.16 | +0.64% | 4.21x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | NEAR/USD | 3.1216 | 88.03 | +0.67% | 0.21x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 5 | HYPE/USD | 67.61 | 86.84 | -0.03% | 2.43x | STRONG 73/100 | HIGH 61/100 | Watch |
| 6 | LTC/USD | 44.05 | 77.69 | +0.32% | 2.70x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 7 | ETH/USD | 1665.2 | 75.02 | +0.11% | 10.89x | STRONG 83/100 | HIGH 55/100 | Watch |
| 8 | SKY/USD | 0.04993 | 74.35 | +1.30% | 0.14x | MODERATE 62/100 | VERY_HIGH 81/100 | Watch |
| 9 | XRP/USD | 0.94401 | 74.06 | +0.20% | 2.40x | STRONG 82/100 | HIGH 55/100 | Watch |
| 10 | SOL/USD | 72.65 | 73.73 | +0.60% | 1.34x | STRONG 82/100 | HIGH 55/100 | Watch |
| 11 | DOT/USD ⭐ | 0.662 | 73.49 | +0.17% | 1.47x | STRONG 82/100 | HIGH 60/100 | Watch |
| 12 | SPACE/USD | 0.006024 | 70.07 | +0.18% | 0.72x | MODERATE 55/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0595499 | 100.00 | +0.36% | 4.29x | 7603 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.00281 | 97.05 | +0.94% | 5.49x | 4469 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PEPE/USD ⭐ | 3.616e-06 | 91.92 | +0.64% | 4.21x | 5685 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ZEC/USD | 842.19 | 91.87 | +0.58% | 1.56x | 29361 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 5 | QNT/USD | 140.73 | 84.89 | +0.67% | 10.18x | 5931 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 6 | UNI/USD | 4.8372 | 82.73 | +0.53% | 1.11x | 4676 | STRONG 76/100 | HIGH 62/100 | Watch |
| 7 | DOT/USD ⭐ | 0.6629 | 80.71 | +0.17% | 1.47x | 9149 | STRONG 85/100 | HIGH 60/100 | Watch |
| 8 | TRUMP/USD | 0.7489 | 76.90 | +0.78% | 1.34x | 4404 | STRONG 78/100 | HIGH 66/100 | Watch |

**Same-run overlap:** XDG/USD, PUMP/USD, PEPE/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
