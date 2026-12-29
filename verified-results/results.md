# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T16:44:07.130777+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52565975015
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e1a53d4bf43e9e2f4bd74e4497d5d2a9f64f1a8e (atomic ledger/results publication)
**Ledger generation:** 5826 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 872.64 | 109.779 | 97.307 | +6.81% | -0.51% | 2.53x | 5.4 | 2026-12-29T16:43:59.086517+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CC/USD | 0.09518 | 86.804 | 87.510 | +7.55% | -1.13% | 1.49x | 6.3 | 2026-12-29T16:43:59.086517+00:00 | Not calibrated | MODERATE 63/100 | HIGH 65/100 | Watch | WATCH |
| 3 | STRK/USD | 0.0595 | 84.097 | 78.556 | +9.17% | -1.60% | 2.35x | 21.8 | 2026-12-29T16:43:59.086517+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 4 | NEAR/USD | 2.2615 | 84.096 | 69.229 | +2.51% | -0.03% | 6.74x | 6.6 | 2026-12-29T16:43:59.086517+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.1109 | 77.152 | 72.493 | +4.02% | +1.06% | 0.93x | 8.1 | 2026-12-29T16:43:59.086517+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 6 | PENGU/USD | 0.003379 | 69.771 | 78.045 | +6.56% | -0.93% | 0.64x | 11.8 | 2026-12-29T16:43:59.086517+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | LTC/USD | 39.98 | 68.630 | 55.128 | +0.40% | -0.30% | 4.17x | 5.0 | 2026-12-29T16:43:59.086517+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ZEREBRO/USD | 0.02251 | 68.097 | 67.021 | +7.75% | +0.58% | 0.82x | 17.8 | 2026-12-29T16:43:59.086517+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.3725 | 59.474 | 40.579 | +1.07% | +0.78% | 2.98x | 5.8 | 2026-12-29T16:43:59.086517+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Watch | WATCH |
| 10 | CAP/USD | 0.104818 | 57.537 | 65.379 | +5.04% | -0.19% | 0.31x | 6.0 | 2026-12-29T16:43:59.086517+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | FIL/USD | 0.4366 | 54.989 | 56.704 | +4.25% | -0.34% | 1.00x | 9.2 | 2026-12-29T16:43:59.086517+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 12 | XMR/USD | 397.88 | 48.877 | 53.546 | +1.19% | -0.21% | 0.64x | 3.3 | 2026-12-29T16:43:59.086517+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.307 | 872.64 | -0.51% | 2.53x |
| 2 | CC/USD | 87.510 | 0.09518 | -1.13% | 1.49x |
| 3 | STRK/USD | 78.556 | 0.0595 | -1.60% | 2.35x |
| 4 | PENGU/USD | 78.045 | 0.003379 | -0.93% | 0.64x |
| 5 | ALGO/USD | 72.493 | 0.1109 | +1.06% | 0.93x |
| 6 | NEAR/USD | 69.229 | 2.2615 | -0.03% | 6.74x |
| 7 | ZEREBRO/USD | 67.021 | 0.02251 | +0.58% | 0.82x |
| 8 | CAP/USD | 65.379 | 0.104818 | -0.19% | 0.31x |
| 9 | FIL/USD | 56.704 | 0.4366 | -0.34% | 1.00x |
| 10 | LTC/USD | 55.128 | 39.98 | -0.30% | 4.17x |
| 11 | XMR/USD | 53.546 | 397.88 | -0.21% | 0.64x |
| 12 | PEARL/USD | 40.579 | 1.3725 | +0.78% | 2.98x |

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

- Persisted scans: 5826; predictions: 55983; observations: 3518340.
- Matured sampled outcomes across 1/6/24/48h: 170441; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52565975015 · **Generation:** 5826 · **Legacy run:** 52565975015
**Main quote time:** 2026-12-29T16:44:07.130777+00:00 · **Legacy report time:** 2026-12-29T16:44:39.045635+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 872.64 | 109.78 | -0.51% | 2.53x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | CC/USD | 0.09518 | 86.80 | -1.13% | 1.49x | MODERATE 63/100 | HIGH 65/100 | Watch |
| 3 | STRK/USD | 0.0595 | 84.10 | -1.60% | 2.35x | MODERATE 62/100 | VERY_HIGH 77/100 | Do nothing |
| 4 | NEAR/USD | 2.2615 | 84.10 | -0.03% | 6.74x | STRONG 72/100 | HIGH 61/100 | Watch |
| 5 | ALGO/USD | 0.1109 | 77.15 | +1.06% | 0.93x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 6 | PENGU/USD | 0.003379 | 69.77 | -0.93% | 0.64x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |
| 7 | LTC/USD | 39.98 | 68.63 | -0.30% | 4.17x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 8 | ZEREBRO/USD | 0.02251 | 68.10 | +0.58% | 0.82x | MODERATE 59/100 | VERY_HIGH 80/100 | Watch |
| 9 | PEARL/USD | 1.3725 | 59.47 | +0.78% | 2.98x | STRONG 85/100 | HIGH 60/100 | Watch |
| 10 | CAP/USD | 0.104818 | 57.54 | -0.19% | 0.31x | WEAK 34/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | FIL/USD | 0.4366 | 54.99 | -0.34% | 1.00x | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing |
| 12 | XMR/USD | 397.88 | 48.88 | -0.21% | 0.64x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD | 0.00038364 | 69.80 | +0.14% | 10.80x | 5791 | STRONG 70/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
