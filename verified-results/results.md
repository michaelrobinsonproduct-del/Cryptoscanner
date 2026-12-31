# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T06:15:50.561213+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52913656452
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** eaff919b2d44881b24c2278555f26381a40b039e (atomic ledger/results publication)
**Ledger generation:** 6023 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 70.23 | 96.505 | 97.238 | +6.14% | +0.31% | 0.77x | 1.4 | 2026-12-31T06:15:44.337191+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 2 | CC/USD | 0.10432 | 96.245 | 99.521 | +7.18% | +0.22% | 0.56x | 1.0 | 2026-12-31T06:15:44.337191+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | DASH/USD | 36.747 | 95.125 | 95.218 | +7.40% | +1.01% | 0.48x | 9.6 | 2026-12-31T06:15:44.337191+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ZEC/USD | 1040.76 | 93.155 | 98.510 | +6.92% | -0.44% | 0.68x | 3.0 | 2026-12-31T06:15:44.337191+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | STRK/USD | 0.0816 | 84.419 | 93.873 | +10.88% | -1.05% | 0.58x | 12.3 | 2026-12-31T06:15:44.337191+00:00 | Not calibrated | WEAK 42/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | ETH/USD | 1650.99 | 81.417 | 79.742 | +3.54% | -0.09% | 1.21x | 0.1 | 2026-12-31T06:15:44.337191+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 7 | PENGU/USD | 0.003743 | 79.651 | 80.294 | +5.38% | +0.05% | 0.91x | 5.4 | 2026-12-31T06:15:44.337191+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0483097 | 76.714 | 72.734 | +2.72% | +0.28% | 1.26x | 0.5 | 2026-12-31T06:15:44.337191+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 9 | LTC/USD | 41.43 | 73.849 | 75.930 | +3.16% | -0.10% | 0.84x | 2.4 | 2026-12-31T06:15:44.337191+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XBT/USD | 51237 | 69.912 | 73.062 | +2.58% | -0.16% | 0.77x | 0.0 | 2026-12-31T06:15:44.337191+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 11 | PUMP/USD | 0.003642 | 69.211 | 79.269 | +4.60% | -0.85% | 0.42x | 8.3 | 2026-12-31T06:15:44.337191+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | LIGHTER/USD | 2.523 | 64.945 | 74.300 | +4.86% | -0.36% | 0.24x | 11.9 | 2026-12-31T06:15:44.337191+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 99.521 | 0.10432 | +0.22% | 0.56x |
| 2 | ZEC/USD | 98.510 | 1040.76 | -0.44% | 0.68x |
| 3 | HYPE/USD | 97.238 | 70.23 | +0.31% | 0.77x |
| 4 | DASH/USD | 95.218 | 36.747 | +1.01% | 0.48x |
| 5 | STRK/USD | 93.873 | 0.0816 | -1.05% | 0.58x |
| 6 | PENGU/USD | 80.294 | 0.003743 | +0.05% | 0.91x |
| 7 | ETH/USD | 79.742 | 1650.99 | -0.09% | 1.21x |
| 8 | PUMP/USD | 79.269 | 0.003642 | -0.85% | 0.42x |
| 9 | LTC/USD | 75.930 | 41.43 | -0.10% | 0.84x |
| 10 | LIGHTER/USD | 74.300 | 2.523 | -0.36% | 0.24x |
| 11 | XBT/USD | 73.062 | 51237 | -0.16% | 0.77x |
| 12 | XDG/USD | 72.734 | 0.0483097 | +0.28% | 1.26x |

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

- Persisted scans: 6023; predictions: 58296; observations: 3637453.
- Matured sampled outcomes across 1/6/24/48h: 178815; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1203 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52913656452 · **Generation:** 6023 · **Legacy run:** 52913656452
**Main quote time:** 2026-12-31T06:15:50.561213+00:00 · **Legacy report time:** 2026-12-31T06:16:25.837820+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 70.23 | 96.51 | +0.31% | 0.77x | STRONG 78/100 | HIGH 62/100 | Watch |
| 2 | CC/USD | 0.10432 | 96.24 | +0.22% | 0.56x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 3 | DASH/USD | 36.747 | 95.12 | +1.01% | 0.48x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 4 | ZEC/USD | 1040.76 | 93.15 | -0.44% | 0.68x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 5 | STRK/USD | 0.0816 | 84.42 | -1.05% | 0.58x | WEAK 42/100 | EXTREME 86/100 | Do nothing |
| 6 | ETH/USD | 1650.99 | 81.42 | -0.09% | 1.21x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 7 | PENGU/USD | 0.003743 | 79.65 | +0.05% | 0.91x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 8 | XDG/USD ⭐ | 0.0483097 | 76.71 | +0.28% | 1.26x | STRONG 83/100 | HIGH 55/100 | Watch |
| 9 | LTC/USD | 41.43 | 73.85 | -0.10% | 0.84x | WEAK 42/100 | HIGH 68/100 | Watch |
| 10 | XBT/USD | 51237 | 69.91 | -0.16% | 0.77x | WEAK 40/100 | HIGH 68/100 | Watch |
| 11 | PUMP/USD | 0.003642 | 69.21 | -0.85% | 0.42x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 12 | LIGHTER/USD | 2.523 | 64.94 | -0.36% | 0.24x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BCH/USD | 191.63 | 83.54 | +0.25% | 7.95x | 3030 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0482445 | 83.39 | +0.28% | 1.26x | 6943 | STRONG 87/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
