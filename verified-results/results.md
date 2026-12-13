# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T23:55:58.823864+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49181059951
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3d3981da52660a3b85b8f0ce126d6cfd6931043a (atomic ledger/results publication)
**Ledger generation:** 4052 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 3.9652 | 88.520 | 75.118 | +4.72% | -0.32% | 3.17x | 4.0 | 2026-12-13T23:55:52.359568+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 2 | HYPE/USD | 61.49 | 86.438 | 80.161 | +3.71% | +0.03% | 1.61x | 1.6 | 2026-12-13T23:55:52.359568+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 3 | VVV/USD | 23.413 | 78.370 | 73.167 | +5.14% | +0.06% | 1.49x | 5.6 | 2026-12-13T23:55:52.359568+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ZEC/USD | 722.24 | 77.479 | 62.050 | +1.16% | +0.09% | 3.67x | 2.1 | 2026-12-13T23:55:52.359568+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XMR/USD | 373.03 | 72.951 | 80.197 | +8.28% | -0.48% | 0.51x | 35.2 | 2026-12-13T23:55:52.359568+00:00 | Not calibrated | WEAK 26/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | KAS/USD | 0.02408 | 65.785 | 75.524 | +8.08% | -0.12% | 0.09x | 8.3 | 2026-12-13T23:55:52.359568+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1009 | 61.777 | 59.178 | +4.02% | +0.20% | 1.16x | 9.9 | 2026-12-13T23:55:52.359568+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 8 | SOL/USD | 57.45 | 61.411 | 58.544 | +0.63% | +0.05% | 1.26x | 1.7 | 2026-12-13T23:55:52.359568+00:00 | Not calibrated | MODERATE 56/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0478783 | 57.870 | 42.389 | +0.67% | +0.10% | 2.75x | 2.4 | 2026-12-13T23:55:52.359568+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XLM/USD | 0.123308 | 57.738 | 42.149 | +0.32% | +0.12% | 6.71x | 4.6 | 2026-12-13T23:55:52.359568+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ETH/USD | 1469.87 | 57.524 | 60.902 | +0.85% | -0.07% | 0.70x | 0.1 | 2026-12-13T23:55:52.359568+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | NEAR/USD | 2.5095 | 56.344 | 63.480 | +1.47% | +0.26% | 0.16x | 3.6 | 2026-12-13T23:55:52.359568+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 80.197 | 373.03 | -0.48% | 0.51x |
| 2 | HYPE/USD | 80.161 | 61.49 | +0.03% | 1.61x |
| 3 | KAS/USD | 75.524 | 0.02408 | -0.12% | 0.09x |
| 4 | UNI/USD | 75.118 | 3.9652 | -0.32% | 3.17x |
| 5 | VVV/USD | 73.167 | 23.413 | +0.06% | 1.49x |
| 6 | NEAR/USD | 63.480 | 2.5095 | +0.26% | 0.16x |
| 7 | ZEC/USD | 62.050 | 722.24 | +0.09% | 3.67x |
| 8 | ETH/USD | 60.902 | 1469.87 | -0.07% | 0.70x |
| 9 | ENA/USD | 59.178 | 0.1009 | +0.20% | 1.16x |
| 10 | SOL/USD | 58.544 | 57.45 | +0.05% | 1.26x |
| 11 | XDG/USD | 42.389 | 0.0478783 | +0.10% | 2.75x |
| 12 | XLM/USD | 42.149 | 0.123308 | +0.12% | 6.71x |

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

- Persisted scans: 4052; predictions: 38852; observations: 2451660.
- Matured sampled outcomes across 1/6/24/48h: 114631; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 974 (sampled only; not a success-rate estimate).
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

**Writer:** 49181059951 · **Generation:** 4052 · **Legacy run:** 49181059951
**Main quote time:** 2026-12-13T23:55:58.823864+00:00 · **Legacy report time:** 2026-12-13T23:56:44.977694+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 3.9652 | 88.52 | -0.32% | 3.17x | STRONG 74/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD | 61.49 | 86.44 | +0.03% | 1.61x | STRONG 78/100 | HIGH 55/100 | Watch |
| 3 | VVV/USD ⭐ | 23.413 | 78.37 | +0.06% | 1.49x | STRONG 84/100 | HIGH 55/100 | Watch |
| 4 | ZEC/USD ⭐ | 722.24 | 77.48 | +0.09% | 3.67x | STRONG 94/100 | HIGH 55/100 | Watch |
| 5 | XMR/USD | 373.03 | 72.95 | -0.48% | 0.51x | WEAK 26/100 | EXTREME 88/100 | Do nothing |
| 6 | KAS/USD | 0.02408 | 65.79 | -0.12% | 0.09x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |
| 7 | ENA/USD ⭐ | 0.1009 | 61.78 | +0.20% | 1.16x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 8 | SOL/USD | 57.45 | 61.41 | +0.05% | 1.26x | MODERATE 56/100 | HIGH 55/100 | Watch |
| 9 | XDG/USD | 0.0478783 | 57.87 | +0.10% | 2.75x | STRONG 74/100 | HIGH 55/100 | Watch |
| 10 | XLM/USD | 0.123308 | 57.74 | +0.12% | 6.71x | STRONG 74/100 | HIGH 55/100 | Watch |
| 11 | ETH/USD | 1469.87 | 57.52 | -0.07% | 0.70x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | NEAR/USD | 2.5095 | 56.34 | +0.26% | 0.16x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.411 | 87.98 | +0.06% | 1.49x | 5165 | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD ⭐ | 722 | 68.18 | +0.09% | 3.67x | 10434 | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | ENA/USD ⭐ | 0.1009 | 67.25 | +0.20% | 1.16x | 1730 | MODERATE 64/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** VVV/USD, ZEC/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
