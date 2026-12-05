# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T19:36:02.588631+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47559887933
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 0066f7a021c92da088146313259beca93049ab07 (atomic ledger/results publication)
**Ledger generation:** 3159 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 2.962e-06 | 94.360 | 94.932 | +6.51% | +0.07% | 0.91x | 10.1 | 2026-12-05T19:35:54.137789+00:00 | Not calibrated | MODERATE 62/100 | HIGH 68/100 | Watch | WATCH |
| 2 | VVV/USD | 23.523 | 88.133 | 94.255 | +8.81% | -1.16% | 0.97x | 11.5 | 2026-12-05T19:35:54.137789+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 3 | HBAR/USD | 0.04562 | 84.922 | 77.157 | +3.63% | -0.35% | 1.95x | 6.6 | 2026-12-05T19:35:54.137789+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XLM/USD | 0.10788 | 83.200 | 80.743 | +3.99% | -0.26% | 1.38x | 4.4 | 2026-12-05T19:35:54.137789+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.7428 | 76.446 | 80.066 | +7.78% | -0.55% | 0.91x | 2.7 | 2026-12-05T19:35:54.137789+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | CC/USD | 0.06577 | 69.354 | 61.298 | +1.89% | +0.50% | 1.55x | 4.6 | 2026-12-05T19:35:54.137789+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SKY/USD | 0.04239 | 64.719 | 71.323 | +5.97% | +0.07% | 0.30x | 11.8 | 2026-12-05T19:35:54.137789+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | ENA/USD | 0.0874 | 61.104 | 63.257 | +2.82% | +0.46% | 0.55x | 23.0 | 2026-12-05T19:35:54.137789+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | FIL/USD | 0.399 | 55.840 | 41.342 | +0.50% | -0.10% | 3.52x | 10.0 | 2026-12-05T19:35:54.137789+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |
| 10 | PONS/USD | 0.0805 | 38.149 | 35.730 | +1.51% | -0.37% | 1.43x | 12.4 | 2026-12-05T19:35:54.137789+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 94.932 | 2.962e-06 | +0.07% | 0.91x |
| 2 | VVV/USD | 94.255 | 23.523 | -1.16% | 0.97x |
| 3 | XLM/USD | 80.743 | 0.10788 | -0.26% | 1.38x |
| 4 | TRUMP/USD | 80.066 | 0.7428 | -0.55% | 0.91x |
| 5 | HBAR/USD | 77.157 | 0.04562 | -0.35% | 1.95x |
| 6 | SKY/USD | 71.323 | 0.04239 | +0.07% | 0.30x |
| 7 | ENA/USD | 63.257 | 0.0874 | +0.46% | 0.55x |
| 8 | CC/USD | 61.298 | 0.06577 | +0.50% | 1.55x |
| 9 | FIL/USD | 41.342 | 0.399 | -0.10% | 3.52x |
| 10 | PONS/USD | 35.730 | 0.0805 | -0.37% | 1.43x |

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

- Persisted scans: 3159; predictions: 28871; observations: 1915859.
- Matured sampled outcomes across 1/6/24/48h: 80241; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 431 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47559887933 · **Generation:** 3159 · **Legacy run:** 47559887933
**Main quote time:** 2026-12-05T19:36:02.588631+00:00 · **Legacy report time:** 2026-12-05T19:36:29.534773+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 2.962e-06 | 94.36 | +0.07% | 0.91x | MODERATE 62/100 | HIGH 68/100 | Watch |
| 2 | VVV/USD | 23.523 | 88.13 | -1.16% | 0.97x | WEAK 44/100 | VERY_HIGH 78/100 | Watch |
| 3 | HBAR/USD | 0.04562 | 84.92 | -0.35% | 1.95x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 4 | XLM/USD | 0.10788 | 83.20 | -0.26% | 1.38x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 5 | TRUMP/USD | 0.7428 | 76.45 | -0.55% | 0.91x | WEAK 43/100 | VERY_HIGH 73/100 | Watch |
| 6 | CC/USD | 0.06577 | 69.35 | +0.50% | 1.55x | STRONG 80/100 | HIGH 55/100 | Watch |
| 7 | SKY/USD | 0.04239 | 64.72 | +0.07% | 0.30x | MODERATE 47/100 | VERY_HIGH 81/100 | Watch |
| 8 | ENA/USD | 0.0874 | 61.10 | +0.46% | 0.55x | MODERATE 51/100 | VERY_HIGH 82/100 | Watch |
| 9 | FIL/USD | 0.399 | 55.84 | -0.10% | 3.52x | MODERATE 53/100 | HIGH 67/100 | Watch |
| 10 | PONS/USD | 0.0805 | 38.15 | -0.37% | 1.43x | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing |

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
