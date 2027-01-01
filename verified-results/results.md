# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T04:16:18.106277+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53086526381
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ce3d277753cf91c7f765294aa79d3456f4e7f9c6 (atomic ledger/results publication)
**Ledger generation:** 6116 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.07909 | 90.055 | 66.367 | +2.53% | +1.74% | 2.75x | 12.7 | 2027-01-01T04:16:11.675517+00:00 | Not calibrated | STRONG 95/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.00895 | 70.527 | 49.877 | +3.35% | +1.13% | 2.97x | 22.3 | 2027-01-01T04:16:11.675517+00:00 | Not calibrated | STRONG 80/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 59.89 | 66.538 | 56.040 | +0.27% | -0.12% | 2.11x | 1.7 | 2027-01-01T04:16:11.675517+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HBAR/USD | 0.04327 | 62.571 | 43.257 | +0.53% | +0.86% | 2.89x | 2.3 | 2027-01-01T04:16:11.675517+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XMR/USD | 398.42 | 56.978 | 49.947 | +0.71% | -0.01% | 1.71x | 4.0 | 2027-01-01T04:16:11.675517+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TAO/USD | 153.3574 | 54.763 | 55.079 | +0.56% | +0.30% | 0.82x | 7.7 | 2027-01-01T04:16:11.675517+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ONDO/USD | 0.13714 | 52.568 | 47.613 | +2.08% | -0.31% | 1.65x | 9.5 | 2027-01-01T04:16:11.675517+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.509 | 51.075 | 56.287 | +0.47% | +0.52% | 0.22x | 4.0 | 2027-01-01T04:16:11.675517+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | VVV/USD | 35.033 | 47.411 | 56.377 | +0.85% | -0.33% | 0.27x | 9.1 | 2027-01-01T04:16:11.675517+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | PEPE/USD | 3.728e-06 | 46.569 | 40.067 | +0.35% | +0.00% | 1.65x | 2.7 | 2027-01-01T04:16:11.675517+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |
| 11 | DOT/USD | 0.524 | 28.938 | 38.185 | +0.48% | -0.15% | 0.15x | 5.7 | 2027-01-01T04:16:11.675517+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 66.367 | 0.07909 | +1.74% | 2.75x |
| 2 | VVV/USD | 56.377 | 35.033 | -0.33% | 0.27x |
| 3 | NEAR/USD | 56.287 | 2.509 | +0.52% | 0.22x |
| 4 | SOL/USD | 56.040 | 59.89 | -0.12% | 2.11x |
| 5 | TAO/USD | 55.079 | 153.3574 | +0.30% | 0.82x |
| 6 | XMR/USD | 49.947 | 398.42 | -0.01% | 1.71x |
| 7 | MON/USD | 49.877 | 0.00895 | +1.13% | 2.97x |
| 8 | ONDO/USD | 47.613 | 0.13714 | -0.31% | 1.65x |
| 9 | HBAR/USD | 43.257 | 0.04327 | +0.86% | 2.89x |
| 10 | PEPE/USD | 40.067 | 3.728e-06 | +0.00% | 1.65x |
| 11 | DOT/USD | 38.185 | 0.524 | -0.15% | 0.15x |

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

- Persisted scans: 6116; predictions: 59295; observations: 3693739.
- Matured sampled outcomes across 1/6/24/48h: 183681; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1371 (sampled only; not a success-rate estimate).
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

**Writer:** 53086526381 · **Generation:** 6116 · **Legacy run:** 53086526381
**Main quote time:** 2027-01-01T04:16:18.106277+00:00 · **Legacy report time:** 2027-01-01T04:16:58.820378+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.07909 | 90.06 | +1.74% | 2.75x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | MON/USD ⭐ | 0.00895 | 70.53 | +1.13% | 2.97x | STRONG 90/100 | HIGH 67/100 | Consider small entry |
| 3 | SOL/USD | 59.89 | 66.54 | -0.12% | 2.11x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 4 | HBAR/USD | 0.04327 | 62.57 | +0.86% | 2.89x | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | XMR/USD | 398.42 | 56.98 | -0.01% | 1.71x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 6 | TAO/USD | 153.3574 | 54.76 | +0.30% | 0.82x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 7 | ONDO/USD | 0.13714 | 52.57 | -0.31% | 1.65x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 8 | NEAR/USD | 2.509 | 51.08 | +0.52% | 0.22x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 9 | VVV/USD | 35.033 | 47.41 | -0.33% | 0.27x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | PEPE/USD | 3.728e-06 | 46.57 | +0.00% | 1.65x | MODERATE 58/100 | HIGH 55/100 | Watch |
| 11 | DOT/USD | 0.524 | 28.94 | -0.15% | 0.15x | WEAK 19/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.07905 | 78.94 | +1.74% | 2.75x | 13806 | STRONG 99/100 | HIGH 61/100 | Consider small entry |
| 2 | MON/USD ⭐ | 0.00895 | 78.01 | +1.13% | 2.97x | 4924 | STRONG 99/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** STRK/USD, MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
