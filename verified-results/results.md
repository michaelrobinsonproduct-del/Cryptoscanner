# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T03:29:03.495814+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50436895442
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5a3de93453f0461d92b02919e36e47a1b220c183 (atomic ledger/results publication)
**Ledger generation:** 4643 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03832 | 90.943 | 92.319 | +6.80% | +0.24% | 0.74x | 2.6 | 2026-12-19T03:28:55.211902+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | PEPE/USD | 4.171e-06 | 88.856 | 85.457 | +5.35% | -0.02% | 1.35x | 2.4 | 2026-12-19T03:28:55.211902+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 3 | TAO/USD | 170.112 | 86.108 | 78.074 | +3.59% | +0.08% | 1.76x | 4.0 | 2026-12-19T03:28:55.211902+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.4317 | 86.008 | 75.227 | +3.30% | +0.01% | 2.07x | 5.8 | 2026-12-19T03:28:55.211902+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.002869 | 77.483 | 72.887 | +4.59% | +0.53% | 1.20x | 7.0 | 2026-12-19T03:28:55.211902+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 6 | SUI/USD | 0.6072 | 74.727 | 73.852 | +2.81% | +0.18% | 1.00x | 1.6 | 2026-12-19T03:28:55.211902+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 7 | WLD/USD | 0.2466 | 73.342 | 70.209 | +5.12% | +0.24% | 1.19x | 4.1 | 2026-12-19T03:28:55.211902+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 8 | XBT/USD | 46877 | 71.869 | 73.016 | +2.58% | +0.07% | 0.85x | 0.0 | 2026-12-19T03:28:55.211902+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 9 | SOL/USD | 59.4 | 70.501 | 74.907 | +2.96% | +0.15% | 0.48x | 1.7 | 2026-12-19T03:28:55.211902+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | LTC/USD | 42.6 | 68.086 | 67.564 | +1.96% | -0.05% | 1.08x | 2.3 | 2026-12-19T03:28:55.211902+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 11 | MON/USD | 0.00936 | 67.867 | 69.783 | +3.43% | +0.86% | 0.38x | 10.7 | 2026-12-19T03:28:55.211902+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ETH/USD | 1557.21 | 65.509 | 73.537 | +2.81% | -0.25% | 0.32x | 2.3 | 2026-12-19T03:28:55.211902+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 92.319 | 0.03832 | +0.24% | 0.74x |
| 2 | PEPE/USD | 85.457 | 4.171e-06 | -0.02% | 1.35x |
| 3 | TAO/USD | 78.074 | 170.112 | +0.08% | 1.76x |
| 4 | NEAR/USD | 75.227 | 2.4317 | +0.01% | 2.07x |
| 5 | SOL/USD | 74.907 | 59.4 | +0.15% | 0.48x |
| 6 | SUI/USD | 73.852 | 0.6072 | +0.18% | 1.00x |
| 7 | ETH/USD | 73.537 | 1557.21 | -0.25% | 0.32x |
| 8 | XBT/USD | 73.016 | 46877 | +0.07% | 0.85x |
| 9 | PUMP/USD | 72.887 | 0.002869 | +0.53% | 1.20x |
| 10 | WLD/USD | 70.209 | 0.2466 | +0.24% | 1.19x |
| 11 | MON/USD | 69.783 | 0.00936 | +0.86% | 0.38x |
| 12 | LTC/USD | 67.564 | 42.6 | -0.05% | 1.08x |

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

- Persisted scans: 4643; predictions: 45580; observations: 2805825.
- Matured sampled outcomes across 1/6/24/48h: 135166; gap abstentions: 43306. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50436895442 · **Generation:** 4643 · **Legacy run:** 50436895442
**Main quote time:** 2026-12-19T03:29:03.495814+00:00 · **Legacy report time:** 2026-12-19T03:29:32.438721+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03832 | 90.94 | +0.24% | 0.74x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 2 | PEPE/USD | 4.171e-06 | 88.86 | -0.02% | 1.35x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 3 | TAO/USD ⭐ | 170.112 | 86.11 | +0.08% | 1.76x | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | NEAR/USD | 2.4317 | 86.01 | +0.01% | 2.07x | STRONG 88/100 | HIGH 55/100 | Watch |
| 5 | PUMP/USD ⭐ | 0.002869 | 77.48 | +0.53% | 1.20x | STRONG 84/100 | HIGH 62/100 | Watch |
| 6 | SUI/USD | 0.6072 | 74.73 | +0.18% | 1.00x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 7 | WLD/USD ⭐ | 0.2466 | 73.34 | +0.24% | 1.19x | STRONG 82/100 | HIGH 67/100 | Watch |
| 8 | XBT/USD | 46877 | 71.87 | +0.07% | 0.85x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 9 | SOL/USD | 59.4 | 70.50 | +0.15% | 0.48x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 10 | LTC/USD | 42.6 | 68.09 | -0.05% | 1.08x | WEAK 44/100 | HIGH 68/100 | Watch |
| 11 | MON/USD | 0.00936 | 67.87 | +0.86% | 0.38x | MODERATE 59/100 | VERY_HIGH 76/100 | Watch |
| 12 | ETH/USD | 1557.21 | 65.51 | -0.25% | 0.32x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 170.0981 | 88.02 | +0.08% | 1.76x | 9718 | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.002867 | 80.89 | +0.53% | 1.20x | 5650 | STRONG 80/100 | HIGH 68/100 | Watch |
| 3 | LINK/USD | 8.01586 | 75.68 | +0.06% | 1.29x | 7275 | MODERATE 63/100 | HIGH 55/100 | Watch |
| 4 | WLD/USD ⭐ | 0.2469 | 75.36 | +0.24% | 1.19x | 5939 | STRONG 83/100 | HIGH 67/100 | Watch |

**Same-run overlap:** TAO/USD, PUMP/USD, WLD/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
