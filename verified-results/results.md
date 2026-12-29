# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T23:04:03.809552+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52632434035
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 64cfedd3ac1fd2bfabdda3f47da7ec306619e5ac (atomic ledger/results publication)
**Ledger generation:** 5863 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 870.97 | 95.331 | 96.957 | +6.60% | -0.12% | 0.90x | 6.1 | 2026-12-29T23:03:54.942023+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.1123 | 83.864 | 87.462 | +5.34% | -0.05% | 0.67x | 9.8 | 2026-12-29T23:03:54.942023+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | STRK/USD | 0.05879 | 82.137 | 84.975 | +7.87% | +0.46% | 0.48x | 11.9 | 2026-12-29T23:03:54.942023+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.2985 | 77.072 | 81.022 | +4.18% | +0.33% | 0.44x | 6.5 | 2026-12-29T23:03:54.942023+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | WIF/USD | 0.1205 | 63.968 | 67.906 | +10.15% | +0.67% | 0.27x | 16.6 | 2026-12-29T23:03:54.942023+00:00 | Not calibrated | MODERATE 57/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | PENGU/USD | 0.003277 | 54.578 | 61.579 | +3.34% | -0.03% | 0.32x | 6.1 | 2026-12-29T23:03:54.942023+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | PEARL/USD | 1.3991 | 50.187 | 55.529 | +3.03% | -0.07% | 0.50x | 5.7 | 2026-12-29T23:03:54.942023+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.08873 | 48.411 | 46.705 | +0.26% | +0.33% | 1.01x | 5.6 | 2026-12-29T23:03:54.942023+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XMR/USD | 394.3 | 41.846 | 43.485 | +0.28% | -0.01% | 0.84x | 6.1 | 2026-12-29T23:03:54.942023+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.286041 | 37.417 | 41.330 | +0.62% | +0.06% | 0.58x | 0.7 | 2026-12-29T23:03:54.942023+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | STBL/USD | 0.01334 | 34.151 | 28.461 | +0.30% | -0.13% | 1.64x | 9.0 | 2026-12-29T23:03:54.942023+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.773e-06 | 30.950 | 36.681 | +0.51% | +0.48% | 0.19x | 5.3 | 2026-12-29T23:03:54.942023+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 96.957 | 870.97 | -0.12% | 0.90x |
| 2 | ALGO/USD | 87.462 | 0.1123 | -0.05% | 0.67x |
| 3 | STRK/USD | 84.975 | 0.05879 | +0.46% | 0.48x |
| 4 | NEAR/USD | 81.022 | 2.2985 | +0.33% | 0.44x |
| 5 | WIF/USD | 67.906 | 0.1205 | +0.67% | 0.27x |
| 6 | PENGU/USD | 61.579 | 0.003277 | -0.03% | 0.32x |
| 7 | PEARL/USD | 55.529 | 1.3991 | -0.07% | 0.50x |
| 8 | CC/USD | 46.705 | 0.08873 | +0.33% | 1.01x |
| 9 | XMR/USD | 43.485 | 394.3 | -0.01% | 0.84x |
| 10 | TRX/USD | 41.330 | 0.286041 | +0.06% | 0.58x |
| 11 | PEPE/USD | 36.681 | 3.773e-06 | +0.48% | 0.19x |
| 12 | STBL/USD | 28.461 | 0.01334 | -0.13% | 1.64x |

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

- Persisted scans: 5863; predictions: 56403; observations: 3540712.
- Matured sampled outcomes across 1/6/24/48h: 171825; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1153 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52632434035 · **Generation:** 5863 · **Legacy run:** 52632434035
**Main quote time:** 2026-12-29T23:04:03.809552+00:00 · **Legacy report time:** 2026-12-29T23:04:37.881463+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 870.97 | 95.33 | -0.12% | 0.90x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 2 | ALGO/USD | 0.1123 | 83.86 | -0.05% | 0.67x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 3 | STRK/USD | 0.05879 | 82.14 | +0.46% | 0.48x | MODERATE 66/100 | VERY_HIGH 76/100 | Watch |
| 4 | NEAR/USD | 2.2985 | 77.07 | +0.33% | 0.44x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 5 | WIF/USD | 0.1205 | 63.97 | +0.67% | 0.27x | MODERATE 57/100 | EXTREME 88/100 | Do nothing |
| 6 | PENGU/USD | 0.003277 | 54.58 | -0.03% | 0.32x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | PEARL/USD | 1.3991 | 50.19 | -0.07% | 0.50x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | CC/USD | 0.08873 | 48.41 | +0.33% | 1.01x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 9 | XMR/USD | 394.3 | 41.85 | -0.01% | 0.84x | WEAK 26/100 | HIGH 68/100 | Do nothing |
| 10 | TRX/USD | 0.286041 | 37.42 | +0.06% | 0.58x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 11 | STBL/USD | 0.01334 | 34.15 | -0.13% | 1.64x | WEAK 37/100 | VERY_HIGH 73/100 | Watch |
| 12 | PEPE/USD | 3.773e-06 | 30.95 | +0.48% | 0.19x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |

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
