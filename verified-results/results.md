# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T16:03:22.697241+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52994585124
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f3bbcb6a5117f5bad2f5fa50594dae341774554a (atomic ledger/results publication)
**Ledger generation:** 6065 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 69.99 | 92.808 | 93.268 | +5.77% | -0.65% | 1.28x | 4.3 | 2026-12-31T16:03:14.364921+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 1025.75 | 88.661 | 89.982 | +5.38% | -0.19% | 0.96x | 5.4 | 2026-12-31T16:03:14.364921+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 3 | STRK/USD | 0.07778 | 78.230 | 88.428 | +5.69% | -1.35% | 0.65x | 12.9 | 2026-12-31T16:03:14.364921+00:00 | Not calibrated | WEAK 39/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | ACU/USD | 0.1115 | 77.204 | 63.711 | +6.09% | +0.89% | 1.90x | 27.0 | 2026-12-31T16:03:14.364921+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | ATOM/USD | 0.9612 | 74.925 | 61.115 | +4.96% | -0.24% | 3.89x | 12.5 | 2026-12-31T16:03:14.364921+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.003592 | 63.739 | 67.019 | +3.16% | -0.22% | 0.78x | 11.2 | 2026-12-31T16:03:14.364921+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 7 | ETH/USD | 1610.36 | 61.528 | 60.384 | +0.99% | -0.81% | 1.52x | 3.1 | 2026-12-31T16:03:14.364921+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 8 | LTC/USD | 40.34 | 55.011 | 54.416 | +0.45% | -0.96% | 1.54x | 7.4 | 2026-12-31T16:03:14.364921+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 9 | AUD/USD | 0.64923 | 54.490 | 39.290 | +0.32% | +0.04% | 5.92x | 0.9 | 2026-12-31T16:03:14.364921+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 10 | QNT/USD | 113.87 | 54.174 | 40.617 | +0.45% | -0.29% | 24.66x | 11.4 | 2026-12-31T16:03:14.364921+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.562 | 54.015 | 54.052 | +0.51% | +0.53% | 0.73x | 9.0 | 2026-12-31T16:03:14.364921+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | PAXG/USD | 3544.48 | 43.140 | 48.940 | +1.07% | -0.23% | 0.54x | 1.5 | 2026-12-31T16:03:14.364921+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 93.268 | 69.99 | -0.65% | 1.28x |
| 2 | ZEC/USD | 89.982 | 1025.75 | -0.19% | 0.96x |
| 3 | STRK/USD | 88.428 | 0.07778 | -1.35% | 0.65x |
| 4 | PUMP/USD | 67.019 | 0.003592 | -0.22% | 0.78x |
| 5 | ACU/USD | 63.711 | 0.1115 | +0.89% | 1.90x |
| 6 | ATOM/USD | 61.115 | 0.9612 | -0.24% | 3.89x |
| 7 | ETH/USD | 60.384 | 1610.36 | -0.81% | 1.52x |
| 8 | LTC/USD | 54.416 | 40.34 | -0.96% | 1.54x |
| 9 | NEAR/USD | 54.052 | 2.562 | +0.53% | 0.73x |
| 10 | PAXG/USD | 48.940 | 3544.48 | -0.23% | 0.54x |
| 11 | QNT/USD | 40.617 | 113.87 | -0.29% | 24.66x |
| 12 | AUD/USD | 39.290 | 0.64923 | +0.04% | 5.92x |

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

- Persisted scans: 6065; predictions: 58800; observations: 3662868.
- Matured sampled outcomes across 1/6/24/48h: 181135; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1274 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52994585124 · **Generation:** 6065 · **Legacy run:** 52994585124
**Main quote time:** 2026-12-31T16:03:22.697241+00:00 · **Legacy report time:** 2026-12-31T16:04:00.959526+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 69.99 | 92.81 | -0.65% | 1.28x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 1025.75 | 88.66 | -0.19% | 0.96x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 3 | STRK/USD | 0.07778 | 78.23 | -1.35% | 0.65x | WEAK 39/100 | EXTREME 86/100 | Do nothing |
| 4 | ACU/USD ⭐ | 0.1115 | 77.20 | +0.89% | 1.90x | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 5 | ATOM/USD | 0.9612 | 74.92 | -0.24% | 3.89x | MODERATE 62/100 | VERY_HIGH 72/100 | Watch |
| 6 | PUMP/USD | 0.003592 | 63.74 | -0.22% | 0.78x | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing |
| 7 | ETH/USD | 1610.36 | 61.53 | -0.81% | 1.52x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 8 | LTC/USD | 40.34 | 55.01 | -0.96% | 1.54x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 9 | AUD/USD | 0.64923 | 54.49 | +0.04% | 5.92x | STRONG 72/100 | HIGH 55/100 | Watch |
| 10 | QNT/USD | 113.87 | 54.17 | -0.29% | 24.66x | MODERATE 52/100 | HIGH 67/100 | Watch |
| 11 | NEAR/USD | 2.562 | 54.02 | +0.53% | 0.73x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | PAXG/USD | 3544.48 | 43.14 | -0.23% | 0.54x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ACU/USD ⭐ | 0.1091 | 76.64 | +0.89% | 1.90x | 13111 | STRONG 88/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** ACU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
