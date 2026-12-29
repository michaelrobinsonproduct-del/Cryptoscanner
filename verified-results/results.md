# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T13:53:10.996428+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52534450773
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 57850a463d0726b38a6210933959aec5644d832b (atomic ledger/results publication)
**Ledger generation:** 5810 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.05805 | 95.329 | 75.524 | +6.51% | +2.04% | 1.96x | 20.7 | 2026-12-29T13:53:04.888136+00:00 | Not calibrated | STRONG 83/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 38.558 | 78.524 | 84.801 | +5.02% | -0.34% | 0.54x | 10.6 | 2026-12-29T13:53:04.888136+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | CC/USD | 0.09325 | 73.409 | 81.257 | +5.37% | -0.90% | 0.67x | 4.3 | 2026-12-29T13:53:04.888136+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | PENGU/USD | 0.003336 | 69.979 | 69.089 | +5.20% | +1.12% | 0.53x | 6.0 | 2026-12-29T13:53:04.888136+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | ANTS/USD | 0.4786 | 65.031 | 65.489 | +5.51% | -0.08% | 1.00x | 8.4 | 2026-12-29T13:53:04.888136+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | ZEC/USD | 820.56 | 62.561 | 56.562 | +0.43% | -0.50% | 1.85x | 2.9 | 2026-12-29T13:53:04.888136+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.2246 | 53.060 | 58.813 | +0.83% | -0.30% | 0.58x | 4.1 | 2026-12-29T13:53:04.888136+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | XMR/USD | 394.43 | 50.962 | 42.958 | +0.31% | +0.03% | 1.79x | 9.1 | 2026-12-29T13:53:04.888136+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |
| 9 | TIA/USD | 0.2378 | 43.624 | 28.663 | +0.30% | +0.04% | 2.48x | 8.4 | 2026-12-29T13:53:04.888136+00:00 | Not calibrated | MODERATE 67/100 | HIGH 67/100 | Watch | WATCH |
| 10 | ALGO/USD | 0.10795 | 35.956 | 47.762 | +1.26% | -0.95% | 0.30x | 12.1 | 2026-12-29T13:53:04.888136+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.286128 | 34.246 | 41.442 | +0.65% | +0.10% | 0.23x | 1.2 | 2026-12-29T13:53:04.888136+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 84.801 | 38.558 | -0.34% | 0.54x |
| 2 | CC/USD | 81.257 | 0.09325 | -0.90% | 0.67x |
| 3 | STRK/USD | 75.524 | 0.05805 | +2.04% | 1.96x |
| 4 | PENGU/USD | 69.089 | 0.003336 | +1.12% | 0.53x |
| 5 | ANTS/USD | 65.489 | 0.4786 | -0.08% | 1.00x |
| 6 | NEAR/USD | 58.813 | 2.2246 | -0.30% | 0.58x |
| 7 | ZEC/USD | 56.562 | 820.56 | -0.50% | 1.85x |
| 8 | ALGO/USD | 47.762 | 0.10795 | -0.95% | 0.30x |
| 9 | XMR/USD | 42.958 | 394.43 | +0.03% | 1.79x |
| 10 | TRX/USD | 41.442 | 0.286128 | +0.10% | 0.23x |
| 11 | TIA/USD | 28.663 | 0.2378 | +0.04% | 2.48x |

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

- Persisted scans: 5810; predictions: 55798; observations: 3508667.
- Matured sampled outcomes across 1/6/24/48h: 169829; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52534450773 · **Generation:** 5810 · **Legacy run:** 52534450773
**Main quote time:** 2026-12-29T13:53:10.996428+00:00 · **Legacy report time:** 2026-12-29T13:53:42.110215+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.05805 | 95.33 | +2.04% | 1.96x | STRONG 93/100 | HIGH 67/100 | Consider small entry |
| 2 | VVV/USD | 38.558 | 78.52 | -0.34% | 0.54x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |
| 3 | CC/USD | 0.09325 | 73.41 | -0.90% | 0.67x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 4 | PENGU/USD | 0.003336 | 69.98 | +1.12% | 0.53x | MODERATE 65/100 | VERY_HIGH 75/100 | Watch |
| 5 | ANTS/USD | 0.4786 | 65.03 | -0.08% | 1.00x | WEAK 38/100 | VERY_HIGH 80/100 | Watch |
| 6 | ZEC/USD | 820.56 | 62.56 | -0.50% | 1.85x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 7 | NEAR/USD | 2.2246 | 53.06 | -0.30% | 0.58x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | XMR/USD | 394.43 | 50.96 | +0.03% | 1.79x | MODERATE 60/100 | HIGH 55/100 | Watch |
| 9 | TIA/USD | 0.2378 | 43.62 | +0.04% | 2.48x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 10 | ALGO/USD | 0.10795 | 35.96 | -0.95% | 0.30x | WEAK 18/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | TRX/USD | 0.286128 | 34.25 | +0.10% | 0.23x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.05798 | 86.49 | +2.04% | 1.96x | 7374 | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 2 | GBP/USD | 1.27906 | 54.06 | +0.08% | 1.28x | 20173 | MODERATE 52/100 | HIGH 55/100 | Watch |
| 3 | JTO/USD | 0.17297 | 53.83 | +0.08% | 1.40x | 2595 | MODERATE 57/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
