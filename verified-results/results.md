# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T20:47:21.445399+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52381902918
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 344968dadf275b02cae17f2f3af72c11b348bf42 (atomic ledger/results publication)
**Ledger generation:** 5708 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.0093 | 61.971 | 69.632 | +5.92% | -0.96% | 0.71x | 21.6 | 2026-12-28T20:47:16.876734+00:00 | Not calibrated | WEAK 26/100 | EXTREME 88/100 | Do nothing | WATCH |
| 2 | ZEC/USD | 810.85 | 61.298 | 66.972 | +1.98% | -0.70% | 0.78x | 3.8 | 2026-12-28T20:47:16.876734+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10488 | 50.226 | 58.696 | +2.61% | +0.00% | 0.15x | 5.7 | 2026-12-28T20:47:16.876734+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.365 | 40.281 | 44.159 | +1.55% | -0.16% | 0.69x | 5.1 | 2026-12-28T20:47:16.876734+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 5 | NIGHT/USD | 0.03955 | 35.722 | 41.012 | +0.94% | -0.13% | 0.53x | 17.7 | 2026-12-28T20:47:16.876734+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | GWEI/USD | 0.016645 | 35.234 | 29.547 | +0.79% | +0.56% | 1.29x | 15.6 | 2026-12-28T20:47:16.876734+00:00 | Not calibrated | MODERATE 48/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 69.632 | 0.0093 | -0.96% | 0.71x |
| 2 | ZEC/USD | 66.972 | 810.85 | -0.70% | 0.78x |
| 3 | ALGO/USD | 58.696 | 0.10488 | +0.00% | 0.15x |
| 4 | PEARL/USD | 44.159 | 1.365 | -0.16% | 0.69x |
| 5 | NIGHT/USD | 41.012 | 0.03955 | -0.13% | 0.53x |
| 6 | GWEI/USD | 29.547 | 0.016645 | +0.56% | 1.29x |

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

- Persisted scans: 5708; predictions: 54698; observations: 3446968.
- Matured sampled outcomes across 1/6/24/48h: 167061; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52381902918 · **Generation:** 5708 · **Legacy run:** 52381902918
**Main quote time:** 2026-12-28T20:47:21.445399+00:00 · **Legacy report time:** 2026-12-28T20:47:52.736107+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.0093 | 61.97 | -0.96% | 0.71x | WEAK 26/100 | EXTREME 88/100 | Do nothing |
| 2 | ZEC/USD | 810.85 | 61.30 | -0.70% | 0.78x | WEAK 36/100 | HIGH 68/100 | Watch |
| 3 | ALGO/USD | 0.10488 | 50.23 | +0.00% | 0.15x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 4 | PEARL/USD | 1.365 | 40.28 | -0.16% | 0.69x | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing |
| 5 | NIGHT/USD | 0.03955 | 35.72 | -0.13% | 0.53x | WEAK 18/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | GWEI/USD ⭐ | 0.016645 | 35.23 | +0.56% | 1.29x | MODERATE 58/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GWEI/USD ⭐ | 0.016645 | 23.16 | +0.56% | 1.29x | 1175 | WEAK 42/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** GWEI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
