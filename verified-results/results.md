# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T22:37:14.332934+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50173287330
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a0fd4250aaee339854fd640b106ef40a2b26ea7c (atomic ledger/results publication)
**Ledger generation:** 4531 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1475.52 | 113.178 | 99.966 | +8.59% | -0.36% | 2.66x | 0.1 | 2026-12-17T22:37:07.128641+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SUI/USD | 0.5703 | 109.343 | 99.123 | +8.24% | -0.96% | 17.47x | 1.8 | 2026-12-17T22:37:07.128641+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SOL/USD | 57.27 | 108.066 | 94.459 | +5.76% | -0.28% | 5.18x | 1.7 | 2026-12-17T22:37:07.128641+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ADA/USD | 0.12884 | 107.003 | 97.131 | +6.96% | -0.70% | 2.34x | 5.7 | 2026-12-17T22:37:07.128641+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XRP/USD | 0.77251 | 104.853 | 92.809 | +5.43% | -0.59% | 2.68x | 0.4 | 2026-12-17T22:37:07.128641+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 6 | LINK/USD | 7.59847 | 103.041 | 97.868 | +9.24% | -0.52% | 1.78x | 4.3 | 2026-12-17T22:37:07.128641+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XLM/USD | 0.121045 | 97.518 | 97.066 | +6.72% | -0.75% | 1.42x | 5.9 | 2026-12-17T22:37:07.128641+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 8 | TAO/USD | 162.4017 | 96.696 | 96.660 | +7.40% | -0.61% | 1.31x | 6.7 | 2026-12-17T22:37:07.128641+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.828e-06 | 93.061 | 87.555 | +5.37% | -1.31% | 2.21x | 2.6 | 2026-12-17T22:37:07.128641+00:00 | Not calibrated | STRONG 77/100 | HIGH 65/100 | Do nothing | WATCH |
| 10 | XMR/USD | 368.17 | 90.310 | 95.376 | +7.15% | -0.44% | 0.71x | 9.2 | 2026-12-17T22:37:07.128641+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XBT/USD | 45685.8 | 89.485 | 82.124 | +3.88% | -0.20% | 1.84x | 0.0 | 2026-12-17T22:37:07.128641+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.03548 | 87.252 | 93.669 | +9.14% | -0.84% | 0.78x | 2.8 | 2026-12-17T22:37:07.128641+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.966 | 1475.52 | -0.36% | 2.66x |
| 2 | SUI/USD | 99.123 | 0.5703 | -0.96% | 17.47x |
| 3 | LINK/USD | 97.868 | 7.59847 | -0.52% | 1.78x |
| 4 | ADA/USD | 97.131 | 0.12884 | -0.70% | 2.34x |
| 5 | XLM/USD | 97.066 | 0.121045 | -0.75% | 1.42x |
| 6 | TAO/USD | 96.660 | 162.4017 | -0.61% | 1.31x |
| 7 | XMR/USD | 95.376 | 368.17 | -0.44% | 0.71x |
| 8 | SOL/USD | 94.459 | 57.27 | -0.28% | 5.18x |
| 9 | NIGHT/USD | 93.669 | 0.03548 | -0.84% | 0.78x |
| 10 | XRP/USD | 92.809 | 0.77251 | -0.59% | 2.68x |
| 11 | PEPE/USD | 87.555 | 3.828e-06 | -1.31% | 2.21x |
| 12 | XBT/USD | 82.124 | 45685.8 | -0.20% | 1.84x |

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

- Persisted scans: 4531; predictions: 44244; observations: 2738568.
- Matured sampled outcomes across 1/6/24/48h: 131550; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 987 (sampled only; not a success-rate estimate).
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

**Writer:** 50173287330 · **Generation:** 4531 · **Legacy run:** 50173287330
**Main quote time:** 2026-12-17T22:37:14.332934+00:00 · **Legacy report time:** 2026-12-17T22:37:46.976926+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1475.52 | 113.18 | -0.36% | 2.66x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | SUI/USD | 0.5703 | 109.34 | -0.96% | 17.47x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | SOL/USD | 57.27 | 108.07 | -0.28% | 5.18x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | ADA/USD | 0.12884 | 107.00 | -0.70% | 2.34x | STRONG 80/100 | HIGH 61/100 | Watch |
| 5 | XRP/USD | 0.77251 | 104.85 | -0.59% | 2.68x | STRONG 80/100 | HIGH 61/100 | Watch |
| 6 | LINK/USD | 7.59847 | 103.04 | -0.52% | 1.78x | STRONG 70/100 | HIGH 61/100 | Watch |
| 7 | XLM/USD | 0.121045 | 97.52 | -0.75% | 1.42x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 8 | TAO/USD | 162.4017 | 96.70 | -0.61% | 1.31x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 9 | PEPE/USD | 3.828e-06 | 93.06 | -1.31% | 2.21x | STRONG 77/100 | HIGH 65/100 | Do nothing |
| 10 | XMR/USD | 368.17 | 90.31 | -0.44% | 0.71x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 11 | XBT/USD | 45685.8 | 89.48 | -0.20% | 1.84x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 12 | NIGHT/USD | 0.03548 | 87.25 | -0.84% | 0.78x | MODERATE 49/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 41.86 | 97.36 | +0.29% | 1.40x | 19348 | STRONG 94/100 | HIGH 55/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
