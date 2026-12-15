# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T13:19:06.108818+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49548506411
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8948a9d184af4c7dc8f0764e7485678b4d3b2626 (atomic ledger/results publication)
**Ledger generation:** 4248 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 588; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 149.1903 | 86.654 | 75.793 | +3.36% | -0.40% | 2.29x | 5.5 | 2026-12-15T13:18:57.916639+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09931 | 83.070 | 94.281 | +9.13% | -0.54% | 0.15x | 9.1 | 2026-12-15T13:18:57.916639+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | MON/USD | 0.00777 | 73.683 | 79.432 | +6.88% | +0.13% | 0.36x | 12.9 | 2026-12-15T13:18:57.916639+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.3456 | 72.721 | 69.820 | +2.18% | +0.32% | 1.13x | 0.9 | 2026-12-15T13:18:57.916639+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 5 | HYPE/USD | 62.36 | 70.902 | 70.745 | +2.36% | -0.43% | 1.23x | 1.6 | 2026-12-15T13:18:57.916639+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.03585 | 69.088 | 77.353 | +4.18% | -0.64% | 0.49x | 2.8 | 2026-12-15T13:18:57.916639+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | INJ/USD | 4.832 | 67.869 | 72.048 | +4.52% | -0.54% | 0.85x | 4.1 | 2026-12-15T13:18:57.916639+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 8 | QNT/USD | 115.38 | 66.251 | 70.690 | +3.77% | -0.46% | 0.79x | 4.3 | 2026-12-15T13:18:57.916639+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 9 | STRK/USD | 0.04603 | 63.378 | 78.824 | +8.74% | -2.14% | 0.52x | 21.7 | 2026-12-15T13:18:57.916639+00:00 | Not calibrated | WEAK 27/100 | EXTREME 92/100 | Do nothing | WATCH |
| 10 | ADA/USD | 0.121677 | 61.779 | 68.090 | +3.38% | -0.46% | 0.60x | 5.1 | 2026-12-15T13:18:57.916639+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SOL/USD | 56.38 | 61.586 | 60.756 | +0.95% | +0.07% | 1.05x | 1.8 | 2026-12-15T13:18:57.916639+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 12 | ETH/USD | 1402.37 | 61.036 | 64.481 | +1.36% | +0.09% | 0.61x | 0.1 | 2026-12-15T13:18:57.916639+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.281 | 0.09931 | -0.54% | 0.15x |
| 2 | MON/USD | 79.432 | 0.00777 | +0.13% | 0.36x |
| 3 | STRK/USD | 78.824 | 0.04603 | -2.14% | 0.52x |
| 4 | NIGHT/USD | 77.353 | 0.03585 | -0.64% | 0.49x |
| 5 | TAO/USD | 75.793 | 149.1903 | -0.40% | 2.29x |
| 6 | INJ/USD | 72.048 | 4.832 | -0.54% | 0.85x |
| 7 | HYPE/USD | 70.745 | 62.36 | -0.43% | 1.23x |
| 8 | QNT/USD | 70.690 | 115.38 | -0.46% | 0.79x |
| 9 | NEAR/USD | 69.820 | 2.3456 | +0.32% | 1.13x |
| 10 | ADA/USD | 68.090 | 0.121677 | -0.46% | 0.60x |
| 11 | ETH/USD | 64.481 | 1402.37 | +0.09% | 0.61x |
| 12 | SOL/USD | 60.756 | 56.38 | +0.07% | 1.05x |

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

- Persisted scans: 4248; predictions: 40888; observations: 2569368.
- Matured sampled outcomes across 1/6/24/48h: 121661; gap abstentions: 37362. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49548506411 · **Generation:** 4248 · **Legacy run:** 49548506411
**Main quote time:** 2026-12-15T13:19:06.108818+00:00 · **Legacy report time:** 2026-12-15T13:19:29.543401+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 149.1903 | 86.65 | -0.40% | 2.29x | STRONG 73/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD | 0.09931 | 83.07 | -0.54% | 0.15x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 3 | MON/USD | 0.00777 | 73.68 | +0.13% | 0.36x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 4 | NEAR/USD | 2.3456 | 72.72 | +0.32% | 1.13x | STRONG 71/100 | HIGH 62/100 | Watch |
| 5 | HYPE/USD | 62.36 | 70.90 | -0.43% | 1.23x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 6 | NIGHT/USD | 0.03585 | 69.09 | -0.64% | 0.49x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 7 | INJ/USD | 4.832 | 67.87 | -0.54% | 0.85x | WEAK 39/100 | HIGH 68/100 | Watch |
| 8 | QNT/USD | 115.38 | 66.25 | -0.46% | 0.79x | WEAK 38/100 | HIGH 68/100 | Watch |
| 9 | STRK/USD | 0.04603 | 63.38 | -2.14% | 0.52x | WEAK 27/100 | EXTREME 92/100 | Do nothing |
| 10 | ADA/USD | 0.121677 | 61.78 | -0.46% | 0.60x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 11 | SOL/USD | 56.38 | 61.59 | +0.07% | 1.05x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 12 | ETH/USD | 1402.37 | 61.04 | +0.09% | 0.61x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD | 1.5277 | 84.54 | +1.04% | 4.95x | 6963 | STRONG 92/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
