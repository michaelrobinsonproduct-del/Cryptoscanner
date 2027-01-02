# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T08:36:44.377690+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53272412368
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1bb7e1bb698bbe06995dc3772e7021c50460c02c (atomic ledger/results publication)
**Ledger generation:** 6232 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00904 | 65.350 | 48.131 | +2.61% | +0.44% | 2.59x | 11.1 | 2027-01-02T08:36:41.350520+00:00 | Not calibrated | STRONG 83/100 | HIGH 66/100 | Watch | WATCH |
| 2 | GRASS/USD | 0.3497 | 60.776 | 42.483 | +2.67% | +0.66% | 5.40x | 17.2 | 2027-01-02T08:36:41.350520+00:00 | Not calibrated | STRONG 80/100 | HIGH 66/100 | Watch | WATCH |
| 3 | CAP/USD | 0.089772 | 54.813 | 42.234 | +1.45% | +0.14% | 2.19x | 5.0 | 2027-01-02T08:36:41.350520+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 4 | ICNT/USD | 0.2437 | 51.595 | 30.654 | +1.58% | +1.92% | 2.13x | 24.7 | 2027-01-02T08:36:41.350520+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | STRK/USD | 0.07325 | 39.911 | 51.941 | +0.34% | -3.29% | 1.44x | 10.9 | 2027-01-02T08:36:41.350520+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 71/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 51.941 | 0.07325 | -3.29% | 1.44x |
| 2 | MON/USD | 48.131 | 0.00904 | +0.44% | 2.59x |
| 3 | GRASS/USD | 42.483 | 0.3497 | +0.66% | 5.40x |
| 4 | CAP/USD | 42.234 | 0.089772 | +0.14% | 2.19x |
| 5 | ICNT/USD | 30.654 | 0.2437 | +1.92% | 2.13x |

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

- Persisted scans: 6232; predictions: 60377; observations: 3764031.
- Matured sampled outcomes across 1/6/24/48h: 189043; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53272412368 · **Generation:** 6232 · **Legacy run:** 53272412368
**Main quote time:** 2027-01-02T08:36:44.377690+00:00 · **Legacy report time:** 2027-01-02T08:37:18.697722+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00904 | 65.35 | +0.44% | 2.59x | STRONG 93/100 | HIGH 66/100 | Consider small entry |
| 2 | GRASS/USD ⭐ | 0.3497 | 60.78 | +0.66% | 5.40x | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 3 | CAP/USD ⭐ | 0.089772 | 54.81 | +0.14% | 2.19x | STRONG 82/100 | HIGH 60/100 | Watch |
| 4 | ICNT/USD ⭐ | 0.2437 | 51.60 | +1.92% | 2.13x | STRONG 81/100 | VERY_HIGH 72/100 | Watch |
| 5 | STRK/USD | 0.07325 | 39.91 | -3.29% | 1.44x | WEAK 35/100 | VERY_HIGH 71/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00904 | 64.26 | +0.44% | 2.59x | 3597 | STRONG 92/100 | HIGH 66/100 | Consider small entry |
| 2 | GRASS/USD ⭐ | 0.3497 | 55.71 | +0.66% | 5.40x | 1471 | STRONG 88/100 | HIGH 66/100 | Consider small entry |
| 3 | CAP/USD ⭐ | 0.090235 | 53.58 | +0.14% | 2.19x | 10752 | STRONG 77/100 | HIGH 66/100 | Watch |
| 4 | ICNT/USD ⭐ | 0.2437 | 52.45 | +1.92% | 2.13x | 3049 | STRONG 81/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** MON/USD, GRASS/USD, CAP/USD, ICNT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
