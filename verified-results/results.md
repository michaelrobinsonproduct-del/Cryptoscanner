# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T15:12:53.806021+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51091664775
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** eedaf998b26cd8a46a719528c935a2a48b7292e5 (atomic ledger/results publication)
**Ledger generation:** 5033 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 590; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10198 | 107.370 | 95.105 | +5.80% | -0.55% | 4.53x | 1.0 | 2026-12-22T15:12:45.016428+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CC/USD | 0.08235 | 69.282 | 54.221 | +2.60% | +0.01% | 3.98x | 6.1 | 2026-12-22T15:12:45.016428+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XBT/USD | 45472.6 | 64.121 | 62.375 | +1.06% | +0.34% | 1.00x | 0.0 | 2026-12-22T15:12:45.016428+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 4 | VVV/USD | 29.326 | 64.013 | 50.660 | +0.75% | +0.92% | 1.88x | 8.9 | 2026-12-22T15:12:45.016428+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 5 | HYPE/USD | 65.51 | 63.835 | 57.126 | +0.52% | +0.23% | 1.56x | 3.1 | 2026-12-22T15:12:45.016428+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ONDO/USD | 0.15145 | 61.823 | 65.594 | +2.55% | -0.14% | 0.69x | 14.6 | 2026-12-22T15:12:45.016428+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 7 | TRX/USD | 0.278817 | 54.728 | 49.709 | +0.49% | +0.06% | 1.47x | 1.3 | 2026-12-22T15:12:45.016428+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 8 | FOLD/USD | 0.02434 | 53.781 | 54.963 | +4.55% | +0.00% | 0.88x | 16.5 | 2026-12-22T15:12:45.016428+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.4397 | 51.894 | 42.788 | +1.45% | +1.77% | 1.03x | 6.2 | 2026-12-22T15:12:45.016428+00:00 | Not calibrated | MODERATE 61/100 | HIGH 67/100 | Watch | WATCH |
| 10 | LTC/USD | 42.07 | 49.174 | 53.968 | +0.98% | -0.05% | 0.54x | 2.4 | 2026-12-22T15:12:45.016428+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | DGAI/USD | 0.72932 | 48.514 | 50.520 | +3.53% | -0.18% | 0.89x | 34.9 | 2026-12-22T15:12:45.016428+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 12 | CAP/USD | 0.097692 | 41.385 | 45.849 | +2.29% | -0.41% | 0.76x | 6.1 | 2026-12-22T15:12:45.016428+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.105 | 0.10198 | -0.55% | 4.53x |
| 2 | ONDO/USD | 65.594 | 0.15145 | -0.14% | 0.69x |
| 3 | XBT/USD | 62.375 | 45472.6 | +0.34% | 1.00x |
| 4 | HYPE/USD | 57.126 | 65.51 | +0.23% | 1.56x |
| 5 | FOLD/USD | 54.963 | 0.02434 | +0.00% | 0.88x |
| 6 | CC/USD | 54.221 | 0.08235 | +0.01% | 3.98x |
| 7 | LTC/USD | 53.968 | 42.07 | -0.05% | 0.54x |
| 8 | VVV/USD | 50.660 | 29.326 | +0.92% | 1.88x |
| 9 | DGAI/USD | 50.520 | 0.72932 | -0.18% | 0.89x |
| 10 | TRX/USD | 49.709 | 0.278817 | +0.06% | 1.47x |
| 11 | CAP/USD | 45.849 | 0.097692 | -0.41% | 0.76x |
| 12 | PEARL/USD | 42.788 | 1.4397 | +1.77% | 1.03x |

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

- Persisted scans: 5033; predictions: 49041; observations: 3040440.
- Matured sampled outcomes across 1/6/24/48h: 143447; gap abstentions: 49008. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1002 (sampled only; not a success-rate estimate).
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

**Writer:** 51091664775 · **Generation:** 5033 · **Legacy run:** 51091664775
**Main quote time:** 2026-12-22T15:12:53.806021+00:00 · **Legacy report time:** 2026-12-22T15:13:31.620000+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10198 | 107.37 | -0.55% | 4.53x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | CC/USD | 0.08235 | 69.28 | +0.01% | 3.98x | STRONG 80/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD ⭐ | 45472.6 | 64.12 | +0.34% | 1.00x | STRONG 77/100 | HIGH 62/100 | Watch |
| 4 | VVV/USD | 29.326 | 64.01 | +0.92% | 1.88x | STRONG 77/100 | HIGH 55/100 | Watch |
| 5 | HYPE/USD ⭐ | 65.51 | 63.84 | +0.23% | 1.56x | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 6 | ONDO/USD | 0.15145 | 61.82 | -0.14% | 0.69x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |
| 7 | TRX/USD | 0.278817 | 54.73 | +0.06% | 1.47x | MODERATE 62/100 | HIGH 55/100 | Watch |
| 8 | FOLD/USD | 0.02434 | 53.78 | +0.00% | 0.88x | WEAK 42/100 | VERY_HIGH 80/100 | Watch |
| 9 | PEARL/USD ⭐ | 1.4397 | 51.89 | +1.77% | 1.03x | STRONG 71/100 | HIGH 67/100 | Watch |
| 10 | LTC/USD | 42.07 | 49.17 | -0.05% | 0.54x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | DGAI/USD | 0.72932 | 48.51 | -0.18% | 0.89x | WEAK 19/100 | VERY_HIGH 80/100 | Do nothing |
| 12 | CAP/USD | 0.097692 | 41.38 | -0.41% | 0.76x | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 45395.2 | 63.59 | +0.34% | 1.00x | 154136 | STRONG 77/100 | HIGH 62/100 | Watch |
| 2 | HYPE/USD ⭐ | 65.5 | 57.94 | +0.23% | 1.56x | 12127 | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 3 | PEARL/USD ⭐ | 1.4418 | 55.35 | +1.77% | 1.03x | 6449 | STRONG 73/100 | HIGH 67/100 | Watch |

**Same-run overlap:** XBT/USD, HYPE/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
