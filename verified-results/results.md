# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T20:42:20.591006+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50382994458
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3573351dc7609ab33c52eaf9d9cce9ba88285afa (atomic ledger/results publication)
**Ledger generation:** 4616 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 27.717 | 98.016 | 90.454 | +6.25% | +0.99% | 1.26x | 16.6 | 2026-12-18T20:42:13.843412+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10671 | 94.924 | 82.209 | +4.56% | +0.07% | 2.24x | 9.4 | 2026-12-18T20:42:13.843412+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 3 | HYPE/USD | 65.41 | 87.679 | 86.710 | +4.64% | +0.26% | 0.97x | 1.5 | 2026-12-18T20:42:13.843412+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.3366 | 85.679 | 86.816 | +4.79% | +0.13% | 0.82x | 3.4 | 2026-12-18T20:42:13.843412+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 5 | MON/USD | 0.00874 | 82.316 | 89.070 | +9.66% | +0.00% | 0.32x | 11.4 | 2026-12-18T20:42:13.843412+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.002741 | 81.529 | 81.432 | +8.77% | +0.11% | 0.95x | 7.3 | 2026-12-18T20:42:13.843412+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ETH/USD | 1495.38 | 80.304 | 84.202 | +4.18% | +0.00% | 0.61x | 0.1 | 2026-12-18T20:42:13.843412+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | UNI/USD | 4.2541 | 80.225 | 80.642 | +7.06% | +0.09% | 0.91x | 7.5 | 2026-12-18T20:42:13.843412+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0474839 | 79.465 | 79.791 | +4.07% | +0.20% | 0.87x | 0.8 | 2026-12-18T20:42:13.843412+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 10 | LINK/USD | 7.73958 | 77.742 | 80.208 | +3.90% | +0.14% | 0.68x | 2.3 | 2026-12-18T20:42:13.843412+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5833 | 77.700 | 85.882 | +4.53% | +0.03% | 0.16x | 1.7 | 2026-12-18T20:42:13.843412+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | QNT/USD | 121.41 | 71.253 | 72.245 | +5.23% | -0.44% | 1.12x | 4.9 | 2026-12-18T20:42:13.843412+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 90.454 | 27.717 | +0.99% | 1.26x |
| 2 | MON/USD | 89.070 | 0.00874 | +0.00% | 0.32x |
| 3 | NEAR/USD | 86.816 | 2.3366 | +0.13% | 0.82x |
| 4 | HYPE/USD | 86.710 | 65.41 | +0.26% | 0.97x |
| 5 | SUI/USD | 85.882 | 0.5833 | +0.03% | 0.16x |
| 6 | ETH/USD | 84.202 | 1495.38 | +0.00% | 0.61x |
| 7 | ALGO/USD | 82.209 | 0.10671 | +0.07% | 2.24x |
| 8 | PUMP/USD | 81.432 | 0.002741 | +0.11% | 0.95x |
| 9 | UNI/USD | 80.642 | 4.2541 | +0.09% | 0.91x |
| 10 | LINK/USD | 80.208 | 7.73958 | +0.14% | 0.68x |
| 11 | XDG/USD | 79.791 | 0.0474839 | +0.20% | 0.87x |
| 12 | QNT/USD | 72.245 | 121.41 | -0.44% | 1.12x |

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

- Persisted scans: 4616; predictions: 45256; observations: 2789571.
- Matured sampled outcomes across 1/6/24/48h: 134866; gap abstentions: 42278. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50382994458 · **Generation:** 4616 · **Legacy run:** 50382994458
**Main quote time:** 2026-12-18T20:42:20.591006+00:00 · **Legacy report time:** 2026-12-18T20:42:58.697634+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 27.717 | 98.02 | +0.99% | 1.26x | STRONG 89/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.10671 | 94.92 | +0.07% | 2.24x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | HYPE/USD | 65.41 | 87.68 | +0.26% | 0.97x | STRONG 74/100 | HIGH 62/100 | Watch |
| 4 | NEAR/USD | 2.3366 | 85.68 | +0.13% | 0.82x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 5 | MON/USD | 0.00874 | 82.32 | +0.00% | 0.32x | MODERATE 56/100 | VERY_HIGH 76/100 | Watch |
| 6 | PUMP/USD | 0.002741 | 81.53 | +0.11% | 0.95x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 7 | ETH/USD | 1495.38 | 80.30 | +0.00% | 0.61x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 8 | UNI/USD | 4.2541 | 80.22 | +0.09% | 0.91x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 9 | XDG/USD | 0.0474839 | 79.47 | +0.20% | 0.87x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 10 | LINK/USD | 7.73958 | 77.74 | +0.14% | 0.68x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 11 | SUI/USD | 0.5833 | 77.70 | +0.03% | 0.16x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 12 | QNT/USD | 121.41 | 71.25 | -0.44% | 1.12x | MODERATE 46/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.1062 | 90.15 | +0.07% | 2.24x | 10505 | STRONG 95/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD ⭐ | 27.717 | 89.02 | +0.99% | 1.26x | 10375 | STRONG 90/100 | HIGH 55/100 | Watch |
| 3 | WLD/USD | 0.2343 | 75.31 | +0.52% | 1.04x | 5513 | MODERATE 68/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** VVV/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
