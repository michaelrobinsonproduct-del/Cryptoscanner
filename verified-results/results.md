# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T14:55:53.805017+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52984921706
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e2f1de626ccd975cbc2b8f9bbe0feadf3e9c9725 (atomic ledger/results publication)
**Ledger generation:** 6060 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 70.27 | 105.252 | 96.238 | +6.20% | -1.20% | 6.97x | 4.3 | 2026-12-31T14:55:45.351501+00:00 | Not calibrated | STRONG 80/100 | HIGH 65/100 | Watch | WATCH |
| 2 | ZEC/USD | 1023 | 90.377 | 83.298 | +5.10% | -1.58% | 4.19x | 14.8 | 2026-12-31T14:55:45.351501+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 3 | PUMP/USD | 0.00365 | 88.814 | 78.155 | +4.82% | -0.84% | 2.49x | 11.0 | 2026-12-31T14:55:45.351501+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 4 | STRK/USD | 0.07908 | 85.952 | 91.145 | +7.46% | -1.79% | 1.38x | 17.7 | 2026-12-31T14:55:45.351501+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 5 | ACU/USD | 0.1125 | 79.452 | 75.903 | +7.04% | +0.45% | 1.13x | 8.9 | 2026-12-31T14:55:45.351501+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 6 | LTC/USD | 41 | 77.727 | 67.198 | +2.09% | -0.89% | 2.61x | 4.9 | 2026-12-31T14:55:45.351501+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1626.44 | 74.603 | 68.073 | +2.00% | -1.01% | 2.16x | 1.8 | 2026-12-31T14:55:45.351501+00:00 | Not calibrated | MODERATE 67/100 | HIGH 65/100 | Watch | WATCH |
| 8 | ATOM/USD | 0.9735 | 69.389 | 72.328 | +6.30% | -0.66% | 1.04x | 9.3 | 2026-12-31T14:55:45.351501+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | DRV/USD | 0.33203 | 68.772 | 68.112 | +6.80% | +0.86% | 0.64x | 22.3 | 2026-12-31T14:55:45.351501+00:00 | Not calibrated | MODERATE 54/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | XBT/USD | 50493.8 | 67.948 | 62.646 | +1.09% | -0.96% | 2.01x | 0.0 | 2026-12-31T14:55:45.351501+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0472397 | 67.082 | 57.473 | +0.44% | -1.08% | 2.56x | 0.8 | 2026-12-31T14:55:45.351501+00:00 | Not calibrated | MODERATE 64/100 | HIGH 65/100 | Watch | WATCH |
| 12 | CC/USD | 0.10005 | 65.007 | 73.563 | +2.79% | -0.67% | 0.48x | 2.0 | 2026-12-31T14:55:45.351501+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 96.238 | 70.27 | -1.20% | 6.97x |
| 2 | STRK/USD | 91.145 | 0.07908 | -1.79% | 1.38x |
| 3 | ZEC/USD | 83.298 | 1023 | -1.58% | 4.19x |
| 4 | PUMP/USD | 78.155 | 0.00365 | -0.84% | 2.49x |
| 5 | ACU/USD | 75.903 | 0.1125 | +0.45% | 1.13x |
| 6 | CC/USD | 73.563 | 0.10005 | -0.67% | 0.48x |
| 7 | ATOM/USD | 72.328 | 0.9735 | -0.66% | 1.04x |
| 8 | DRV/USD | 68.112 | 0.33203 | +0.86% | 0.64x |
| 9 | ETH/USD | 68.073 | 1626.44 | -1.01% | 2.16x |
| 10 | LTC/USD | 67.198 | 41 | -0.89% | 2.61x |
| 11 | XBT/USD | 62.646 | 50493.8 | -0.96% | 2.01x |
| 12 | XDG/USD | 57.473 | 0.0472397 | -1.08% | 2.56x |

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

- Persisted scans: 6060; predictions: 58740; observations: 3659842.
- Matured sampled outcomes across 1/6/24/48h: 180865; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1268 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52984921706 · **Generation:** 6060 · **Legacy run:** 52984921706
**Main quote time:** 2026-12-31T14:55:53.805017+00:00 · **Legacy report time:** 2026-12-31T14:56:28.024855+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 70.27 | 105.25 | -1.20% | 6.97x | STRONG 80/100 | HIGH 65/100 | Watch |
| 2 | ZEC/USD | 1023 | 90.38 | -1.58% | 4.19x | STRONG 70/100 | VERY_HIGH 71/100 | Do nothing |
| 3 | PUMP/USD | 0.00365 | 88.81 | -0.84% | 2.49x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 4 | STRK/USD | 0.07908 | 85.95 | -1.79% | 1.38x | MODERATE 58/100 | VERY_HIGH 71/100 | Do nothing |
| 5 | ACU/USD ⭐ | 0.1125 | 79.45 | +0.45% | 1.13x | STRONG 85/100 | HIGH 67/100 | Watch |
| 6 | LTC/USD | 41 | 77.73 | -0.89% | 2.61x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD | 1626.44 | 74.60 | -1.01% | 2.16x | MODERATE 67/100 | HIGH 65/100 | Watch |
| 8 | ATOM/USD | 0.9735 | 69.39 | -0.66% | 1.04x | MODERATE 45/100 | VERY_HIGH 73/100 | Watch |
| 9 | DRV/USD | 0.33203 | 68.77 | +0.86% | 0.64x | MODERATE 54/100 | EXTREME 87/100 | Do nothing |
| 10 | XBT/USD | 50493.8 | 67.95 | -0.96% | 2.01x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 11 | XDG/USD | 0.0472397 | 67.08 | -1.08% | 2.56x | MODERATE 64/100 | HIGH 65/100 | Watch |
| 12 | CC/USD | 0.10005 | 65.01 | -0.67% | 0.48x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ACU/USD ⭐ | 0.1123 | 75.07 | +0.45% | 1.13x | 14829 | STRONG 78/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** ACU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
