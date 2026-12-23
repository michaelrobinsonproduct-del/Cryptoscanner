# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T21:44:40.018628+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51444361770
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 915a863ad7475e809cdcafe4cba11868469851e3 (atomic ledger/results publication)
**Ledger generation:** 5199 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 32.009 | 100.115 | 90.897 | +8.28% | +1.63% | 1.11x | 8.5 | 2026-12-23T21:44:31.426616+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 2 | JTO/USD | 0.15857 | 67.820 | 75.199 | +7.62% | +0.14% | 0.19x | 5.0 | 2026-12-23T21:44:31.426616+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.002702 | 65.854 | 59.087 | +2.85% | +0.07% | 1.64x | 7.4 | 2026-12-23T21:44:31.426616+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 4 | VIRTUAL/USD | 0.3091 | 60.050 | 57.419 | +4.53% | +0.45% | 1.04x | 13.0 | 2026-12-23T21:44:31.426616+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | MON/USD | 0.00833 | 58.083 | 62.559 | +4.26% | -0.12% | 0.61x | 12.0 | 2026-12-23T21:44:31.426616+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | ENA/USD | 0.1255 | 57.269 | 64.804 | +3.21% | +0.00% | 0.25x | 8.0 | 2026-12-23T21:44:31.426616+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ONDO/USD | 0.16086 | 52.587 | 53.876 | +2.58% | +0.24% | 0.75x | 10.6 | 2026-12-23T21:44:31.426616+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 8 | TRX/USD | 0.283777 | 46.133 | 41.387 | +0.29% | +0.07% | 1.44x | 1.7 | 2026-12-23T21:44:31.426616+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |
| 9 | TAO/USD | 168.2007 | 45.735 | 54.829 | +0.53% | -0.01% | 0.09x | 7.8 | 2026-12-23T21:44:31.426616+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 90.897 | 32.009 | +1.63% | 1.11x |
| 2 | JTO/USD | 75.199 | 0.15857 | +0.14% | 0.19x |
| 3 | ENA/USD | 64.804 | 0.1255 | +0.00% | 0.25x |
| 4 | MON/USD | 62.559 | 0.00833 | -0.12% | 0.61x |
| 5 | PUMP/USD | 59.087 | 0.002702 | +0.07% | 1.64x |
| 6 | VIRTUAL/USD | 57.419 | 0.3091 | +0.45% | 1.04x |
| 7 | TAO/USD | 54.829 | 168.2007 | -0.01% | 0.09x |
| 8 | ONDO/USD | 53.876 | 0.16086 | +0.24% | 0.75x |
| 9 | TRX/USD | 41.387 | 0.283777 | +0.07% | 1.44x |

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

- Persisted scans: 5199; predictions: 50231; observations: 3139851.
- Matured sampled outcomes across 1/6/24/48h: 148143; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1073 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51444361770 · **Generation:** 5199 · **Legacy run:** 51444361770
**Main quote time:** 2026-12-23T21:44:40.018628+00:00 · **Legacy report time:** 2026-12-23T21:45:27.579307+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 32.009 | 100.12 | +1.63% | 1.11x | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | JTO/USD | 0.15857 | 67.82 | +0.14% | 0.19x | MODERATE 54/100 | VERY_HIGH 75/100 | Watch |
| 3 | PUMP/USD | 0.002702 | 65.85 | +0.07% | 1.64x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 4 | VIRTUAL/USD | 0.3091 | 60.05 | +0.45% | 1.04x | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |
| 5 | MON/USD | 0.00833 | 58.08 | -0.12% | 0.61x | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | ENA/USD | 0.1255 | 57.27 | +0.00% | 0.25x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 7 | ONDO/USD | 0.16086 | 52.59 | +0.24% | 0.75x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 8 | TRX/USD | 0.283777 | 46.13 | +0.07% | 1.44x | MODERATE 58/100 | HIGH 55/100 | Watch |
| 9 | TAO/USD | 168.2007 | 45.74 | -0.01% | 0.09x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 31.928 | 86.03 | +0.96% | 1.28x | 9014 | STRONG 83/100 | HIGH 61/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
