# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T00:27:38.098673+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52644691968
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ea66d53b1993dc3dbcb81399d64e6a9099b4f4ab (atomic ledger/results publication)
**Ledger generation:** 5871 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.3193 | 83.862 | 63.557 | +1.75% | +1.06% | 33.53x | 7.3 | 2026-12-30T00:27:28.908014+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.0906 | 76.907 | 56.773 | +1.14% | +1.03% | 3.09x | 1.1 | 2026-12-30T00:27:28.908014+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XMR/USD | 397.58 | 59.758 | 44.178 | +0.36% | +0.12% | 3.18x | 5.8 | 2026-12-30T00:27:28.908014+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 4 | STRK/USD | 0.059 | 51.509 | 41.348 | +0.55% | -0.96% | 2.50x | 15.3 | 2026-12-30T00:27:28.908014+00:00 | Not calibrated | MODERATE 51/100 | HIGH 67/100 | Watch | WATCH |
| 5 | AAVE/USD | 90.9 | 50.279 | 38.239 | +0.35% | -0.15% | 2.28x | 5.5 | 2026-12-30T00:27:28.908014+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TAO/USD | 178.5597 | 47.838 | 56.100 | +0.80% | +0.09% | 0.13x | 9.1 | 2026-12-30T00:27:28.908014+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PENGU/USD | 0.003303 | 46.102 | 44.295 | +0.79% | +0.36% | 1.00x | 6.1 | 2026-12-30T00:27:28.908014+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 8 | VVV/USD | 35.845 | 45.478 | 53.716 | +0.54% | -0.26% | 0.30x | 10.1 | 2026-12-30T00:27:28.908014+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | UNI/USD | 4.5413 | 45.287 | 49.292 | +0.62% | +0.23% | 0.48x | 7.9 | 2026-12-30T00:27:28.908014+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | INJ/USD | 4.947 | 34.759 | 34.629 | +0.45% | -0.06% | 1.04x | 8.1 | 2026-12-30T00:27:28.908014+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 11 | ENA/USD | 0.1174 | 33.668 | 39.076 | +0.51% | +0.26% | 0.33x | 8.5 | 2026-12-30T00:27:28.908014+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.782e-06 | 32.340 | 36.873 | +0.37% | -0.11% | 0.60x | 2.6 | 2026-12-30T00:27:28.908014+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 63.557 | 2.3193 | +1.06% | 33.53x |
| 2 | CC/USD | 56.773 | 0.0906 | +1.03% | 3.09x |
| 3 | TAO/USD | 56.100 | 178.5597 | +0.09% | 0.13x |
| 4 | VVV/USD | 53.716 | 35.845 | -0.26% | 0.30x |
| 5 | UNI/USD | 49.292 | 4.5413 | +0.23% | 0.48x |
| 6 | PENGU/USD | 44.295 | 0.003303 | +0.36% | 1.00x |
| 7 | XMR/USD | 44.178 | 397.58 | +0.12% | 3.18x |
| 8 | STRK/USD | 41.348 | 0.059 | -0.96% | 2.50x |
| 9 | ENA/USD | 39.076 | 0.1174 | +0.26% | 0.33x |
| 10 | AAVE/USD | 38.239 | 90.9 | -0.15% | 2.28x |
| 11 | PEPE/USD | 36.873 | 3.782e-06 | -0.11% | 0.60x |
| 12 | INJ/USD | 34.629 | 4.947 | -0.06% | 1.04x |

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

- Persisted scans: 5871; predictions: 56486; observations: 3545545.
- Matured sampled outcomes across 1/6/24/48h: 172140; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1154 (sampled only; not a success-rate estimate).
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

**Writer:** 52644691968 · **Generation:** 5871 · **Legacy run:** 52644691968
**Main quote time:** 2026-12-30T00:27:38.098673+00:00 · **Legacy report time:** 2026-12-30T00:28:08.401260+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.3193 | 83.86 | +1.06% | 33.53x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.0906 | 76.91 | +1.03% | 3.09x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD ⭐ | 397.58 | 59.76 | +0.12% | 3.18x | STRONG 85/100 | HIGH 55/100 | Watch |
| 4 | STRK/USD | 0.059 | 51.51 | -0.96% | 2.50x | MODERATE 51/100 | HIGH 67/100 | Watch |
| 5 | AAVE/USD | 90.9 | 50.28 | -0.15% | 2.28x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 6 | TAO/USD | 178.5597 | 47.84 | +0.09% | 0.13x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 7 | PENGU/USD | 0.003303 | 46.10 | +0.36% | 1.00x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 8 | VVV/USD | 35.845 | 45.48 | -0.26% | 0.30x | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | UNI/USD | 4.5413 | 45.29 | +0.23% | 0.48x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 10 | INJ/USD | 4.947 | 34.76 | -0.06% | 1.04x | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing |
| 11 | ENA/USD | 0.1174 | 33.67 | +0.26% | 0.33x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 12 | PEPE/USD | 3.782e-06 | 32.34 | -0.11% | 0.60x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.319 | 68.98 | +1.06% | 33.53x | 14573 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.09069 | 65.75 | +1.03% | 3.09x | 15464 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | XLM/USD | 0.110109 | 50.30 | +0.20% | 3.89x | 8366 | STRONG 70/100 | HIGH 55/100 | Watch |
| 4 | XMR/USD ⭐ | 397.58 | 48.35 | +0.12% | 3.18x | 6665 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, CC/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
