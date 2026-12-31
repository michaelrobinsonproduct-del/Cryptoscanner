# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T07:03:10.125419+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52918659281
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7c0cf211d81afb095fb1df3f298bb9602b7b571e (atomic ledger/results publication)
**Ledger generation:** 6026 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 1040.42 | 106.187 | 98.317 | +6.89% | -1.18% | 2.38x | 3.4 | 2026-12-31T07:03:02.627361+00:00 | Not calibrated | STRONG 80/100 | HIGH 65/100 | Watch | WATCH |
| 2 | DASH/USD | 36.16 | 98.426 | 92.995 | +5.68% | -0.95% | 2.02x | 3.6 | 2026-12-31T07:03:02.627361+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HYPE/USD | 70.01 | 89.746 | 94.909 | +5.80% | +0.00% | 0.48x | 1.4 | 2026-12-31T07:03:02.627361+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | LTC/USD | 41.41 | 86.250 | 74.372 | +3.11% | -0.62% | 3.82x | 4.8 | 2026-12-31T07:03:02.627361+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 5 | CC/USD | 0.10269 | 86.195 | 92.575 | +5.51% | -0.65% | 0.68x | 1.9 | 2026-12-31T07:03:02.627361+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04399 | 80.359 | 69.979 | +2.30% | -0.92% | 4.06x | 2.3 | 2026-12-31T07:03:02.627361+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 7 | LIGHTER/USD | 2.507 | 79.751 | 71.531 | +4.20% | -1.22% | 2.43x | 8.0 | 2026-12-31T07:03:02.627361+00:00 | Not calibrated | STRONG 70/100 | HIGH 65/100 | Do nothing | WATCH |
| 8 | SUI/USD | 0.5694 | 74.232 | 71.766 | +2.52% | -0.37% | 1.43x | 1.8 | 2026-12-31T07:03:02.627361+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ETH/USD | 1640.41 | 71.200 | 75.097 | +2.88% | -0.28% | 0.75x | 0.1 | 2026-12-31T07:03:02.627361+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.6247 | 68.819 | 72.901 | +2.97% | -0.51% | 0.85x | 5.7 | 2026-12-31T07:03:02.627361+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XBT/USD | 50857.2 | 68.216 | 67.739 | +1.82% | -0.38% | 1.24x | 0.0 | 2026-12-31T07:03:02.627361+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 12 | ATOM/USD | 0.9767 | 62.449 | 70.353 | +6.65% | -0.12% | 0.27x | 12.3 | 2026-12-31T07:03:02.627361+00:00 | Not calibrated | WEAK 31/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 98.317 | 1040.42 | -1.18% | 2.38x |
| 2 | HYPE/USD | 94.909 | 70.01 | +0.00% | 0.48x |
| 3 | DASH/USD | 92.995 | 36.16 | -0.95% | 2.02x |
| 4 | CC/USD | 92.575 | 0.10269 | -0.65% | 0.68x |
| 5 | ETH/USD | 75.097 | 1640.41 | -0.28% | 0.75x |
| 6 | LTC/USD | 74.372 | 41.41 | -0.62% | 3.82x |
| 7 | NEAR/USD | 72.901 | 2.6247 | -0.51% | 0.85x |
| 8 | SUI/USD | 71.766 | 0.5694 | -0.37% | 1.43x |
| 9 | LIGHTER/USD | 71.531 | 2.507 | -1.22% | 2.43x |
| 10 | ATOM/USD | 70.353 | 0.9767 | -0.12% | 0.27x |
| 11 | NIGHT/USD | 69.979 | 0.04399 | -0.92% | 4.06x |
| 12 | XBT/USD | 67.739 | 50857.2 | -0.38% | 1.24x |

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

- Persisted scans: 6026; predictions: 58332; observations: 3639271.
- Matured sampled outcomes across 1/6/24/48h: 178989; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1208 (sampled only; not a success-rate estimate).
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

**Writer:** 52918659281 · **Generation:** 6026 · **Legacy run:** 52918659281
**Main quote time:** 2026-12-31T07:03:10.125419+00:00 · **Legacy report time:** 2026-12-31T07:03:50.753701+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 1040.42 | 106.19 | -1.18% | 2.38x | STRONG 80/100 | HIGH 65/100 | Watch |
| 2 | DASH/USD | 36.16 | 98.43 | -0.95% | 2.02x | STRONG 79/100 | HIGH 61/100 | Watch |
| 3 | HYPE/USD | 70.01 | 89.75 | +0.00% | 0.48x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 4 | LTC/USD | 41.41 | 86.25 | -0.62% | 3.82x | STRONG 73/100 | HIGH 61/100 | Watch |
| 5 | CC/USD | 0.10269 | 86.19 | -0.65% | 0.68x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 6 | NIGHT/USD | 0.04399 | 80.36 | -0.92% | 4.06x | STRONG 70/100 | HIGH 61/100 | Watch |
| 7 | LIGHTER/USD | 2.507 | 79.75 | -1.22% | 2.43x | STRONG 70/100 | HIGH 65/100 | Do nothing |
| 8 | SUI/USD | 0.5694 | 74.23 | -0.37% | 1.43x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 9 | ETH/USD | 1640.41 | 71.20 | -0.28% | 0.75x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 10 | NEAR/USD | 2.6247 | 68.82 | -0.51% | 0.85x | WEAK 39/100 | HIGH 68/100 | Watch |
| 11 | XBT/USD | 50857.2 | 68.22 | -0.38% | 1.24x | WEAK 44/100 | HIGH 68/100 | Watch |
| 12 | ATOM/USD | 0.9767 | 62.45 | -0.12% | 0.27x | WEAK 31/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
