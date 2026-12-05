# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T18:15:24.255272+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47552016209
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** dad2941386954f51b9b919f8edcb69b77ca28bb4 (atomic ledger/results publication)
**Ledger generation:** 3153 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 2.995e-06 | 87.725 | 93.311 | +7.70% | -0.10% | 0.49x | 13.4 | 2026-12-05T18:15:15.325567+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | XLM/USD | 0.109172 | 84.213 | 90.677 | +5.23% | -0.60% | 0.65x | 1.9 | 2026-12-05T18:15:15.325567+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | HBAR/USD | 0.04613 | 76.372 | 85.300 | +4.79% | -0.80% | 0.51x | 6.5 | 2026-12-05T18:15:15.325567+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.7413 | 74.037 | 80.255 | +7.56% | -0.28% | 0.52x | 2.7 | 2026-12-05T18:15:15.325567+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | CT/USD | 0.1385 | 73.853 | 69.788 | +11.60% | -1.35% | 2.08x | 14.4 | 2026-12-05T18:15:15.325567+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | CC/USD | 0.06663 | 69.227 | 68.109 | +3.22% | +0.17% | 1.03x | 10.5 | 2026-12-05T18:15:15.325567+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 7 | BILL/USD | 0.00338 | 61.825 | 69.006 | +6.29% | -0.53% | 0.55x | 14.8 | 2026-12-05T18:15:15.325567+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | UNI/USD | 3.7688 | 61.334 | 61.775 | +1.35% | -0.65% | 1.28x | 5.3 | 2026-12-05T18:15:15.325567+00:00 | Not calibrated | WEAK 41/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ENA/USD | 0.0889 | 60.410 | 75.856 | +4.59% | -1.77% | 0.34x | 22.5 | 2026-12-05T18:15:15.325567+00:00 | Not calibrated | WEAK 25/100 | EXTREME 92/100 | Do nothing | WATCH |
| 10 | SUI/USD | 0.563 | 59.519 | 64.458 | +1.48% | -0.35% | 0.68x | 1.8 | 2026-12-05T18:15:15.325567+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | USELESS/USD | 0.07384 | 58.903 | 73.416 | +7.89% | -1.70% | 0.40x | 23.1 | 2026-12-05T18:15:15.325567+00:00 | Not calibrated | WEAK 24/100 | EXTREME 92/100 | Do nothing | WATCH |
| 12 | BNB/USD | 432.33 | 52.092 | 57.531 | +0.61% | +0.03% | 0.44x | 3.5 | 2026-12-05T18:15:15.325567+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 93.311 | 2.995e-06 | -0.10% | 0.49x |
| 2 | XLM/USD | 90.677 | 0.109172 | -0.60% | 0.65x |
| 3 | HBAR/USD | 85.300 | 0.04613 | -0.80% | 0.51x |
| 4 | TRUMP/USD | 80.255 | 0.7413 | -0.28% | 0.52x |
| 5 | ENA/USD | 75.856 | 0.0889 | -1.77% | 0.34x |
| 6 | USELESS/USD | 73.416 | 0.07384 | -1.70% | 0.40x |
| 7 | CT/USD | 69.788 | 0.1385 | -1.35% | 2.08x |
| 8 | BILL/USD | 69.006 | 0.00338 | -0.53% | 0.55x |
| 9 | CC/USD | 68.109 | 0.06663 | +0.17% | 1.03x |
| 10 | SUI/USD | 64.458 | 0.563 | -0.35% | 0.68x |
| 11 | UNI/USD | 61.775 | 3.7688 | -0.65% | 1.28x |
| 12 | BNB/USD | 57.531 | 432.33 | +0.03% | 0.44x |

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

- Persisted scans: 3153; predictions: 28801; observations: 1912217.
- Matured sampled outcomes across 1/6/24/48h: 79955; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 425 (sampled only; not a success-rate estimate).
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

**Writer:** 47552016209 · **Generation:** 3153 · **Legacy run:** 47552016209
**Main quote time:** 2026-12-05T18:15:24.255272+00:00 · **Legacy report time:** 2026-12-05T18:15:53.220984+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 2.995e-06 | 87.72 | -0.10% | 0.49x | WEAK 44/100 | VERY_HIGH 82/100 | Watch |
| 2 | XLM/USD | 0.109172 | 84.21 | -0.60% | 0.65x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 3 | HBAR/USD | 0.04613 | 76.37 | -0.80% | 0.51x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 4 | TRUMP/USD | 0.7413 | 74.04 | -0.28% | 0.52x | WEAK 42/100 | VERY_HIGH 81/100 | Watch |
| 5 | CT/USD | 0.1385 | 73.85 | -1.35% | 2.08x | MODERATE 62/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | CC/USD ⭐ | 0.06663 | 69.23 | +0.17% | 1.03x | MODERATE 65/100 | HIGH 68/100 | Watch |
| 7 | BILL/USD | 0.00338 | 61.82 | -0.53% | 0.55x | WEAK 31/100 | EXTREME 87/100 | Do nothing |
| 8 | UNI/USD | 3.7688 | 61.33 | -0.65% | 1.28x | WEAK 41/100 | HIGH 61/100 | Watch |
| 9 | ENA/USD | 0.0889 | 60.41 | -1.77% | 0.34x | WEAK 25/100 | EXTREME 92/100 | Do nothing |
| 10 | SUI/USD | 0.563 | 59.52 | -0.35% | 0.68x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 11 | USELESS/USD | 0.07384 | 58.90 | -1.70% | 0.40x | WEAK 24/100 | EXTREME 92/100 | Do nothing |
| 12 | BNB/USD | 432.33 | 52.09 | +0.03% | 0.44x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.0667 | 75.07 | +0.17% | 1.03x | 11805 | MODERATE 68/100 | HIGH 68/100 | Watch |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
