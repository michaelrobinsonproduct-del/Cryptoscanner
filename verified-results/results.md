# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T10:46:14.538949+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51771919857
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 88a9715b15c200a0d6085c65163104918120e9c9 (atomic ledger/results publication)
**Ledger generation:** 5369 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.6032 | 94.390 | 77.222 | +3.41% | +0.43% | 3.37x | 3.3 | 2026-12-25T10:46:08.890887+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.03905 | 93.044 | 87.140 | +7.55% | +0.05% | 1.56x | 7.7 | 2026-12-25T10:46:08.890887+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ETH/USD | 1621.31 | 87.625 | 82.289 | +3.90% | +0.43% | 1.32x | 0.1 | 2026-12-25T10:46:08.890887+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 4 | AAVE/USD | 98.6 | 82.067 | 66.197 | +4.53% | +0.31% | 2.43x | 6.1 | 2026-12-25T10:46:08.890887+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SOL/USD | 62.63 | 76.787 | 70.675 | +2.35% | +0.47% | 1.38x | 1.6 | 2026-12-25T10:46:08.890887+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PEPE/USD | 4.063e-06 | 75.495 | 68.192 | +3.91% | +0.10% | 1.68x | 2.5 | 2026-12-25T10:46:08.890887+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XBT/USD | 50567.9 | 74.521 | 74.701 | +2.82% | +0.09% | 0.93x | 0.0 | 2026-12-25T10:46:08.890887+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 8 | LTC/USD | 42.74 | 70.124 | 55.124 | +0.35% | +0.00% | 2.92x | 4.7 | 2026-12-25T10:46:08.890887+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XRP/USD | 0.83024 | 69.240 | 71.017 | +2.44% | +0.32% | 0.66x | 2.2 | 2026-12-25T10:46:08.890887+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.2851 | 67.364 | 65.633 | +1.80% | +0.35% | 1.00x | 3.9 | 2026-12-25T10:46:08.890887+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XLM/USD | 0.12125 | 65.526 | 59.320 | +1.16% | +0.25% | 1.50x | 0.1 | 2026-12-25T10:46:08.890887+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0512054 | 64.499 | 66.580 | +2.05% | +0.34% | 0.62x | 5.6 | 2026-12-25T10:46:08.890887+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 87.140 | 0.03905 | +0.05% | 1.56x |
| 2 | ETH/USD | 82.289 | 1621.31 | +0.43% | 1.32x |
| 3 | SUI/USD | 77.222 | 0.6032 | +0.43% | 3.37x |
| 4 | XBT/USD | 74.701 | 50567.9 | +0.09% | 0.93x |
| 5 | XRP/USD | 71.017 | 0.83024 | +0.32% | 0.66x |
| 6 | SOL/USD | 70.675 | 62.63 | +0.47% | 1.38x |
| 7 | PEPE/USD | 68.192 | 4.063e-06 | +0.10% | 1.68x |
| 8 | XDG/USD | 66.580 | 0.0512054 | +0.34% | 0.62x |
| 9 | AAVE/USD | 66.197 | 98.6 | +0.31% | 2.43x |
| 10 | NEAR/USD | 65.633 | 2.2851 | +0.35% | 1.00x |
| 11 | XLM/USD | 59.320 | 0.12125 | +0.25% | 1.50x |
| 12 | LTC/USD | 55.124 | 42.74 | +0.00% | 2.92x |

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

- Persisted scans: 5369; predictions: 52126; observations: 3242317.
- Matured sampled outcomes across 1/6/24/48h: 155104; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51771919857 · **Generation:** 5369 · **Legacy run:** 51771919857
**Main quote time:** 2026-12-25T10:46:14.538949+00:00 · **Legacy report time:** 2026-12-25T10:46:36.524761+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.6032 | 94.39 | +0.43% | 3.37x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03905 | 93.04 | +0.05% | 1.56x | STRONG 92/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD ⭐ | 1621.31 | 87.62 | +0.43% | 1.32x | STRONG 99/100 | HIGH 55/100 | Watch |
| 4 | AAVE/USD ⭐ | 98.6 | 82.07 | +0.31% | 2.43x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SOL/USD ⭐ | 62.63 | 76.79 | +0.47% | 1.38x | STRONG 93/100 | HIGH 55/100 | Watch |
| 6 | PEPE/USD ⭐ | 4.063e-06 | 75.49 | +0.10% | 1.68x | STRONG 83/100 | HIGH 55/100 | Watch |
| 7 | XBT/USD | 50567.9 | 74.52 | +0.09% | 0.93x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 8 | LTC/USD | 42.74 | 70.12 | +0.00% | 2.92x | STRONG 80/100 | HIGH 55/100 | Watch |
| 9 | XRP/USD | 0.83024 | 69.24 | +0.32% | 0.66x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 10 | NEAR/USD | 2.2851 | 67.36 | +0.35% | 1.00x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 11 | XLM/USD | 0.12125 | 65.53 | +0.25% | 1.50x | STRONG 78/100 | HIGH 55/100 | Watch |
| 12 | XDG/USD | 0.0512054 | 64.50 | +0.34% | 0.62x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1618.67 | 97.02 | +0.43% | 1.32x | 56378 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | SUI/USD ⭐ | 0.6026 | 94.36 | +0.43% | 3.37x | 8606 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD ⭐ | 0.03901 | 91.86 | +0.05% | 1.56x | 18581 | STRONG 91/100 | HIGH 55/100 | Watch |
| 4 | AAVE/USD ⭐ | 98.91 | 88.11 | +0.31% | 2.43x | 4365 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | PEPE/USD ⭐ | 4.06e-06 | 83.40 | +0.10% | 1.68x | 4021 | STRONG 87/100 | HIGH 55/100 | Watch |
| 6 | UNI/USD | 4.614 | 82.23 | +1.02% | 1.91x | 4719 | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 7 | DGAI/USD | 0.68852 | 79.09 | +0.36% | 1.07x | 43404 | MODERATE 65/100 | VERY_HIGH 74/100 | Watch |
| 8 | SOL/USD ⭐ | 62.57 | 78.78 | +0.47% | 1.38x | 33734 | STRONG 94/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SUI/USD, NIGHT/USD, ETH/USD, AAVE/USD, SOL/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
