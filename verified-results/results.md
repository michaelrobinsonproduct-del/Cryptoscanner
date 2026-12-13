# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T06:55:29.781839+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49078601782
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 436245da3514828451bcbb2e8082006321567114 (atomic ledger/results publication)
**Ledger generation:** 3980 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.0301 | 101.398 | 84.543 | +6.43% | +0.37% | 4.81x | 6.0 | 2026-12-13T06:55:22.346003+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.002494 | 86.399 | 70.797 | +5.95% | +0.12% | 2.71x | 12.0 | 2026-12-13T06:55:22.346003+00:00 | Not calibrated | STRONG 83/100 | HIGH 66/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1012 | 83.214 | 64.731 | +4.33% | +0.70% | 3.61x | 9.9 | 2026-12-13T06:55:22.346003+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | HYPE/USD | 61.9 | 80.419 | 83.391 | +4.40% | +0.36% | 0.52x | 4.8 | 2026-12-13T06:55:22.346003+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | VVV/USD | 23.45 | 79.112 | 70.341 | +5.31% | -0.03% | 1.89x | 9.8 | 2026-12-13T06:55:22.346003+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.531 | 75.794 | 69.778 | +2.34% | +0.27% | 1.46x | 3.2 | 2026-12-13T06:55:22.346003+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 7 | KAS/USD | 0.02376 | 68.987 | 71.656 | +6.64% | -1.12% | 1.29x | 21.1 | 2026-12-13T06:55:22.346003+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 8 | XLM/USD | 0.124649 | 64.264 | 49.370 | +1.41% | +0.07% | 2.45x | 1.4 | 2026-12-13T06:55:22.346003+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ZEC/USD | 730.4 | 63.997 | 68.761 | +2.30% | +0.49% | 0.28x | 4.7 | 2026-12-13T06:55:22.346003+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ETH/USD | 1486.51 | 63.289 | 68.894 | +1.99% | -0.20% | 0.54x | 0.1 | 2026-12-13T06:55:22.346003+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SOL/USD | 58.02 | 62.520 | 64.680 | +1.63% | -0.02% | 0.79x | 3.4 | 2026-12-13T06:55:22.346003+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XBT/USD | 48357.8 | 60.213 | 66.093 | +1.59% | -0.25% | 0.53x | 0.0 | 2026-12-13T06:55:22.346003+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | UNI/USD | 84.543 | 4.0301 | +0.37% | 4.81x |
| 2 | HYPE/USD | 83.391 | 61.9 | +0.36% | 0.52x |
| 3 | KAS/USD | 71.656 | 0.02376 | -1.12% | 1.29x |
| 4 | PUMP/USD | 70.797 | 0.002494 | +0.12% | 2.71x |
| 5 | VVV/USD | 70.341 | 23.45 | -0.03% | 1.89x |
| 6 | NEAR/USD | 69.778 | 2.531 | +0.27% | 1.46x |
| 7 | ETH/USD | 68.894 | 1486.51 | -0.20% | 0.54x |
| 8 | ZEC/USD | 68.761 | 730.4 | +0.49% | 0.28x |
| 9 | XBT/USD | 66.093 | 48357.8 | -0.25% | 0.53x |
| 10 | ENA/USD | 64.731 | 0.1012 | +0.70% | 3.61x |
| 11 | SOL/USD | 64.680 | 58.02 | -0.02% | 0.79x |
| 12 | XLM/USD | 49.370 | 0.124649 | +0.07% | 2.45x |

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

- Persisted scans: 3980; predictions: 37988; observations: 2408316.
- Matured sampled outcomes across 1/6/24/48h: 111091; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 910 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49078601782 · **Generation:** 3980 · **Legacy run:** 49078601782
**Main quote time:** 2026-12-13T06:55:29.781839+00:00 · **Legacy report time:** 2026-12-13T06:56:10.429754+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.0301 | 101.40 | +0.37% | 4.81x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD | 0.002494 | 86.40 | +0.12% | 2.71x | STRONG 83/100 | HIGH 66/100 | Watch |
| 3 | ENA/USD ⭐ | 0.1012 | 83.21 | +0.70% | 3.61x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD | 61.9 | 80.42 | +0.36% | 0.52x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 5 | VVV/USD | 23.45 | 79.11 | -0.03% | 1.89x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 6 | NEAR/USD ⭐ | 2.531 | 75.79 | +0.27% | 1.46x | STRONG 93/100 | HIGH 55/100 | Watch |
| 7 | KAS/USD | 0.02376 | 68.99 | -1.12% | 1.29x | WEAK 34/100 | VERY_HIGH 77/100 | Do nothing |
| 8 | XLM/USD | 0.124649 | 64.26 | +0.07% | 2.45x | STRONG 77/100 | HIGH 55/100 | Watch |
| 9 | ZEC/USD | 730.4 | 64.00 | +0.49% | 0.28x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 10 | ETH/USD | 1486.51 | 63.29 | -0.20% | 0.54x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 11 | SOL/USD | 58.02 | 62.52 | -0.02% | 0.79x | WEAK 36/100 | HIGH 68/100 | Watch |
| 12 | XBT/USD | 48357.8 | 60.21 | -0.25% | 0.53x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.0296 | 90.21 | +0.37% | 4.81x | 7889 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1012 | 83.28 | +0.70% | 3.61x | 2348 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.531 | 76.40 | +0.27% | 1.46x | 8935 | STRONG 93/100 | HIGH 55/100 | Watch |

**Same-run overlap:** UNI/USD, ENA/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
