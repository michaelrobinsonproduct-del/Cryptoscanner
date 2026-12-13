# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T05:45:36.750122+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49072705993
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 565ee4a4d683363e74e8ebb836ab13277758a7b1 (atomic ledger/results publication)
**Ledger generation:** 3975 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.0518 | 98.121 | 84.068 | +7.01% | -0.19% | 7.32x | 4.4 | 2026-12-13T05:45:31.296648+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 23.499 | 85.648 | 73.467 | +5.53% | +0.44% | 2.00x | 4.7 | 2026-12-13T05:45:31.296648+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 2.5284 | 74.773 | 67.553 | +2.23% | -0.33% | 1.89x | 4.4 | 2026-12-13T05:45:31.296648+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 61.26 | 69.392 | 76.014 | +3.32% | -0.07% | 0.37x | 1.6 | 2026-12-13T05:45:31.296648+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ETH/USD | 1487.83 | 62.901 | 69.528 | +2.08% | +0.22% | 0.23x | 0.1 | 2026-12-13T05:45:31.296648+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XBT/USD | 48476.4 | 61.967 | 67.838 | +1.84% | +0.14% | 0.34x | 0.0 | 2026-12-13T05:45:31.296648+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ZEC/USD | 730.34 | 59.332 | 68.084 | +2.29% | -0.47% | 0.36x | 5.9 | 2026-12-13T05:45:31.296648+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | TNSR/USD | 0.01743 | 59.200 | 67.896 | +9.14% | -0.40% | 0.33x | 17.3 | 2026-12-13T05:45:31.296648+00:00 | Not calibrated | WEAK 30/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | XRP/USD | 0.79059 | 58.962 | 66.888 | +1.73% | +0.14% | 0.14x | 0.4 | 2026-12-13T05:45:31.296648+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SOL/USD | 58.12 | 57.695 | 66.769 | +1.80% | -0.33% | 0.26x | 1.7 | 2026-12-13T05:45:31.296648+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XDG/USD | 0.0485981 | 52.925 | 54.059 | +2.19% | +0.01% | 0.88x | 0.3 | 2026-12-13T05:45:31.296648+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |
| 12 | LINK/USD | 7.27318 | 52.336 | 59.203 | +2.05% | -0.02% | 0.33x | 1.9 | 2026-12-13T05:45:31.296648+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | UNI/USD | 84.068 | 4.0518 | -0.19% | 7.32x |
| 2 | HYPE/USD | 76.014 | 61.26 | -0.07% | 0.37x |
| 3 | VVV/USD | 73.467 | 23.499 | +0.44% | 2.00x |
| 4 | ETH/USD | 69.528 | 1487.83 | +0.22% | 0.23x |
| 5 | ZEC/USD | 68.084 | 730.34 | -0.47% | 0.36x |
| 6 | TNSR/USD | 67.896 | 0.01743 | -0.40% | 0.33x |
| 7 | XBT/USD | 67.838 | 48476.4 | +0.14% | 0.34x |
| 8 | NEAR/USD | 67.553 | 2.5284 | -0.33% | 1.89x |
| 9 | XRP/USD | 66.888 | 0.79059 | +0.14% | 0.14x |
| 10 | SOL/USD | 66.769 | 58.12 | -0.33% | 0.26x |
| 11 | LINK/USD | 59.203 | 7.27318 | -0.02% | 0.33x |
| 12 | XDG/USD | 54.059 | 0.0485981 | +0.01% | 0.88x |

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

- Persisted scans: 3975; predictions: 37928; observations: 2405306.
- Matured sampled outcomes across 1/6/24/48h: 110863; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 901 (sampled only; not a success-rate estimate).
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

**Writer:** 49072705993 · **Generation:** 3975 · **Legacy run:** 49072705993
**Main quote time:** 2026-12-13T05:45:36.750122+00:00 · **Legacy report time:** 2026-12-13T05:46:15.002682+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 4.0518 | 98.12 | -0.19% | 7.32x | STRONG 79/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD ⭐ | 23.499 | 85.65 | +0.44% | 2.00x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD | 2.5284 | 74.77 | -0.33% | 1.89x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 61.26 | 69.39 | -0.07% | 0.37x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 5 | ETH/USD | 1487.83 | 62.90 | +0.22% | 0.23x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 6 | XBT/USD | 48476.4 | 61.97 | +0.14% | 0.34x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 7 | ZEC/USD | 730.34 | 59.33 | -0.47% | 0.36x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 8 | TNSR/USD | 0.01743 | 59.20 | -0.40% | 0.33x | WEAK 30/100 | EXTREME 94/100 | Do nothing |
| 9 | XRP/USD | 0.79059 | 58.96 | +0.14% | 0.14x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 10 | SOL/USD | 58.12 | 57.70 | -0.33% | 0.26x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XDG/USD | 0.0485981 | 52.92 | +0.01% | 0.88x | MODERATE 46/100 | HIGH 62/100 | Watch |
| 12 | LINK/USD | 7.27318 | 52.34 | -0.02% | 0.33x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.473 | 83.50 | +0.44% | 2.00x | 3915 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 2 | DGAI/USD | 0.8553 | 76.20 | +0.84% | 1.13x | 36048 | STRONG 73/100 | HIGH 62/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
