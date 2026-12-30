# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T23:55:51.179086+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52865175807
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d77c5fd82071ca2fb0c83f3a10c067083a400fe9 (atomic ledger/results publication)
**Ledger generation:** 5995 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04295 | 103.331 | 88.214 | +5.24% | +0.02% | 2.62x | 7.0 | 2026-12-30T23:55:45.027105+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | CC/USD | 0.09731 | 100.346 | 98.972 | +8.63% | +0.29% | 0.99x | 2.1 | 2026-12-30T23:55:45.027105+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ETH/USD | 1593 | 96.353 | 80.134 | +3.70% | +0.24% | 4.79x | 1.5 | 2026-12-30T23:55:45.027105+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | UNI/USD | 4.9045 | 93.767 | 93.522 | +8.67% | +0.21% | 0.92x | 9.0 | 2026-12-30T23:55:45.027105+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 5 | AAVE/USD | 96.47 | 93.219 | 85.980 | +6.50% | +0.18% | 1.64x | 6.2 | 2026-12-30T23:55:45.027105+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.5466 | 91.691 | 97.644 | +11.72% | -0.60% | 0.70x | 4.7 | 2026-12-30T23:55:45.027105+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XBT/USD | 49914.7 | 89.675 | 82.564 | +3.94% | -0.07% | 1.75x | 0.0 | 2026-12-30T23:55:45.027105+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 8 | LIGHTER/USD | 2.398 | 89.069 | 83.714 | +9.05% | +0.25% | 1.41x | 8.3 | 2026-12-30T23:55:45.027105+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ENA/USD | 0.129 | 80.668 | 78.369 | +10.45% | +0.55% | 0.96x | 15.5 | 2026-12-30T23:55:45.027105+00:00 | Not calibrated | MODERATE 65/100 | HIGH 68/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.962e-06 | 79.874 | 74.669 | +5.15% | +0.18% | 1.43x | 2.5 | 2026-12-30T23:55:45.027105+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ALGO/USD | 0.11769 | 79.378 | 74.850 | +3.56% | +0.06% | 1.42x | 10.2 | 2026-12-30T23:55:45.027105+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 12 | PENGU/USD | 0.003543 | 78.637 | 86.795 | +8.12% | -0.28% | 0.33x | 8.5 | 2026-12-30T23:55:45.027105+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 98.972 | 0.09731 | +0.29% | 0.99x |
| 2 | NEAR/USD | 97.644 | 2.5466 | -0.60% | 0.70x |
| 3 | UNI/USD | 93.522 | 4.9045 | +0.21% | 0.92x |
| 4 | NIGHT/USD | 88.214 | 0.04295 | +0.02% | 2.62x |
| 5 | PENGU/USD | 86.795 | 0.003543 | -0.28% | 0.33x |
| 6 | AAVE/USD | 85.980 | 96.47 | +0.18% | 1.64x |
| 7 | LIGHTER/USD | 83.714 | 2.398 | +0.25% | 1.41x |
| 8 | XBT/USD | 82.564 | 49914.7 | -0.07% | 1.75x |
| 9 | ETH/USD | 80.134 | 1593 | +0.24% | 4.79x |
| 10 | ENA/USD | 78.369 | 0.129 | +0.55% | 0.96x |
| 11 | ALGO/USD | 74.850 | 0.11769 | +0.06% | 1.42x |
| 12 | PEPE/USD | 74.669 | 3.962e-06 | +0.18% | 1.43x |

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

- Persisted scans: 5995; predictions: 57966; observations: 3620503.
- Matured sampled outcomes across 1/6/24/48h: 177323; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1179 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52865175807 · **Generation:** 5995 · **Legacy run:** 52865175807
**Main quote time:** 2026-12-30T23:55:51.179086+00:00 · **Legacy report time:** 2026-12-30T23:56:41.364197+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.04295 | 103.33 | +0.02% | 2.62x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | CC/USD | 0.09731 | 100.35 | +0.29% | 0.99x | STRONG 80/100 | HIGH 62/100 | Watch |
| 3 | ETH/USD ⭐ | 1593 | 96.35 | +0.24% | 4.79x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | UNI/USD | 4.9045 | 93.77 | +0.21% | 0.92x | STRONG 77/100 | HIGH 62/100 | Watch |
| 5 | AAVE/USD ⭐ | 96.47 | 93.22 | +0.18% | 1.64x | STRONG 92/100 | HIGH 55/100 | Watch |
| 6 | NEAR/USD | 2.5466 | 91.69 | -0.60% | 0.70x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 7 | XBT/USD | 49914.7 | 89.68 | -0.07% | 1.75x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 8 | LIGHTER/USD ⭐ | 2.398 | 89.07 | +0.25% | 1.41x | STRONG 100/100 | HIGH 55/100 | Watch |
| 9 | ENA/USD | 0.129 | 80.67 | +0.55% | 0.96x | MODERATE 65/100 | HIGH 68/100 | Watch |
| 10 | PEPE/USD ⭐ | 3.962e-06 | 79.87 | +0.18% | 1.43x | STRONG 85/100 | HIGH 55/100 | Watch |
| 11 | ALGO/USD ⭐ | 0.11769 | 79.38 | +0.06% | 1.42x | STRONG 80/100 | HIGH 61/100 | Watch |
| 12 | PENGU/USD | 0.003543 | 78.64 | -0.28% | 0.33x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1599.71 | 100.00 | +0.24% | 4.79x | 42718 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LINK/USD | 7.64896 | 87.03 | +0.34% | 3.36x | 5760 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | ALGO/USD ⭐ | 0.11798 | 84.70 | +0.06% | 1.42x | 12302 | STRONG 82/100 | HIGH 61/100 | Watch |
| 4 | PEPE/USD ⭐ | 3.97e-06 | 83.39 | +0.18% | 1.43x | 2970 | STRONG 87/100 | HIGH 55/100 | Watch |
| 5 | AAVE/USD ⭐ | 96.89 | 82.14 | +0.18% | 1.64x | 5722 | STRONG 86/100 | HIGH 55/100 | Watch |
| 6 | INJ/USD | 5.137 | 81.79 | +0.33% | 2.24x | 2977 | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 7 | LIGHTER/USD ⭐ | 2.401 | 80.11 | +0.25% | 1.41x | 5943 | STRONG 90/100 | HIGH 61/100 | Watch |

**Same-run overlap:** ETH/USD, AAVE/USD, LIGHTER/USD, PEPE/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
