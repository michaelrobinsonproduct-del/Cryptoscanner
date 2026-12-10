# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T06:29:52.136312+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48487101670
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0305c950de020b1c80df5f78c1fa9a0431d55780 (atomic ledger/results publication)
**Ledger generation:** 3642 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRN/USD | 0.1234 | 68.360 | 74.101 | +8.34% | -4.15% | 5.51x | 37.6 | 2026-12-10T06:29:43.916340+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 2 | TAO/USD | 152.0972 | 58.312 | 59.990 | +1.31% | +0.26% | 0.70x | 8.4 | 2026-12-10T06:29:43.916340+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | TRUST/USD | 0.08058 | 57.775 | 63.156 | +4.79% | -0.57% | 0.75x | 24.8 | 2026-12-10T06:29:43.916340+00:00 | Not calibrated | WEAK 24/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | XMR/USD | 358.21 | 55.836 | 53.136 | +0.27% | -0.21% | 1.37x | 7.5 | 2026-12-10T06:29:43.916340+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 5 | DOT/USD | 0.5458 | 49.881 | 56.509 | +1.36% | +0.24% | 0.22x | 1.8 | 2026-12-10T06:29:43.916340+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | LTC/USD | 36.04 | 47.141 | 56.342 | +0.39% | +0.08% | 0.04x | 2.8 | 2026-12-10T06:29:43.916340+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | VVV/USD | 25.202 | 44.645 | 55.239 | +1.40% | -0.82% | 0.35x | 10.3 | 2026-12-10T06:29:43.916340+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | XPL/USD | 0.0249 | 36.987 | 38.958 | +1.34% | +0.93% | 0.34x | 12.1 | 2026-12-10T06:29:43.916340+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | PENGU/USD | 0.003392 | 30.904 | 36.256 | +1.25% | +0.50% | 0.21x | 11.8 | 2026-12-10T06:29:43.916340+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | POL/USD | 0.06305 | 26.437 | 34.096 | +0.91% | +0.13% | 0.17x | 11.1 | 2026-12-10T06:29:43.916340+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | XDC/USD | 0.02401 | 25.311 | 28.530 | +0.33% | +0.71% | 0.32x | 12.5 | 2026-12-10T06:29:43.916340+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRN/USD | 74.101 | 0.1234 | -4.15% | 5.51x |
| 2 | TRUST/USD | 63.156 | 0.08058 | -0.57% | 0.75x |
| 3 | TAO/USD | 59.990 | 152.0972 | +0.26% | 0.70x |
| 4 | DOT/USD | 56.509 | 0.5458 | +0.24% | 0.22x |
| 5 | LTC/USD | 56.342 | 36.04 | +0.08% | 0.04x |
| 6 | VVV/USD | 55.239 | 25.202 | -0.82% | 0.35x |
| 7 | XMR/USD | 53.136 | 358.21 | -0.21% | 1.37x |
| 8 | XPL/USD | 38.958 | 0.0249 | +0.93% | 0.34x |
| 9 | PENGU/USD | 36.256 | 0.003392 | +0.50% | 0.21x |
| 10 | POL/USD | 34.096 | 0.06305 | +0.13% | 0.17x |
| 11 | XDC/USD | 28.530 | 0.02401 | +0.71% | 0.32x |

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

- Persisted scans: 3642; predictions: 34260; observations: 2206482.
- Matured sampled outcomes across 1/6/24/48h: 96488; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48487101670 · **Generation:** 3642 · **Legacy run:** 48487101670
**Main quote time:** 2026-12-10T06:29:52.136312+00:00 · **Legacy report time:** 2026-12-10T06:30:24.888913+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRN/USD | 0.1234 | 68.36 | -4.15% | 5.51x | MODERATE 49/100 | VERY_HIGH 77/100 | Do nothing |
| 2 | TAO/USD | 152.0972 | 58.31 | +0.26% | 0.70x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 3 | TRUST/USD | 0.08058 | 57.78 | -0.57% | 0.75x | WEAK 24/100 | EXTREME 88/100 | Do nothing |
| 4 | XMR/USD | 358.21 | 55.84 | -0.21% | 1.37x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 5 | DOT/USD ⭐ | 0.5458 | 49.88 | +0.24% | 0.22x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 6 | LTC/USD | 36.04 | 47.14 | +0.08% | 0.04x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 7 | VVV/USD | 25.202 | 44.64 | -0.82% | 0.35x | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | XPL/USD | 0.0249 | 36.99 | +0.93% | 0.34x | WEAK 43/100 | VERY_HIGH 81/100 | Watch |
| 9 | PENGU/USD | 0.003392 | 30.90 | +0.50% | 0.21x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |
| 10 | POL/USD | 0.06305 | 26.44 | +0.13% | 0.17x | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | XDC/USD | 0.02401 | 25.31 | +0.71% | 0.32x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DOT/USD ⭐ | 0.5453 | 69.18 | +0.65% | 8.76x | 11067 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
