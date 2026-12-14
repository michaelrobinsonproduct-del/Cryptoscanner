# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T16:02:15.617705+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49328857559
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 491c2caa1f7bfab83786460bd0302d3f4ae5a14c (atomic ledger/results publication)
**Ledger generation:** 4129 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 155.5614 | 82.936 | 86.540 | +4.92% | -1.44% | 1.36x | 5.7 | 2026-12-14T16:02:06.069936+00:00 | Not calibrated | MODERATE 61/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | MON/USD | 0.00754 | 77.223 | 72.223 | +11.54% | -0.26% | 1.63x | 26.6 | 2026-12-14T16:02:06.069936+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.7775 | 56.124 | 64.850 | +6.11% | -0.86% | 0.56x | 24.4 | 2026-12-14T16:02:06.069936+00:00 | Not calibrated | WEAK 23/100 | EXTREME 93/100 | Do nothing | WATCH |
| 4 | XPL/USD | 0.02664 | 55.941 | 41.253 | +1.33% | +1.49% | 1.72x | 3.8 | 2026-12-14T16:02:06.069936+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 5 | HYPE/USD | 62.21 | 52.920 | 61.245 | +1.24% | -0.43% | 0.38x | 4.8 | 2026-12-14T16:02:06.069936+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | UNI/USD | 3.9864 | 50.150 | 42.105 | +0.77% | -0.42% | 2.01x | 7.5 | 2026-12-14T16:02:06.069936+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ARB/USD | 0.1016 | 46.131 | 50.648 | +2.94% | -0.68% | 0.89x | 9.8 | 2026-12-14T16:02:06.069936+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 8 | WLD/USD | 0.2076 | 44.627 | 34.212 | +0.48% | -0.43% | 2.26x | 4.8 | 2026-12-14T16:02:06.069936+00:00 | Not calibrated | MODERATE 52/100 | HIGH 66/100 | Watch | WATCH |
| 9 | PUMP/USD | 0.002476 | 44.102 | 47.195 | +2.44% | -0.44% | 0.91x | 8.1 | 2026-12-14T16:02:06.069936+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | MORPHO/USD | 1.35483 | 36.277 | 48.716 | +3.38% | -0.80% | 0.16x | 12.1 | 2026-12-14T16:02:06.069936+00:00 | Not calibrated | WEAK 18/100 | EXTREME 94/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.278987 | 34.521 | 42.708 | +1.01% | +0.07% | 0.14x | 1.8 | 2026-12-14T16:02:06.069936+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | TIA/USD | 0.2398 | 34.354 | 41.534 | +1.91% | -0.83% | 0.70x | 8.3 | 2026-12-14T16:02:06.069936+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 86.540 | 155.5614 | -1.44% | 1.36x |
| 2 | MON/USD | 72.223 | 0.00754 | -0.26% | 1.63x |
| 3 | TRUMP/USD | 64.850 | 0.7775 | -0.86% | 0.56x |
| 4 | HYPE/USD | 61.245 | 62.21 | -0.43% | 0.38x |
| 5 | ARB/USD | 50.648 | 0.1016 | -0.68% | 0.89x |
| 6 | MORPHO/USD | 48.716 | 1.35483 | -0.80% | 0.16x |
| 7 | PUMP/USD | 47.195 | 0.002476 | -0.44% | 0.91x |
| 8 | TRX/USD | 42.708 | 0.278987 | +0.07% | 0.14x |
| 9 | UNI/USD | 42.105 | 3.9864 | -0.42% | 2.01x |
| 10 | TIA/USD | 41.534 | 0.2398 | -0.83% | 0.70x |
| 11 | XPL/USD | 41.253 | 0.02664 | +1.49% | 1.72x |
| 12 | WLD/USD | 34.212 | 0.2076 | -0.43% | 2.26x |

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

- Persisted scans: 4129; predictions: 39720; observations: 2498013.
- Matured sampled outcomes across 1/6/24/48h: 117888; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49328857559 · **Generation:** 4129 · **Legacy run:** 49328857559
**Main quote time:** 2026-12-14T16:02:15.617705+00:00 · **Legacy report time:** 2026-12-14T16:03:07.258970+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 155.5614 | 82.94 | -1.44% | 1.36x | MODERATE 61/100 | HIGH 65/100 | Do nothing |
| 2 | MON/USD | 0.00754 | 77.22 | -0.26% | 1.63x | MODERATE 49/100 | VERY_HIGH 73/100 | Watch |
| 3 | TRUMP/USD | 0.7775 | 56.12 | -0.86% | 0.56x | WEAK 23/100 | EXTREME 93/100 | Do nothing |
| 4 | XPL/USD | 0.02664 | 55.94 | +1.49% | 1.72x | STRONG 73/100 | HIGH 60/100 | Watch |
| 5 | HYPE/USD | 62.21 | 52.92 | -0.43% | 0.38x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | UNI/USD | 3.9864 | 50.15 | -0.42% | 2.01x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 7 | ARB/USD | 0.1016 | 46.13 | -0.68% | 0.89x | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing |
| 8 | WLD/USD | 0.2076 | 44.63 | -0.43% | 2.26x | MODERATE 52/100 | HIGH 66/100 | Watch |
| 9 | PUMP/USD | 0.002476 | 44.10 | -0.44% | 0.91x | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | MORPHO/USD | 1.35483 | 36.28 | -0.80% | 0.16x | WEAK 18/100 | EXTREME 94/100 | Do nothing |
| 11 | TRX/USD | 0.278987 | 34.52 | +0.07% | 0.14x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |
| 12 | TIA/USD | 0.2398 | 34.35 | -0.83% | 0.70x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |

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
