# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T01:40:31.309678+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49051814129
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 81b50a882297005c5537b9d517404ca1eea10d5c (atomic ledger/results publication)
**Ledger generation:** 3957 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.78146 | 66.435 | 58.791 | +0.55% | -0.04% | 1.78x | 0.1 | 2026-12-13T01:40:23.331344+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 47781.9 | 64.932 | 57.625 | +0.38% | -0.01% | 1.74x | 0.0 | 2026-12-13T01:40:23.331344+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XLM/USD | 0.123298 | 56.455 | 40.866 | +0.31% | +0.12% | 4.70x | 1.7 | 2026-12-13T01:40:23.331344+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ETH/USD | 1464.34 | 56.223 | 58.246 | +0.47% | -0.00% | 0.80x | 0.1 | 2026-12-13T01:40:23.331344+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | LTC/USD | 40.22 | 54.785 | 59.188 | +0.95% | -0.07% | 0.60x | 5.0 | 2026-12-13T01:40:23.331344+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | XMR/USD | 347.23 | 53.377 | 54.020 | +0.79% | +0.10% | 0.88x | 13.0 | 2026-12-13T01:40:23.331344+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ZEC/USD | 721.77 | 53.071 | 60.826 | +1.09% | -0.27% | 0.36x | 3.6 | 2026-12-13T01:40:23.331344+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | SOL/USD | 57.31 | 52.398 | 56.825 | +0.39% | -0.16% | 0.64x | 1.7 | 2026-12-13T01:40:23.331344+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | DOT/USD | 0.5436 | 51.897 | 38.181 | +1.02% | -0.26% | 10.38x | 1.8 | 2026-12-13T01:40:23.331344+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 10 | BNB/USD | 451.37 | 51.650 | 36.849 | +0.36% | -0.04% | 29.77x | 2.2 | 2026-12-13T01:40:23.331344+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 11 | TAO/USD | 148.5173 | 41.913 | 45.727 | +0.51% | -0.15% | 0.69x | 3.7 | 2026-12-13T01:40:23.331344+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | BLESS/USD | 0.013964 | 40.414 | 61.737 | +7.39% | -2.73% | 0.23x | 32.3 | 2026-12-13T01:40:23.331344+00:00 | Not calibrated | WEAK 15/100 | EXTREME 97/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | BLESS/USD | 61.737 | 0.013964 | -2.73% | 0.23x |
| 2 | ZEC/USD | 60.826 | 721.77 | -0.27% | 0.36x |
| 3 | LTC/USD | 59.188 | 40.22 | -0.07% | 0.60x |
| 4 | XRP/USD | 58.791 | 0.78146 | -0.04% | 1.78x |
| 5 | ETH/USD | 58.246 | 1464.34 | -0.00% | 0.80x |
| 6 | XBT/USD | 57.625 | 47781.9 | -0.01% | 1.74x |
| 7 | SOL/USD | 56.825 | 57.31 | -0.16% | 0.64x |
| 8 | XMR/USD | 54.020 | 347.23 | +0.10% | 0.88x |
| 9 | TAO/USD | 45.727 | 148.5173 | -0.15% | 0.69x |
| 10 | XLM/USD | 40.866 | 0.123298 | +0.12% | 4.70x |
| 11 | DOT/USD | 38.181 | 0.5436 | -0.26% | 10.38x |
| 12 | BNB/USD | 36.849 | 451.37 | -0.04% | 29.77x |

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

- Persisted scans: 3957; predictions: 37712; observations: 2394470.
- Matured sampled outcomes across 1/6/24/48h: 109963; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 887 (sampled only; not a success-rate estimate).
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

**Writer:** 49051814129 · **Generation:** 3957 · **Legacy run:** 49051814129
**Main quote time:** 2026-12-13T01:40:31.309678+00:00 · **Legacy report time:** 2026-12-13T01:41:13.206138+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD | 0.78146 | 66.44 | -0.04% | 1.78x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD | 47781.9 | 64.93 | -0.01% | 1.74x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 3 | XLM/USD | 0.123298 | 56.45 | +0.12% | 4.70x | STRONG 73/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD | 1464.34 | 56.22 | -0.00% | 0.80x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 5 | LTC/USD | 40.22 | 54.78 | -0.07% | 0.60x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | XMR/USD | 347.23 | 53.38 | +0.10% | 0.88x | WEAK 42/100 | HIGH 68/100 | Watch |
| 7 | ZEC/USD | 721.77 | 53.07 | -0.27% | 0.36x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | SOL/USD | 57.31 | 52.40 | -0.16% | 0.64x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | DOT/USD | 0.5436 | 51.90 | -0.26% | 10.38x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 10 | BNB/USD | 451.37 | 51.65 | -0.04% | 29.77x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 11 | TAO/USD | 148.5173 | 41.91 | -0.15% | 0.69x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | BLESS/USD | 0.013964 | 40.41 | -2.73% | 0.23x | WEAK 15/100 | EXTREME 97/100 | Do nothing |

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
