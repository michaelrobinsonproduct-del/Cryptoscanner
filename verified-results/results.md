# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T21:35:11.916420+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51442478940
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e56df0ee5f144407606bc495089fdbc9fb519d82 (atomic ledger/results publication)
**Ledger generation:** 5198 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.905 | 97.590 | 91.016 | +7.93% | +1.17% | 1.07x | 7.5 | 2026-12-23T21:35:03.424378+00:00 | Not calibrated | STRONG 84/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1259 | 78.657 | 63.260 | +3.54% | +0.08% | 6.47x | 15.9 | 2026-12-23T21:35:03.424378+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 3 | JTO/USD | 0.15949 | 70.923 | 76.764 | +8.25% | +0.30% | 0.27x | 1.9 | 2026-12-23T21:35:03.424378+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.00272 | 69.795 | 65.917 | +3.54% | +0.55% | 1.11x | 3.7 | 2026-12-23T21:35:03.424378+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 5 | VIRTUAL/USD | 0.3111 | 65.338 | 62.038 | +5.21% | +0.65% | 1.01x | 12.9 | 2026-12-23T21:35:03.424378+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | ONDO/USD | 0.16198 | 62.338 | 60.213 | +3.29% | +0.63% | 0.90x | 8.0 | 2026-12-23T21:35:03.424378+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 7 | TAO/USD | 168.5045 | 60.468 | 55.935 | +0.71% | +0.44% | 1.23x | 8.1 | 2026-12-23T21:35:03.424378+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 8 | PAXG/USD | 3597.74 | 49.848 | 37.610 | +0.28% | +0.07% | 2.19x | 1.5 | 2026-12-23T21:35:03.424378+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 9 | MON/USD | 0.00837 | 49.259 | 60.163 | +4.76% | -0.83% | 0.32x | 23.9 | 2026-12-23T21:35:03.424378+00:00 | Not calibrated | WEAK 20/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.283848 | 46.401 | 41.595 | +0.31% | -0.07% | 1.52x | 2.4 | 2026-12-23T21:35:03.424378+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SKY/USD | 0.04478 | 30.927 | 33.264 | +0.38% | -0.04% | 0.79x | 8.9 | 2026-12-23T21:35:03.424378+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 91.016 | 31.905 | +1.17% | 1.07x |
| 2 | JTO/USD | 76.764 | 0.15949 | +0.30% | 0.27x |
| 3 | PUMP/USD | 65.917 | 0.00272 | +0.55% | 1.11x |
| 4 | ENA/USD | 63.260 | 0.1259 | +0.08% | 6.47x |
| 5 | VIRTUAL/USD | 62.038 | 0.3111 | +0.65% | 1.01x |
| 6 | ONDO/USD | 60.213 | 0.16198 | +0.63% | 0.90x |
| 7 | MON/USD | 60.163 | 0.00837 | -0.83% | 0.32x |
| 8 | TAO/USD | 55.935 | 168.5045 | +0.44% | 1.23x |
| 9 | TRX/USD | 41.595 | 0.283848 | -0.07% | 1.52x |
| 10 | PAXG/USD | 37.610 | 3597.74 | +0.07% | 2.19x |
| 11 | SKY/USD | 33.264 | 0.04478 | -0.04% | 0.79x |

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

- Persisted scans: 5198; predictions: 50222; observations: 3139250.
- Matured sampled outcomes across 1/6/24/48h: 148114; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1073 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51442478940 · **Generation:** 5198 · **Legacy run:** 51442478940
**Main quote time:** 2026-12-23T21:35:11.916420+00:00 · **Legacy report time:** 2026-12-23T21:36:11.826491+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 31.905 | 97.59 | +1.17% | 1.07x | STRONG 94/100 | HIGH 62/100 | Watch |
| 2 | ENA/USD ⭐ | 0.1259 | 78.66 | +0.08% | 6.47x | STRONG 89/100 | HIGH 61/100 | Watch |
| 3 | JTO/USD | 0.15949 | 70.92 | +0.30% | 0.27x | MODERATE 65/100 | VERY_HIGH 75/100 | Watch |
| 4 | PUMP/USD ⭐ | 0.00272 | 69.79 | +0.55% | 1.11x | STRONG 80/100 | HIGH 62/100 | Watch |
| 5 | VIRTUAL/USD ⭐ | 0.3111 | 65.34 | +0.65% | 1.01x | STRONG 73/100 | VERY_HIGH 73/100 | Watch |
| 6 | ONDO/USD | 0.16198 | 62.34 | +0.63% | 0.90x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 7 | TAO/USD ⭐ | 168.5045 | 60.47 | +0.44% | 1.23x | STRONG 75/100 | HIGH 62/100 | Watch |
| 8 | PAXG/USD ⭐ | 3597.74 | 49.85 | +0.07% | 2.19x | STRONG 80/100 | HIGH 60/100 | Watch |
| 9 | MON/USD | 0.00837 | 49.26 | -0.83% | 0.32x | WEAK 20/100 | EXTREME 88/100 | Do nothing |
| 10 | TRX/USD | 0.283848 | 46.40 | -0.07% | 1.52x | WEAK 43/100 | HIGH 61/100 | Watch |
| 11 | SKY/USD | 0.04478 | 30.93 | -0.04% | 0.79x | WEAK 20/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 31.955 | 85.73 | +1.17% | 1.07x | 8962 | STRONG 83/100 | HIGH 68/100 | Watch |
| 2 | ENA/USD ⭐ | 0.126 | 83.53 | +0.08% | 6.47x | 5844 | STRONG 97/100 | HIGH 55/100 | Watch |
| 3 | PUMP/USD ⭐ | 0.002718 | 81.07 | +0.55% | 1.11x | 6360 | STRONG 86/100 | HIGH 62/100 | Watch |
| 4 | VIRTUAL/USD ⭐ | 0.3111 | 60.84 | +0.65% | 1.01x | 1159 | MODERATE 65/100 | VERY_HIGH 79/100 | Watch |
| 5 | TAO/USD ⭐ | 168.2324 | 45.84 | +0.44% | 1.23x | 10922 | MODERATE 68/100 | HIGH 62/100 | Watch |
| 6 | PAXG/USD ⭐ | 3597.74 | 44.82 | +0.07% | 2.19x | 2381 | STRONG 77/100 | HIGH 60/100 | Watch |

**Same-run overlap:** VVV/USD, ENA/USD, PUMP/USD, VIRTUAL/USD, TAO/USD, PAXG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
