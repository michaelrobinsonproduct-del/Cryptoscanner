# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T01:59:56.602110+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51486616964
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1a388357d875b994f2796f3cb6c2b3ed5edd0b67 (atomic ledger/results publication)
**Ledger generation:** 5221 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.16243 | 55.076 | 38.953 | +0.52% | +0.31% | 2.46x | 6.8 | 2026-12-24T01:59:51.610782+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ETH/USD | 1529.02 | 50.650 | 57.020 | +0.29% | +0.05% | 0.34x | 0.1 | 2026-12-24T01:59:51.610782+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | UNI/USD | 4.3809 | 50.086 | 36.842 | +0.52% | -0.35% | 9.23x | 4.6 | 2026-12-24T01:59:51.610782+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 4 | VVV/USD | 32.504 | 41.651 | 44.932 | +0.32% | -0.09% | 0.72x | 8.3 | 2026-12-24T01:59:51.610782+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | PEARL/USD | 1.4448 | 38.402 | 40.216 | +0.88% | -0.01% | 0.83x | 4.2 | 2026-12-24T01:59:51.610782+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 6 | LINK/USD | 7.75717 | 36.959 | 41.392 | +0.60% | +0.26% | 0.43x | 3.4 | 2026-12-24T01:59:51.610782+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03671 | 36.067 | 44.304 | +0.74% | -0.22% | 0.29x | 2.7 | 2026-12-24T01:59:51.610782+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | PEPE/USD | 3.895e-06 | 32.108 | 39.770 | +0.26% | -0.10% | 0.29x | 5.1 | 2026-12-24T01:59:51.610782+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 57.020 | 1529.02 | +0.05% | 0.34x |
| 2 | VVV/USD | 44.932 | 32.504 | -0.09% | 0.72x |
| 3 | NIGHT/USD | 44.304 | 0.03671 | -0.22% | 0.29x |
| 4 | LINK/USD | 41.392 | 7.75717 | +0.26% | 0.43x |
| 5 | PEARL/USD | 40.216 | 1.4448 | -0.01% | 0.83x |
| 6 | PEPE/USD | 39.770 | 3.895e-06 | -0.10% | 0.29x |
| 7 | ONDO/USD | 38.953 | 0.16243 | +0.31% | 2.46x |
| 8 | UNI/USD | 36.842 | 4.3809 | -0.35% | 9.23x |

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

- Persisted scans: 5221; predictions: 50415; observations: 3153088.
- Matured sampled outcomes across 1/6/24/48h: 148866; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1076 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51486616964 · **Generation:** 5221 · **Legacy run:** 51486616964
**Main quote time:** 2026-12-24T01:59:56.602110+00:00 · **Legacy report time:** 2026-12-24T02:00:44.475340+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.16243 | 55.08 | +0.31% | 2.46x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD | 1529.02 | 50.65 | +0.05% | 0.34x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 3 | UNI/USD | 4.3809 | 50.09 | -0.35% | 9.23x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 4 | VVV/USD | 32.504 | 41.65 | -0.09% | 0.72x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | PEARL/USD | 1.4448 | 38.40 | -0.01% | 0.83x | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing |
| 6 | LINK/USD | 7.75717 | 36.96 | +0.26% | 0.43x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 7 | NIGHT/USD ⭐ | 0.03671 | 36.07 | -0.22% | 0.29x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | PEPE/USD | 3.895e-06 | 32.11 | -0.10% | 0.29x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03682 | 57.99 | +1.55% | 1.74x | 14771 | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 2 | ONDO/USD ⭐ | 0.16243 | 40.30 | +0.07% | 2.66x | 8258 | STRONG 75/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ONDO/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
