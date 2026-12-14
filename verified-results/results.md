# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T09:10:13.545491+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49250357154
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d46fba77c07c2628815d0110b1e8c83445e95408 (atomic ledger/results publication)
**Ledger generation:** 4090 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00739 | 70.279 | 76.564 | +9.32% | -0.81% | 0.77x | 13.5 | 2026-12-14T09:10:04.373333+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | UNI/USD | 4.0063 | 52.422 | 45.459 | +1.28% | +0.05% | 1.67x | 3.2 | 2026-12-14T09:10:04.373333+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 3 | TRX/USD | 0.277553 | 52.398 | 37.609 | +0.49% | -0.04% | 3.30x | 0.5 | 2026-12-14T09:10:04.373333+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 4 | CRO/USD | 0.03527 | 46.023 | 57.626 | +6.98% | -1.54% | 0.61x | 39.7 | 2026-12-14T09:10:04.373333+00:00 | Not calibrated | WEAK 13/100 | EXTREME 97/100 | Do nothing | WATCH |
| 5 | CC/USD | 0.07087 | 43.170 | 36.392 | +1.06% | +0.04% | 1.66x | 7.1 | 2026-12-14T09:10:04.373333+00:00 | Not calibrated | MODERATE 57/100 | HIGH 60/100 | Watch | WATCH |
| 6 | TIA/USD | 0.2402 | 41.514 | 44.711 | +2.08% | +0.00% | 0.68x | 4.2 | 2026-12-14T09:10:04.373333+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.09435 | 38.660 | 48.611 | +1.51% | -0.51% | 0.26x | 5.3 | 2026-12-14T09:10:04.373333+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | XDC/USD | 0.02467 | 37.450 | 47.128 | +3.09% | -0.76% | 0.41x | 12.2 | 2026-12-14T09:10:04.373333+00:00 | Not calibrated | WEAK 19/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | HBAR/USD | 0.04773 | 36.193 | 38.090 | +1.10% | -0.21% | 0.91x | 4.2 | 2026-12-14T09:10:04.373333+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | XCN/USD | 0.002588 | 17.131 | 23.935 | +0.27% | -0.31% | 0.47x | 19.3 | 2026-12-14T09:10:04.373333+00:00 | Not calibrated | WEAK 9/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 76.564 | 0.00739 | -0.81% | 0.77x |
| 2 | CRO/USD | 57.626 | 0.03527 | -1.54% | 0.61x |
| 3 | ALGO/USD | 48.611 | 0.09435 | -0.51% | 0.26x |
| 4 | XDC/USD | 47.128 | 0.02467 | -0.76% | 0.41x |
| 5 | UNI/USD | 45.459 | 4.0063 | +0.05% | 1.67x |
| 6 | TIA/USD | 44.711 | 0.2402 | +0.00% | 0.68x |
| 7 | HBAR/USD | 38.090 | 0.04773 | -0.21% | 0.91x |
| 8 | TRX/USD | 37.609 | 0.277553 | -0.04% | 3.30x |
| 9 | CC/USD | 36.392 | 0.07087 | +0.04% | 1.66x |
| 10 | XCN/USD | 23.935 | 0.002588 | -0.31% | 0.47x |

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

- Persisted scans: 4090; predictions: 39271; observations: 2474536.
- Matured sampled outcomes across 1/6/24/48h: 116420; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49250357154 · **Generation:** 4090 · **Legacy run:** 49250357154
**Main quote time:** 2026-12-14T09:10:13.545491+00:00 · **Legacy report time:** 2026-12-14T09:11:03.150512+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00739 | 70.28 | -0.81% | 0.77x | WEAK 35/100 | VERY_HIGH 74/100 | Watch |
| 2 | UNI/USD ⭐ | 4.0063 | 52.42 | +0.05% | 1.67x | STRONG 71/100 | HIGH 55/100 | Watch |
| 3 | TRX/USD | 0.277553 | 52.40 | -0.04% | 3.30x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 4 | CRO/USD | 0.03527 | 46.02 | -1.54% | 0.61x | WEAK 13/100 | EXTREME 97/100 | Do nothing |
| 5 | CC/USD | 0.07087 | 43.17 | +0.04% | 1.66x | MODERATE 57/100 | HIGH 60/100 | Watch |
| 6 | TIA/USD | 0.2402 | 41.51 | +0.00% | 0.68x | WEAK 41/100 | VERY_HIGH 75/100 | Watch |
| 7 | ALGO/USD | 0.09435 | 38.66 | -0.51% | 0.26x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | XDC/USD | 0.02467 | 37.45 | -0.76% | 0.41x | WEAK 19/100 | EXTREME 94/100 | Do nothing |
| 9 | HBAR/USD | 0.04773 | 36.19 | -0.21% | 0.91x | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | XCN/USD | 0.002588 | 17.13 | -0.31% | 0.47x | WEAK 9/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.0102 | 53.26 | +0.05% | 1.67x | 4867 | STRONG 72/100 | HIGH 55/100 | Watch |

**Same-run overlap:** UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
