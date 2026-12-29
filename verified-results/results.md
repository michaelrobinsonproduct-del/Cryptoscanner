# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T13:03:39.339364+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52525789726
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c21e4d7f9502500fc7f80d697ac49f925fe4ded1 (atomic ledger/results publication)
**Ledger generation:** 5805 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 38.815 | 107.435 | 86.376 | +5.72% | +1.21% | 3.16x | 17.3 | 2026-12-29T13:03:33.536066+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.09414 | 88.841 | 88.974 | +6.37% | -1.05% | 1.51x | 3.2 | 2026-12-29T13:03:33.536066+00:00 | Not calibrated | MODERATE 64/100 | HIGH 65/100 | Watch | WATCH |
| 3 | ANTS/USD | 0.4887 | 79.535 | 72.000 | +7.74% | -0.33% | 1.92x | 8.2 | 2026-12-29T13:03:33.536066+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | AKE/USD | 0.00040136 | 70.521 | 64.214 | +7.95% | +1.31% | 0.97x | 25.6 | 2026-12-29T13:03:33.536066+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003426 | 65.125 | 75.765 | +8.04% | -2.90% | 1.39x | 8.8 | 2026-12-29T13:03:33.536066+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 6 | ALGO/USD | 0.10745 | 58.248 | 45.283 | +0.79% | -0.41% | 3.76x | 9.3 | 2026-12-29T13:03:33.536066+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.2371 | 55.361 | 62.118 | +1.40% | +0.10% | 0.28x | 5.4 | 2026-12-29T13:03:33.536066+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.774e-06 | 51.228 | 36.228 | +0.53% | +0.00% | 2.63x | 8.0 | 2026-12-29T13:03:33.536066+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 9 | TRX/USD | 0.285766 | 41.104 | 40.561 | +0.52% | -0.07% | 1.09x | 1.9 | 2026-12-29T13:03:33.536066+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | ZAMA/USD | 0.02945 | 36.933 | 41.831 | +1.76% | -0.03% | 0.53x | 3.4 | 2026-12-29T13:03:33.536066+00:00 | Not calibrated | WEAK 23/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 88.974 | 0.09414 | -1.05% | 1.51x |
| 2 | VVV/USD | 86.376 | 38.815 | +1.21% | 3.16x |
| 3 | PENGU/USD | 75.765 | 0.003426 | -2.90% | 1.39x |
| 4 | ANTS/USD | 72.000 | 0.4887 | -0.33% | 1.92x |
| 5 | AKE/USD | 64.214 | 0.00040136 | +1.31% | 0.97x |
| 6 | NEAR/USD | 62.118 | 2.2371 | +0.10% | 0.28x |
| 7 | ALGO/USD | 45.283 | 0.10745 | -0.41% | 3.76x |
| 8 | ZAMA/USD | 41.831 | 0.02945 | -0.03% | 0.53x |
| 9 | TRX/USD | 40.561 | 0.285766 | -0.07% | 1.09x |
| 10 | PEPE/USD | 36.228 | 3.774e-06 | +0.00% | 2.63x |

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

- Persisted scans: 5805; predictions: 55742; observations: 3505643.
- Matured sampled outcomes across 1/6/24/48h: 169662; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52525789726 · **Generation:** 5805 · **Legacy run:** 52525789726
**Main quote time:** 2026-12-29T13:03:39.339364+00:00 · **Legacy report time:** 2026-12-29T13:04:10.178871+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 38.815 | 107.44 | +1.21% | 3.16x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | CC/USD | 0.09414 | 88.84 | -1.05% | 1.51x | MODERATE 64/100 | HIGH 65/100 | Watch |
| 3 | ANTS/USD | 0.4887 | 79.53 | -0.33% | 1.92x | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |
| 4 | AKE/USD | 0.00040136 | 70.52 | +1.31% | 0.97x | MODERATE 55/100 | VERY_HIGH 79/100 | Watch |
| 5 | PENGU/USD | 0.003426 | 65.12 | -2.90% | 1.39x | MODERATE 53/100 | VERY_HIGH 70/100 | Do nothing |
| 6 | ALGO/USD | 0.10745 | 58.25 | -0.41% | 3.76x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 7 | NEAR/USD | 2.2371 | 55.36 | +0.10% | 0.28x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 8 | PEPE/USD | 3.774e-06 | 51.23 | +0.00% | 2.63x | STRONG 71/100 | HIGH 60/100 | Watch |
| 9 | TRX/USD | 0.285766 | 41.10 | -0.07% | 1.09x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 10 | ZAMA/USD | 0.02945 | 36.93 | -0.03% | 0.53x | WEAK 23/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 38.815 | 96.64 | +1.21% | 3.16x | 18079 | STRONG 100/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
