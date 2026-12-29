# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T19:26:06.297891+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52595047869
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 05e848842b72cbfa6870dedb90cd1ef26577fbaf (atomic ledger/results publication)
**Ledger generation:** 5842 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11375 | 96.147 | 95.600 | +6.70% | +0.61% | 0.75x | 8.8 | 2026-12-29T19:25:58.062057+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | STRK/USD | 0.05956 | 77.213 | 83.809 | +9.28% | -1.41% | 1.04x | 13.4 | 2026-12-29T19:25:58.062057+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 3 | GENIUS/USD | 0.2079 | 70.026 | 68.677 | +9.83% | +1.07% | 0.60x | 14.5 | 2026-12-29T19:25:58.062057+00:00 | Not calibrated | MODERATE 60/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | ZEC/USD | 843.79 | 68.292 | 75.854 | +3.28% | -1.21% | 0.85x | 4.1 | 2026-12-29T19:25:58.062057+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 5 | ZRX/USD | 0.06622 | 66.208 | 61.824 | +9.18% | -0.71% | 1.79x | 31.8 | 2026-12-29T19:25:58.062057+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.2537 | 65.044 | 66.519 | +2.15% | -0.78% | 1.24x | 7.1 | 2026-12-29T19:25:58.062057+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 7 | CC/USD | 0.08999 | 54.529 | 56.904 | +1.68% | -0.51% | 1.02x | 1.1 | 2026-12-29T19:25:58.062057+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.3951 | 51.294 | 53.573 | +2.73% | +0.17% | 0.69x | 3.6 | 2026-12-29T19:25:58.062057+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | FIGHT/USD | 0.02087 | 51.158 | 60.043 | +8.58% | -0.62% | 0.42x | 38.4 | 2026-12-29T19:25:58.062057+00:00 | Not calibrated | WEAK 16/100 | EXTREME 93/100 | Do nothing | WATCH |
| 10 | PENGU/USD | 0.00319 | 41.256 | 39.501 | +0.60% | -0.81% | 1.58x | 9.4 | 2026-12-29T19:25:58.062057+00:00 | Not calibrated | WEAK 41/100 | HIGH 61/100 | Watch | WATCH |
| 11 | TRX/USD | 0.286259 | 36.188 | 41.707 | +0.69% | -0.09% | 0.49x | 0.7 | 2026-12-29T19:25:58.062057+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | DEEP/USD | 0.009679 | 34.206 | 40.946 | +1.53% | -0.11% | 0.38x | 1.0 | 2026-12-29T19:25:58.062057+00:00 | Not calibrated | WEAK 22/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.600 | 0.11375 | +0.61% | 0.75x |
| 2 | STRK/USD | 83.809 | 0.05956 | -1.41% | 1.04x |
| 3 | ZEC/USD | 75.854 | 843.79 | -1.21% | 0.85x |
| 4 | GENIUS/USD | 68.677 | 0.2079 | +1.07% | 0.60x |
| 5 | NEAR/USD | 66.519 | 2.2537 | -0.78% | 1.24x |
| 6 | ZRX/USD | 61.824 | 0.06622 | -0.71% | 1.79x |
| 7 | FIGHT/USD | 60.043 | 0.02087 | -0.62% | 0.42x |
| 8 | CC/USD | 56.904 | 0.08999 | -0.51% | 1.02x |
| 9 | PEARL/USD | 53.573 | 1.3951 | +0.17% | 0.69x |
| 10 | TRX/USD | 41.707 | 0.286259 | -0.09% | 0.49x |
| 11 | DEEP/USD | 40.946 | 0.009679 | -0.11% | 0.38x |
| 12 | PENGU/USD | 39.501 | 0.00319 | -0.81% | 1.58x |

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

- Persisted scans: 5842; predictions: 56171; observations: 3528017.
- Matured sampled outcomes across 1/6/24/48h: 171022; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1148 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52595047869 · **Generation:** 5842 · **Legacy run:** 52595047869
**Main quote time:** 2026-12-29T19:26:06.297891+00:00 · **Legacy report time:** 2026-12-29T19:26:48.296327+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.11375 | 96.15 | +0.61% | 0.75x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 2 | STRK/USD | 0.05956 | 77.21 | -1.41% | 1.04x | WEAK 44/100 | VERY_HIGH 78/100 | Do nothing |
| 3 | GENIUS/USD | 0.2079 | 70.03 | +1.07% | 0.60x | MODERATE 60/100 | EXTREME 88/100 | Do nothing |
| 4 | ZEC/USD | 843.79 | 68.29 | -1.21% | 0.85x | WEAK 39/100 | VERY_HIGH 72/100 | Do nothing |
| 5 | ZRX/USD | 0.06622 | 66.21 | -0.71% | 1.79x | WEAK 43/100 | VERY_HIGH 78/100 | Watch |
| 6 | NEAR/USD | 2.2537 | 65.04 | -0.78% | 1.24x | WEAK 43/100 | HIGH 68/100 | Watch |
| 7 | CC/USD | 0.08999 | 54.53 | -0.51% | 1.02x | WEAK 37/100 | HIGH 68/100 | Watch |
| 8 | PEARL/USD | 1.3951 | 51.29 | +0.17% | 0.69x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |
| 9 | FIGHT/USD | 0.02087 | 51.16 | -0.62% | 0.42x | WEAK 16/100 | EXTREME 93/100 | Do nothing |
| 10 | PENGU/USD | 0.00319 | 41.26 | -0.81% | 1.58x | WEAK 41/100 | HIGH 61/100 | Watch |
| 11 | TRX/USD | 0.286259 | 36.19 | -0.09% | 0.49x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | DEEP/USD | 0.009679 | 34.21 | -0.11% | 0.38x | WEAK 22/100 | EXTREME 88/100 | Do nothing |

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
