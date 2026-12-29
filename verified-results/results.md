# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T01:43:03.190933+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52426827447
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 08ed44ac8016e860dc2c9997b4485266dfa53c2d (atomic ledger/results publication)
**Ledger generation:** 5737 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 37.442 | 72.941 | 65.099 | +1.98% | +1.07% | 1.25x | 7.5 | 2026-12-29T01:42:56.776815+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.003525 | 70.410 | 51.711 | +0.89% | +0.74% | 2.52x | 8.5 | 2026-12-29T01:42:56.776815+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 69.18 | 58.054 | 57.020 | +0.39% | -0.10% | 1.15x | 1.4 | 2026-12-29T01:42:56.776815+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 4 | UNI/USD | 4.6603 | 57.619 | 41.550 | +0.50% | +0.21% | 2.77x | 5.8 | 2026-12-29T01:42:56.776815+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 5 | CC/USD | 0.08924 | 50.250 | 44.891 | +0.84% | +0.21% | 1.43x | 7.8 | 2026-12-29T01:42:56.776815+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.10911 | 49.071 | 54.844 | +2.35% | +0.60% | 0.12x | 8.3 | 2026-12-29T01:42:56.776815+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | CRV/USD | 0.1315 | 48.656 | 31.296 | +0.35% | +0.47% | 14.64x | 9.1 | 2026-12-29T01:42:56.776815+00:00 | Not calibrated | STRONG 79/100 | HIGH 60/100 | Watch | WATCH |
| 8 | OPEN/USD | 0.07519 | 41.437 | 34.733 | +0.67% | +0.88% | 1.23x | 1.3 | 2026-12-29T01:42:56.776815+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | HBAR/USD | 0.0457 | 37.989 | 41.353 | +0.57% | -0.09% | 0.71x | 6.6 | 2026-12-29T01:42:56.776815+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | AKT/USD | 0.3495 | 35.380 | 32.363 | +0.29% | +0.06% | 1.27x | 2.9 | 2026-12-29T01:42:56.776815+00:00 | Not calibrated | WEAK 43/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 65.099 | 37.442 | +1.07% | 1.25x |
| 2 | HYPE/USD | 57.020 | 69.18 | -0.10% | 1.15x |
| 3 | ALGO/USD | 54.844 | 0.10911 | +0.60% | 0.12x |
| 4 | PUMP/USD | 51.711 | 0.003525 | +0.74% | 2.52x |
| 5 | CC/USD | 44.891 | 0.08924 | +0.21% | 1.43x |
| 6 | UNI/USD | 41.550 | 4.6603 | +0.21% | 2.77x |
| 7 | HBAR/USD | 41.353 | 0.0457 | -0.09% | 0.71x |
| 8 | OPEN/USD | 34.733 | 0.07519 | +0.88% | 1.23x |
| 9 | AKT/USD | 32.363 | 0.3495 | +0.06% | 1.27x |
| 10 | CRV/USD | 31.296 | 0.1315 | +0.47% | 14.64x |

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

- Persisted scans: 5737; predictions: 54969; observations: 3464506.
- Matured sampled outcomes across 1/6/24/48h: 167755; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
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

**Writer:** 52426827447 · **Generation:** 5737 · **Legacy run:** 52426827447
**Main quote time:** 2026-12-29T01:43:03.190933+00:00 · **Legacy report time:** 2026-12-29T01:43:40.326105+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 37.442 | 72.94 | +1.07% | 1.25x | STRONG 81/100 | HIGH 62/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.003525 | 70.41 | +0.74% | 2.52x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD | 69.18 | 58.05 | -0.10% | 1.15x | WEAK 39/100 | HIGH 68/100 | Watch |
| 4 | UNI/USD ⭐ | 4.6603 | 57.62 | +0.21% | 2.77x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 5 | CC/USD ⭐ | 0.08924 | 50.25 | +0.21% | 1.43x | STRONG 80/100 | HIGH 55/100 | Watch |
| 6 | ALGO/USD | 0.10911 | 49.07 | +0.60% | 0.12x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 7 | CRV/USD | 0.1315 | 48.66 | +0.47% | 14.64x | STRONG 79/100 | HIGH 60/100 | Watch |
| 8 | OPEN/USD ⭐ | 0.07519 | 41.44 | +0.88% | 1.23x | MODERATE 66/100 | VERY_HIGH 74/100 | Watch |
| 9 | HBAR/USD | 0.0457 | 37.99 | -0.09% | 0.71x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | AKT/USD | 0.3495 | 35.38 | +0.06% | 1.27x | WEAK 43/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 37.442 | 64.94 | +1.07% | 1.25x | 13960 | STRONG 77/100 | HIGH 62/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.00354 | 61.70 | +0.74% | 2.52x | 7409 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | OPEN/USD ⭐ | 0.0752 | 46.53 | +0.88% | 1.23x | 5903 | MODERATE 68/100 | VERY_HIGH 74/100 | Watch |
| 4 | UNI/USD ⭐ | 4.6744 | 46.41 | +0.21% | 2.77x | 5044 | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 5 | CC/USD ⭐ | 0.08924 | 45.96 | +0.21% | 1.43x | 10793 | STRONG 78/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, PUMP/USD, UNI/USD, CC/USD, OPEN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
