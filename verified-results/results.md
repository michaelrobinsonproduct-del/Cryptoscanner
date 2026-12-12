# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T17:10:32.647404+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49001451999
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 558111db2eedeadf57469ed96ffe6d91217ae1bc (atomic ledger/results publication)
**Ledger generation:** 3921 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 47865.4 | 80.079 | 68.901 | +1.99% | -0.29% | 2.26x | 0.0 | 2026-12-12T17:10:26.138241+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | DGAI/USD | 0.83939 | 78.700 | 76.730 | +9.29% | +0.20% | 1.10x | 26.0 | 2026-12-12T17:10:26.138241+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | ETH/USD | 1463.19 | 74.788 | 60.620 | +0.99% | -0.17% | 3.46x | 2.7 | 2026-12-12T17:10:26.138241+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LTC/USD | 39.39 | 74.532 | 65.679 | +1.89% | -0.58% | 2.18x | 5.1 | 2026-12-12T17:10:26.138241+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 5 | FLR/USD | 0.004305 | 71.879 | 68.305 | +7.28% | +0.51% | 1.10x | 16.3 | 2026-12-12T17:10:26.138241+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | ENA/USD | 0.0994 | 69.190 | 61.402 | +3.22% | +0.00% | 1.78x | 10.1 | 2026-12-12T17:10:26.138241+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XRP/USD | 0.78415 | 62.991 | 62.949 | +1.30% | -0.28% | 1.14x | 2.3 | 2026-12-12T17:10:26.138241+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 8 | TRX/USD | 0.272073 | 62.161 | 47.935 | +1.65% | -0.15% | 3.69x | 1.7 | 2026-12-12T17:10:26.138241+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SOL/USD | 57.82 | 58.170 | 58.880 | +0.93% | -0.29% | 1.08x | 5.2 | 2026-12-12T17:10:26.138241+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0477954 | 56.512 | 42.993 | +1.09% | -0.30% | 6.54x | 3.9 | 2026-12-12T17:10:26.138241+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 11 | LIGHTER/USD | 1.973 | 56.117 | 56.320 | +5.06% | -0.95% | 1.46x | 20.3 | 2026-12-12T17:10:26.138241+00:00 | Not calibrated | WEAK 38/100 | EXTREME 85/100 | Do nothing | WATCH |
| 12 | ZEC/USD | 731.53 | 55.491 | 66.169 | +2.04% | -0.23% | 0.05x | 6.2 | 2026-12-12T17:10:26.138241+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 76.730 | 0.83939 | +0.20% | 1.10x |
| 2 | XBT/USD | 68.901 | 47865.4 | -0.29% | 2.26x |
| 3 | FLR/USD | 68.305 | 0.004305 | +0.51% | 1.10x |
| 4 | ZEC/USD | 66.169 | 731.53 | -0.23% | 0.05x |
| 5 | LTC/USD | 65.679 | 39.39 | -0.58% | 2.18x |
| 6 | XRP/USD | 62.949 | 0.78415 | -0.28% | 1.14x |
| 7 | ENA/USD | 61.402 | 0.0994 | +0.00% | 1.78x |
| 8 | ETH/USD | 60.620 | 1463.19 | -0.17% | 3.46x |
| 9 | SOL/USD | 58.880 | 57.82 | -0.29% | 1.08x |
| 10 | LIGHTER/USD | 56.320 | 1.973 | -0.95% | 1.46x |
| 11 | TRX/USD | 47.935 | 0.272073 | -0.15% | 3.69x |
| 12 | XDG/USD | 42.993 | 0.0477954 | -0.30% | 6.54x |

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

- Persisted scans: 3921; predictions: 37289; observations: 2372806.
- Matured sampled outcomes across 1/6/24/48h: 108221; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 843 (sampled only; not a success-rate estimate).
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

**Writer:** 49001451999 · **Generation:** 3921 · **Legacy run:** 49001451999
**Main quote time:** 2026-12-12T17:10:32.647404+00:00 · **Legacy report time:** 2026-12-12T17:11:14.470072+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 47865.4 | 80.08 | -0.29% | 2.26x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | DGAI/USD ⭐ | 0.83939 | 78.70 | +0.20% | 1.10x | STRONG 74/100 | VERY_HIGH 74/100 | Watch |
| 3 | ETH/USD | 1463.19 | 74.79 | -0.17% | 3.46x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | LTC/USD | 39.39 | 74.53 | -0.58% | 2.18x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 5 | FLR/USD ⭐ | 0.004305 | 71.88 | +0.51% | 1.10x | STRONG 76/100 | VERY_HIGH 80/100 | Watch |
| 6 | ENA/USD | 0.0994 | 69.19 | +0.00% | 1.78x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 7 | XRP/USD | 0.78415 | 62.99 | -0.28% | 1.14x | WEAK 41/100 | HIGH 68/100 | Watch |
| 8 | TRX/USD | 0.272073 | 62.16 | -0.15% | 3.69x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 9 | SOL/USD | 57.82 | 58.17 | -0.29% | 1.08x | WEAK 39/100 | HIGH 68/100 | Watch |
| 10 | XDG/USD | 0.0477954 | 56.51 | -0.30% | 6.54x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 11 | LIGHTER/USD | 1.973 | 56.12 | -0.95% | 1.46x | WEAK 38/100 | EXTREME 85/100 | Do nothing |
| 12 | ZEC/USD | 731.53 | 55.49 | -0.23% | 0.05x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.83692 | 79.80 | +0.20% | 1.10x | 37254 | STRONG 75/100 | VERY_HIGH 74/100 | Watch |
| 2 | FLR/USD ⭐ | 0.00431 | 67.82 | +0.51% | 1.10x | 2041 | MODERATE 69/100 | EXTREME 86/100 | Do nothing |

**Same-run overlap:** DGAI/USD, FLR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
