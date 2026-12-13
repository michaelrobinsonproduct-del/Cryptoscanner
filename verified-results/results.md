# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T19:15:59.606062+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49151378918
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 66b1dbd226eb247ee805892cae1f472213a5668f (atomic ledger/results publication)
**Ledger generation:** 4033 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.25 | 90.453 | 77.324 | +3.31% | -0.37% | 3.35x | 1.6 | 2026-12-13T19:15:53.030683+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 23.345 | 65.864 | 70.232 | +4.84% | +0.08% | 0.52x | 7.7 | 2026-12-13T19:15:53.030683+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | UNI/USD | 3.9693 | 64.719 | 72.019 | +4.83% | -0.02% | 0.28x | 5.3 | 2026-12-13T19:15:53.030683+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | XRP/USD | 0.78909 | 63.979 | 65.284 | +1.53% | +0.04% | 0.85x | 0.9 | 2026-12-13T19:15:53.030683+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ETH/USD | 1474.63 | 59.372 | 63.188 | +1.17% | -0.13% | 0.68x | 0.1 | 2026-12-13T19:15:53.030683+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ZEC/USD | 725.97 | 58.768 | 64.887 | +1.68% | +0.19% | 0.30x | 3.7 | 2026-12-13T19:15:53.030683+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.5061 | 56.774 | 62.117 | +1.33% | -0.21% | 0.57x | 4.4 | 2026-12-13T19:15:53.030683+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | SOL/USD | 57.81 | 56.028 | 62.963 | +1.26% | +0.14% | 0.24x | 1.7 | 2026-12-13T19:15:53.030683+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TAO/USD | 148.4488 | 54.839 | 43.831 | +0.46% | -0.28% | 2.24x | 5.5 | 2026-12-13T19:15:53.030683+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XBT/USD | 47922.3 | 53.783 | 59.689 | +0.67% | -0.07% | 0.45x | 0.0 | 2026-12-13T19:15:53.030683+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XLM/USD | 0.123909 | 51.403 | 47.849 | +0.81% | +0.09% | 1.31x | 1.0 | 2026-12-13T19:15:53.030683+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0480527 | 49.121 | 45.523 | +1.04% | +0.01% | 1.35x | 0.6 | 2026-12-13T19:15:53.030683+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 77.324 | 61.25 | -0.37% | 3.35x |
| 2 | UNI/USD | 72.019 | 3.9693 | -0.02% | 0.28x |
| 3 | VVV/USD | 70.232 | 23.345 | +0.08% | 0.52x |
| 4 | XRP/USD | 65.284 | 0.78909 | +0.04% | 0.85x |
| 5 | ZEC/USD | 64.887 | 725.97 | +0.19% | 0.30x |
| 6 | ETH/USD | 63.188 | 1474.63 | -0.13% | 0.68x |
| 7 | SOL/USD | 62.963 | 57.81 | +0.14% | 0.24x |
| 8 | NEAR/USD | 62.117 | 2.5061 | -0.21% | 0.57x |
| 9 | XBT/USD | 59.689 | 47922.3 | -0.07% | 0.45x |
| 10 | XLM/USD | 47.849 | 0.123909 | +0.09% | 1.31x |
| 11 | XDG/USD | 45.523 | 0.0480527 | +0.01% | 1.35x |
| 12 | TAO/USD | 43.831 | 148.4488 | -0.28% | 2.24x |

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

- Persisted scans: 4033; predictions: 38624; observations: 2440222.
- Matured sampled outcomes across 1/6/24/48h: 113683; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 968 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49151378918 · **Generation:** 4033 · **Legacy run:** 49151378918
**Main quote time:** 2026-12-13T19:15:59.606062+00:00 · **Legacy report time:** 2026-12-13T19:16:44.690628+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 61.25 | 90.45 | -0.37% | 3.35x | STRONG 75/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 23.345 | 65.86 | +0.08% | 0.52x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 3 | UNI/USD | 3.9693 | 64.72 | -0.02% | 0.28x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 4 | XRP/USD | 0.78909 | 63.98 | +0.04% | 0.85x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 5 | ETH/USD | 1474.63 | 59.37 | -0.13% | 0.68x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 6 | ZEC/USD | 725.97 | 58.77 | +0.19% | 0.30x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 7 | NEAR/USD | 2.5061 | 56.77 | -0.21% | 0.57x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | SOL/USD | 57.81 | 56.03 | +0.14% | 0.24x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 9 | TAO/USD | 148.4488 | 54.84 | -0.28% | 2.24x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 10 | XBT/USD | 47922.3 | 53.78 | -0.07% | 0.45x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XLM/USD | 0.123909 | 51.40 | +0.09% | 1.31x | MODERATE 61/100 | HIGH 55/100 | Watch |
| 12 | XDG/USD | 0.0480527 | 49.12 | +0.01% | 1.35x | MODERATE 60/100 | HIGH 55/100 | Watch |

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
