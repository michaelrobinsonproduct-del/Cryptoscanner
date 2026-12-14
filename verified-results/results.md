# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T04:30:59.661868+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49212080020
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5af53bacf91ae81b5084d49a35fc9d8800119d83 (atomic ledger/results publication)
**Ledger generation:** 4070 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DOT/USD | 0.5676 | 60.269 | 44.034 | +2.03% | +0.25% | 2.85x | 5.3 | 2026-12-14T04:30:52.957715+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Watch | WATCH |
| 2 | SOL/USD | 57.86 | 58.871 | 59.377 | +0.75% | +0.19% | 0.85x | 1.7 | 2026-12-14T04:30:52.957715+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 3 | AAVE/USD | 90.49 | 52.610 | 37.941 | +0.53% | -0.07% | 3.89x | 5.5 | 2026-12-14T04:30:52.957715+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.5155 | 51.719 | 56.433 | +0.38% | -0.14% | 0.60x | 2.4 | 2026-12-14T04:30:52.957715+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | LTC/USD | 40.23 | 51.211 | 54.692 | +0.52% | +0.02% | 0.64x | 2.5 | 2026-12-14T04:30:52.957715+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.7608 | 49.572 | 49.279 | +3.84% | -0.14% | 1.10x | 18.4 | 2026-12-14T04:30:52.957715+00:00 | Not calibrated | WEAK 30/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | HBAR/USD | 0.0478 | 48.522 | 39.246 | +1.25% | +0.19% | 1.83x | 4.2 | 2026-12-14T04:30:52.957715+00:00 | Not calibrated | MODERATE 59/100 | HIGH 60/100 | Watch | WATCH |
| 8 | CC/USD | 0.07195 | 45.347 | 49.229 | +2.60% | -0.19% | 0.71x | 5.6 | 2026-12-14T04:30:52.957715+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | TIA/USD | 0.2439 | 44.409 | 52.422 | +3.65% | -0.12% | 0.26x | 8.2 | 2026-12-14T04:30:52.957715+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | ENA/USD | 0.1041 | 41.510 | 50.742 | +3.38% | -0.10% | 0.12x | 19.2 | 2026-12-14T04:30:52.957715+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | MON/USD | 0.00695 | 40.227 | 46.978 | +2.81% | +0.14% | 0.25x | 14.4 | 2026-12-14T04:30:52.957715+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | XPL/USD | 0.02691 | 38.821 | 45.584 | +2.36% | +0.11% | 0.27x | 7.4 | 2026-12-14T04:30:52.957715+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SOL/USD | 59.377 | 57.86 | +0.19% | 0.85x |
| 2 | NEAR/USD | 56.433 | 2.5155 | -0.14% | 0.60x |
| 3 | LTC/USD | 54.692 | 40.23 | +0.02% | 0.64x |
| 4 | TIA/USD | 52.422 | 0.2439 | -0.12% | 0.26x |
| 5 | ENA/USD | 50.742 | 0.1041 | -0.10% | 0.12x |
| 6 | TRUMP/USD | 49.279 | 0.7608 | -0.14% | 1.10x |
| 7 | CC/USD | 49.229 | 0.07195 | -0.19% | 0.71x |
| 8 | MON/USD | 46.978 | 0.00695 | +0.14% | 0.25x |
| 9 | XPL/USD | 45.584 | 0.02691 | +0.11% | 0.27x |
| 10 | DOT/USD | 44.034 | 0.5676 | +0.25% | 2.85x |
| 11 | HBAR/USD | 39.246 | 0.0478 | +0.19% | 1.83x |
| 12 | AAVE/USD | 37.941 | 90.49 | -0.07% | 3.89x |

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

- Persisted scans: 4070; predictions: 39038; observations: 2462496.
- Matured sampled outcomes across 1/6/24/48h: 115538; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49212080020 · **Generation:** 4070 · **Legacy run:** 49212080020
**Main quote time:** 2026-12-14T04:30:59.661868+00:00 · **Legacy report time:** 2026-12-14T04:31:43.571282+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DOT/USD ⭐ | 0.5676 | 60.27 | +0.25% | 2.85x | STRONG 95/100 | HIGH 60/100 | Consider small entry |
| 2 | SOL/USD | 57.86 | 58.87 | +0.19% | 0.85x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 3 | AAVE/USD | 90.49 | 52.61 | -0.07% | 3.89x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 4 | NEAR/USD | 2.5155 | 51.72 | -0.14% | 0.60x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | LTC/USD | 40.23 | 51.21 | +0.02% | 0.64x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 6 | TRUMP/USD | 0.7608 | 49.57 | -0.14% | 1.10x | WEAK 30/100 | EXTREME 86/100 | Do nothing |
| 7 | HBAR/USD | 0.0478 | 48.52 | +0.19% | 1.83x | MODERATE 59/100 | HIGH 60/100 | Watch |
| 8 | CC/USD | 0.07195 | 45.35 | -0.19% | 0.71x | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | TIA/USD | 0.2439 | 44.41 | -0.12% | 0.26x | WEAK 27/100 | EXTREME 88/100 | Do nothing |
| 10 | ENA/USD | 0.1041 | 41.51 | -0.10% | 0.12x | WEAK 21/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | MON/USD | 0.00695 | 40.23 | +0.14% | 0.25x | WEAK 35/100 | VERY_HIGH 81/100 | Watch |
| 12 | XPL/USD | 0.02691 | 38.82 | +0.11% | 0.27x | WEAK 39/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DOT/USD ⭐ | 0.5676 | 67.45 | +0.25% | 2.85x | 8972 | STRONG 99/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
