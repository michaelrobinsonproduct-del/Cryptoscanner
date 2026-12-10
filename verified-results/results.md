# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T22:52:29.466991+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48665436774
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 14992552ee4f2b63f5412eccd4f0c0d98dabc8c2 (atomic ledger/results publication)
**Ledger generation:** 3729 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09746 | 87.570 | 77.658 | +3.60% | -1.02% | 2.50x | 5.1 | 2026-12-10T22:52:25.748953+00:00 | Not calibrated | STRONG 74/100 | HIGH 65/100 | Watch | WATCH |
| 2 | GRASS/USD | 0.3061 | 57.159 | 71.696 | +8.09% | -2.38% | 0.74x | 19.5 | 2026-12-10T22:52:25.748953+00:00 | Not calibrated | WEAK 29/100 | EXTREME 91/100 | Do nothing | WATCH |
| 3 | APE/USD | 0.05079 | 49.103 | 59.713 | +4.42% | -1.43% | 0.66x | 7.9 | 2026-12-10T22:52:25.748953+00:00 | Not calibrated | WEAK 30/100 | EXTREME 85/100 | Do nothing | WATCH |
| 4 | FET/USD | 0.0872 | 39.067 | 31.950 | +0.35% | -1.58% | 11.59x | 23.0 | 2026-12-10T22:52:25.748953+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 5 | PEARL/USD | 1.4541 | 37.611 | 33.651 | +1.08% | +0.13% | 1.33x | 13.1 | 2026-12-10T22:52:25.748953+00:00 | Not calibrated | MODERATE 49/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 77.658 | 0.09746 | -1.02% | 2.50x |
| 2 | GRASS/USD | 71.696 | 0.3061 | -2.38% | 0.74x |
| 3 | APE/USD | 59.713 | 0.05079 | -1.43% | 0.66x |
| 4 | PEARL/USD | 33.651 | 1.4541 | +0.13% | 1.33x |
| 5 | FET/USD | 31.950 | 0.0872 | -1.58% | 11.59x |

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

- Persisted scans: 3729; predictions: 35062; observations: 2257868.
- Matured sampled outcomes across 1/6/24/48h: 99429; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 652 (sampled only; not a success-rate estimate).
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

**Writer:** 48665436774 · **Generation:** 3729 · **Legacy run:** 48665436774
**Main quote time:** 2026-12-10T22:52:29.466991+00:00 · **Legacy report time:** 2026-12-10T22:53:21.024460+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09746 | 87.57 | -1.02% | 2.50x | STRONG 74/100 | HIGH 65/100 | Watch |
| 2 | GRASS/USD | 0.3061 | 57.16 | -2.38% | 0.74x | WEAK 29/100 | EXTREME 91/100 | Do nothing |
| 3 | APE/USD | 0.05079 | 49.10 | -1.43% | 0.66x | WEAK 30/100 | EXTREME 85/100 | Do nothing |
| 4 | FET/USD | 0.0872 | 39.07 | -1.58% | 11.59x | WEAK 40/100 | VERY_HIGH 77/100 | Do nothing |
| 5 | PEARL/USD ⭐ | 1.4541 | 37.61 | +0.13% | 1.33x | MODERATE 59/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.4546 | 38.65 | +0.13% | 1.33x | 3459 | MODERATE 59/100 | HIGH 66/100 | Watch |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
