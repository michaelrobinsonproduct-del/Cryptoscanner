# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T07:20:54.360409+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52700872431
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1f0e2221ec4a741f42793872856101afa8b6185b (atomic ledger/results publication)
**Ledger generation:** 5911 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06271 | 99.550 | 87.088 | +6.87% | -0.51% | 2.63x | 12.8 | 2026-12-30T07:20:45.881993+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | CC/USD | 0.09719 | 98.001 | 97.163 | +8.50% | -0.47% | 1.32x | 5.2 | 2026-12-30T07:20:45.881993+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 933.8 | 95.185 | 97.965 | +7.97% | -0.01% | 0.73x | 4.1 | 2026-12-30T07:20:45.881993+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04379 | 93.690 | 88.678 | +7.30% | +1.57% | 0.72x | 11.4 | 2026-12-30T07:20:45.881993+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003651 | 90.594 | 87.628 | +11.41% | +0.61% | 0.99x | 11.0 | 2026-12-30T07:20:45.881993+00:00 | Not calibrated | STRONG 70/100 | HIGH 68/100 | Watch | WATCH |
| 6 | DASH/USD | 31.3 | 84.024 | 78.790 | +7.18% | +1.17% | 0.94x | 8.6 | 2026-12-30T07:20:45.881993+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ETH/USD | 1567.07 | 66.178 | 69.039 | +2.01% | -0.00% | 0.71x | 0.1 | 2026-12-30T07:20:45.881993+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XBT/USD | 48507.4 | 61.660 | 62.050 | +1.01% | -0.02% | 0.97x | 0.0 | 2026-12-30T07:20:45.881993+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 9 | UNI/USD | 4.6042 | 54.758 | 62.228 | +2.02% | +0.13% | 0.19x | 5.4 | 2026-12-30T07:20:45.881993+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SOL/USD | 59.91 | 54.078 | 61.366 | +1.03% | -0.03% | 0.29x | 1.7 | 2026-12-30T07:20:45.881993+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | SUI/USD | 0.5538 | 53.376 | 53.885 | +0.98% | +0.13% | 0.89x | 1.8 | 2026-12-30T07:20:45.881993+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XRP/USD | 0.75443 | 51.761 | 59.293 | +0.64% | +0.14% | 0.18x | 0.4 | 2026-12-30T07:20:45.881993+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.965 | 933.8 | -0.01% | 0.73x |
| 2 | CC/USD | 97.163 | 0.09719 | -0.47% | 1.32x |
| 3 | NIGHT/USD | 88.678 | 0.04379 | +1.57% | 0.72x |
| 4 | PENGU/USD | 87.628 | 0.003651 | +0.61% | 0.99x |
| 5 | STRK/USD | 87.088 | 0.06271 | -0.51% | 2.63x |
| 6 | DASH/USD | 78.790 | 31.3 | +1.17% | 0.94x |
| 7 | ETH/USD | 69.039 | 1567.07 | -0.00% | 0.71x |
| 8 | UNI/USD | 62.228 | 4.6042 | +0.13% | 0.19x |
| 9 | XBT/USD | 62.050 | 48507.4 | -0.02% | 0.97x |
| 10 | SOL/USD | 61.366 | 59.91 | -0.03% | 0.29x |
| 11 | XRP/USD | 59.293 | 0.75443 | +0.14% | 0.18x |
| 12 | SUI/USD | 53.885 | 0.5538 | +0.13% | 0.89x |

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

- Persisted scans: 5911; predictions: 56962; observations: 3569721.
- Matured sampled outcomes across 1/6/24/48h: 173602; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1163 (sampled only; not a success-rate estimate).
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

**Writer:** 52700872431 · **Generation:** 5911 · **Legacy run:** 52700872431
**Main quote time:** 2026-12-30T07:20:54.360409+00:00 · **Legacy report time:** 2026-12-30T07:21:36.257304+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.06271 | 99.55 | -0.51% | 2.63x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | CC/USD | 0.09719 | 98.00 | -0.47% | 1.32x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 933.8 | 95.19 | -0.01% | 0.73x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 4 | NIGHT/USD | 0.04379 | 93.69 | +1.57% | 0.72x | STRONG 72/100 | VERY_HIGH 76/100 | Watch |
| 5 | PENGU/USD | 0.003651 | 90.59 | +0.61% | 0.99x | STRONG 70/100 | HIGH 68/100 | Watch |
| 6 | DASH/USD | 31.3 | 84.02 | +1.17% | 0.94x | STRONG 72/100 | HIGH 62/100 | Watch |
| 7 | ETH/USD | 1567.07 | 66.18 | -0.00% | 0.71x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 8 | XBT/USD | 48507.4 | 61.66 | -0.02% | 0.97x | WEAK 36/100 | HIGH 68/100 | Watch |
| 9 | UNI/USD | 4.6042 | 54.76 | +0.13% | 0.19x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | SOL/USD | 59.91 | 54.08 | -0.03% | 0.29x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | SUI/USD | 0.5538 | 53.38 | +0.13% | 0.89x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 12 | XRP/USD | 0.75443 | 51.76 | +0.14% | 0.18x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |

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
