# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T09:40:43.158189+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51928926660
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fb1eaa2e03146709373832c54d09e92eec671059 (atomic ledger/results publication)
**Ledger generation:** 5462 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09142 | 52.491 | 54.927 | +3.05% | -0.12% | 0.82x | 12.0 | 2026-12-26T09:40:40.188094+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 2 | CAP/USD | 0.106667 | 46.146 | 44.411 | +1.80% | +0.08% | 1.14x | 14.7 | 2026-12-26T09:40:40.188094+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.71867 | 44.184 | 41.392 | +1.90% | +0.31% | 1.12x | 31.2 | 2026-12-26T09:40:40.188094+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | W/USD | 0.006513 | 36.974 | 42.696 | +2.49% | -0.23% | 0.54x | 10.8 | 2026-12-26T09:40:40.188094+00:00 | Not calibrated | WEAK 18/100 | EXTREME 94/100 | Do nothing | WATCH |
| 5 | DCR/USD | 7.65 | 24.645 | 31.544 | +0.59% | +0.09% | 0.26x | 6.5 | 2026-12-26T09:40:40.188094+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 54.927 | 0.09142 | -0.12% | 0.82x |
| 2 | CAP/USD | 44.411 | 0.106667 | +0.08% | 1.14x |
| 3 | W/USD | 42.696 | 0.006513 | -0.23% | 0.54x |
| 4 | DGAI/USD | 41.392 | 0.71867 | +0.31% | 1.12x |
| 5 | DCR/USD | 31.544 | 7.65 | +0.09% | 0.26x |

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

- Persisted scans: 5462; predictions: 52967; observations: 3298396.
- Matured sampled outcomes across 1/6/24/48h: 159238; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51928926660 · **Generation:** 5462 · **Legacy run:** 51928926660
**Main quote time:** 2026-12-26T09:40:43.158189+00:00 · **Legacy report time:** 2026-12-26T09:41:06.270487+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09142 | 52.49 | -0.12% | 0.82x | WEAK 26/100 | VERY_HIGH 74/100 | Do nothing |
| 2 | CAP/USD ⭐ | 0.106667 | 46.15 | +0.08% | 1.14x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.71867 | 44.18 | +0.31% | 1.12x | MODERATE 57/100 | VERY_HIGH 74/100 | Watch |
| 4 | W/USD | 0.006513 | 36.97 | -0.23% | 0.54x | WEAK 18/100 | EXTREME 94/100 | Do nothing |
| 5 | DCR/USD | 7.65 | 24.65 | +0.09% | 0.26x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.71958 | 55.99 | +0.31% | 1.12x | 39209 | MODERATE 68/100 | HIGH 68/100 | Watch |
| 2 | CAP/USD ⭐ | 0.107034 | 54.11 | +0.08% | 1.14x | 8039 | MODERATE 57/100 | HIGH 68/100 | Watch |

**Same-run overlap:** CAP/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
