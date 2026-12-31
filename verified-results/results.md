# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T13:26:35.545006+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52971866665
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1d6dbaad21ca38107b667092e77e8683d4729a01 (atomic ledger/results publication)
**Ledger generation:** 6054 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 70.99 | 112.472 | 99.296 | +7.28% | -0.36% | 5.90x | 1.4 | 2026-12-31T13:26:27.613059+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 1060.66 | 103.607 | 96.933 | +8.97% | +0.03% | 1.65x | 6.1 | 2026-12-31T13:26:27.613059+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | CC/USD | 0.10379 | 99.248 | 90.833 | +6.64% | -1.32% | 2.89x | 18.3 | 2026-12-31T13:26:27.613059+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 4 | STRK/USD | 0.0824 | 86.423 | 92.709 | +11.97% | -2.40% | 1.57x | 14.6 | 2026-12-31T13:26:27.613059+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 5 | PUMP/USD | 0.003785 | 82.167 | 94.565 | +8.70% | -0.71% | 0.11x | 5.3 | 2026-12-31T13:26:27.613059+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | GRASS/USD | 0.3528 | 81.745 | 73.327 | +6.91% | -1.32% | 12.73x | 14.2 | 2026-12-31T13:26:27.613059+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | DASH/USD | 36.049 | 80.760 | 82.447 | +5.36% | -0.26% | 0.96x | 11.6 | 2026-12-31T13:26:27.613059+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | ETH/USD | 1633.99 | 73.253 | 72.003 | +2.47% | -0.14% | 1.19x | 0.6 | 2026-12-31T13:26:27.613059+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.6535 | 71.984 | 81.784 | +4.10% | -1.27% | 0.66x | 3.8 | 2026-12-31T13:26:27.613059+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 10 | LTC/USD | 41.52 | 68.165 | 77.500 | +3.39% | -0.43% | 0.28x | 2.4 | 2026-12-31T13:26:27.613059+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SOL/USD | 62.28 | 67.903 | 76.583 | +3.20% | -0.37% | 0.32x | 1.6 | 2026-12-31T13:26:27.613059+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XBT/USD | 50855.2 | 67.733 | 67.711 | +1.82% | -0.03% | 1.02x | 0.0 | 2026-12-31T13:26:27.613059+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 99.296 | 70.99 | -0.36% | 5.90x |
| 2 | ZEC/USD | 96.933 | 1060.66 | +0.03% | 1.65x |
| 3 | PUMP/USD | 94.565 | 0.003785 | -0.71% | 0.11x |
| 4 | STRK/USD | 92.709 | 0.0824 | -2.40% | 1.57x |
| 5 | CC/USD | 90.833 | 0.10379 | -1.32% | 2.89x |
| 6 | DASH/USD | 82.447 | 36.049 | -0.26% | 0.96x |
| 7 | NEAR/USD | 81.784 | 2.6535 | -1.27% | 0.66x |
| 8 | LTC/USD | 77.500 | 41.52 | -0.43% | 0.28x |
| 9 | SOL/USD | 76.583 | 62.28 | -0.37% | 0.32x |
| 10 | GRASS/USD | 73.327 | 0.3528 | -1.32% | 12.73x |
| 11 | ETH/USD | 72.003 | 1633.99 | -0.14% | 1.19x |
| 12 | XBT/USD | 67.711 | 50855.2 | -0.03% | 1.02x |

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

- Persisted scans: 6054; predictions: 58668; observations: 3656212.
- Matured sampled outcomes across 1/6/24/48h: 180524; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1257 (sampled only; not a success-rate estimate).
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

**Writer:** 52971866665 · **Generation:** 6054 · **Legacy run:** 52971866665
**Main quote time:** 2026-12-31T13:26:35.545006+00:00 · **Legacy report time:** 2026-12-31T13:27:23.033167+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 70.99 | 112.47 | -0.36% | 5.90x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 1060.66 | 103.61 | +0.03% | 1.65x | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | CC/USD | 0.10379 | 99.25 | -1.32% | 2.89x | STRONG 75/100 | VERY_HIGH 71/100 | Do nothing |
| 4 | STRK/USD | 0.0824 | 86.42 | -2.40% | 1.57x | MODERATE 58/100 | VERY_HIGH 71/100 | Do nothing |
| 5 | PUMP/USD | 0.003785 | 82.17 | -0.71% | 0.11x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 6 | GRASS/USD | 0.3528 | 81.74 | -1.32% | 12.73x | MODERATE 66/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | DASH/USD | 36.049 | 80.76 | -0.26% | 0.96x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 8 | ETH/USD | 1633.99 | 73.25 | -0.14% | 1.19x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 9 | NEAR/USD | 2.6535 | 71.98 | -1.27% | 0.66x | WEAK 41/100 | VERY_HIGH 80/100 | Do nothing |
| 10 | LTC/USD | 41.52 | 68.16 | -0.43% | 0.28x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 11 | SOL/USD | 62.28 | 67.90 | -0.37% | 0.32x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 12 | XBT/USD | 50855.2 | 67.73 | -0.03% | 1.02x | WEAK 44/100 | HIGH 68/100 | Watch |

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
