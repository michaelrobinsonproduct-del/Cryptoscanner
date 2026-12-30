# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T15:11:58.290852+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52776404314
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 18fbf99826062b4a5902e6a11d1aa5c61ce8d01a (atomic ledger/results publication)
**Ledger generation:** 5955 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LIGHTER/USD | 2.314 | 102.713 | 77.093 | +5.23% | +2.12% | 4.42x | 8.6 | 2026-12-30T15:11:50.337557+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.09528 | 95.094 | 98.249 | +6.36% | -1.32% | 1.35x | 1.0 | 2026-12-30T15:11:50.337557+00:00 | Not calibrated | MODERATE 68/100 | HIGH 65/100 | Do nothing | WATCH |
| 3 | PENGU/USD | 0.003528 | 94.126 | 90.397 | +7.66% | -0.62% | 1.68x | 8.5 | 2026-12-30T15:11:50.337557+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.11942 | 92.199 | 85.990 | +5.09% | -0.71% | 1.98x | 9.2 | 2026-12-30T15:11:50.337557+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.4629 | 91.612 | 96.550 | +8.05% | -0.56% | 0.79x | 6.9 | 2026-12-30T15:11:50.337557+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 6 | UNI/USD | 4.8049 | 89.084 | 94.619 | +6.47% | -0.06% | 0.48x | 6.9 | 2026-12-30T15:11:50.337557+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ZEC/USD | 965.26 | 88.555 | 97.460 | +11.61% | -0.15% | 0.18x | 5.1 | 2026-12-30T15:11:50.337557+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | OP/USD | 0.06588 | 76.943 | 74.510 | +7.72% | +0.23% | 1.13x | 6.1 | 2026-12-30T15:11:50.337557+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.04272 | 75.773 | 83.076 | +4.68% | -0.35% | 0.45x | 9.4 | 2026-12-30T15:11:50.337557+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | ENA/USD | 0.1251 | 71.959 | 79.809 | +7.11% | -0.24% | 0.33x | 8.0 | 2026-12-30T15:11:50.337557+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | ETH/USD | 1587.41 | 70.452 | 77.993 | +3.33% | -0.10% | 0.30x | 0.7 | 2026-12-30T15:11:50.337557+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | WLD/USD | 0.2544 | 68.237 | 75.406 | +6.04% | -0.27% | 0.42x | 7.9 | 2026-12-30T15:11:50.337557+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 98.249 | 0.09528 | -1.32% | 1.35x |
| 2 | ZEC/USD | 97.460 | 965.26 | -0.15% | 0.18x |
| 3 | NEAR/USD | 96.550 | 2.4629 | -0.56% | 0.79x |
| 4 | UNI/USD | 94.619 | 4.8049 | -0.06% | 0.48x |
| 5 | PENGU/USD | 90.397 | 0.003528 | -0.62% | 1.68x |
| 6 | ALGO/USD | 85.990 | 0.11942 | -0.71% | 1.98x |
| 7 | NIGHT/USD | 83.076 | 0.04272 | -0.35% | 0.45x |
| 8 | ENA/USD | 79.809 | 0.1251 | -0.24% | 0.33x |
| 9 | ETH/USD | 77.993 | 1587.41 | -0.10% | 0.30x |
| 10 | LIGHTER/USD | 77.093 | 2.314 | +2.12% | 4.42x |
| 11 | WLD/USD | 75.406 | 0.2544 | -0.27% | 0.42x |
| 12 | OP/USD | 74.510 | 0.06588 | +0.23% | 1.13x |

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

- Persisted scans: 5955; predictions: 57490; observations: 3596308.
- Matured sampled outcomes across 1/6/24/48h: 175308; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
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

**Writer:** 52776404314 · **Generation:** 5955 · **Legacy run:** 52776404314
**Main quote time:** 2026-12-30T15:11:58.290852+00:00 · **Legacy report time:** 2026-12-30T15:12:32.430253+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LIGHTER/USD ⭐ | 2.314 | 102.71 | +2.12% | 4.42x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD | 0.09528 | 95.09 | -1.32% | 1.35x | MODERATE 68/100 | HIGH 65/100 | Do nothing |
| 3 | PENGU/USD | 0.003528 | 94.13 | -0.62% | 1.68x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | ALGO/USD | 0.11942 | 92.20 | -0.71% | 1.98x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | NEAR/USD | 2.4629 | 91.61 | -0.56% | 0.79x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 6 | UNI/USD | 4.8049 | 89.08 | -0.06% | 0.48x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 7 | ZEC/USD | 965.26 | 88.56 | -0.15% | 0.18x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 8 | OP/USD | 0.06588 | 76.94 | +0.23% | 1.13x | STRONG 73/100 | HIGH 67/100 | Watch |
| 9 | NIGHT/USD | 0.04272 | 75.77 | -0.35% | 0.45x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 10 | ENA/USD | 0.1251 | 71.96 | -0.24% | 0.33x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 11 | ETH/USD | 1587.41 | 70.45 | -0.10% | 0.30x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 12 | WLD/USD | 0.2544 | 68.24 | -0.27% | 0.42x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LIGHTER/USD ⭐ | 2.316 | 93.27 | +2.12% | 4.42x | 7396 | STRONG 100/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** LIGHTER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
