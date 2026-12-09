# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T18:34:28.292231+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48374451185
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b268c8df340bebc4e65cc777e2dbe636e48338cf (atomic ledger/results publication)
**Ledger generation:** 3575 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 50859.9 | 92.595 | 99.990 | +7.54% | -0.10% | 0.31x | 0.0 | 2026-12-09T18:34:21.047939+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | HYPE/USD | 63.5 | 92.123 | 99.213 | +7.05% | -0.06% | 0.32x | 1.6 | 2026-12-09T18:34:21.047939+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | LTC/USD | 36 | 88.965 | 74.356 | +3.03% | +0.31% | 2.31x | 2.8 | 2026-12-09T18:34:21.047939+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1510.57 | 88.690 | 95.245 | +5.75% | -0.08% | 0.39x | 0.1 | 2026-12-09T18:34:21.047939+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | SOL/USD | 62.25 | 79.604 | 84.341 | +4.31% | +0.14% | 0.45x | 1.6 | 2026-12-09T18:34:21.047939+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | AERO/USD | 0.336 | 77.095 | 71.220 | +7.73% | -0.41% | 1.79x | 14.9 | 2026-12-09T18:34:21.047939+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | AAVE/USD | 91.84 | 75.260 | 71.741 | +3.76% | +0.58% | 1.06x | 5.5 | 2026-12-09T18:34:21.047939+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 8 | VVV/USD | 24.158 | 74.569 | 75.998 | +5.05% | -0.21% | 0.96x | 9.1 | 2026-12-09T18:34:21.047939+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XRP/USD | 0.81666 | 73.557 | 79.745 | +3.57% | +0.24% | 0.26x | 0.5 | 2026-12-09T18:34:21.047939+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRUST/USD | 0.07715 | 73.041 | 76.372 | +9.67% | +0.87% | 0.23x | 29.8 | 2026-12-09T18:34:21.047939+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | ADA/USD | 0.131466 | 71.743 | 75.622 | +3.09% | +0.25% | 0.49x | 2.1 | 2026-12-09T18:34:21.047939+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LINK/USD | 7.48743 | 69.774 | 74.665 | +3.05% | +0.07% | 0.48x | 3.3 | 2026-12-09T18:34:21.047939+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.990 | 50859.9 | -0.10% | 0.31x |
| 2 | HYPE/USD | 99.213 | 63.5 | -0.06% | 0.32x |
| 3 | ETH/USD | 95.245 | 1510.57 | -0.08% | 0.39x |
| 4 | SOL/USD | 84.341 | 62.25 | +0.14% | 0.45x |
| 5 | XRP/USD | 79.745 | 0.81666 | +0.24% | 0.26x |
| 6 | TRUST/USD | 76.372 | 0.07715 | +0.87% | 0.23x |
| 7 | VVV/USD | 75.998 | 24.158 | -0.21% | 0.96x |
| 8 | ADA/USD | 75.622 | 0.131466 | +0.25% | 0.49x |
| 9 | LINK/USD | 74.665 | 7.48743 | +0.07% | 0.48x |
| 10 | LTC/USD | 74.356 | 36 | +0.31% | 2.31x |
| 11 | AAVE/USD | 71.741 | 91.84 | +0.58% | 1.06x |
| 12 | AERO/USD | 71.220 | 0.336 | -0.41% | 1.79x |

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

- Persisted scans: 3575; predictions: 33628; observations: 2166416.
- Matured sampled outcomes across 1/6/24/48h: 94351; gap abstentions: 36433. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48374451185 · **Generation:** 3575 · **Legacy run:** 48374451185
**Main quote time:** 2026-12-09T18:34:28.292231+00:00 · **Legacy report time:** 2026-12-09T18:35:02.235879+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 50859.9 | 92.59 | -0.10% | 0.31x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 2 | HYPE/USD | 63.5 | 92.12 | -0.06% | 0.32x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 3 | LTC/USD ⭐ | 36 | 88.96 | +0.31% | 2.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD | 1510.57 | 88.69 | -0.08% | 0.39x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 5 | SOL/USD | 62.25 | 79.60 | +0.14% | 0.45x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 6 | AERO/USD | 0.336 | 77.10 | -0.41% | 1.79x | MODERATE 54/100 | VERY_HIGH 72/100 | Watch |
| 7 | AAVE/USD ⭐ | 91.84 | 75.26 | +0.58% | 1.06x | STRONG 83/100 | HIGH 62/100 | Watch |
| 8 | VVV/USD | 24.158 | 74.57 | -0.21% | 0.96x | WEAK 42/100 | HIGH 68/100 | Watch |
| 9 | XRP/USD | 0.81666 | 73.56 | +0.24% | 0.26x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRUST/USD | 0.07715 | 73.04 | +0.87% | 0.23x | MODERATE 57/100 | VERY_HIGH 82/100 | Watch |
| 11 | ADA/USD | 0.131466 | 71.74 | +0.25% | 0.49x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 12 | LINK/USD ⭐ | 7.48743 | 69.77 | +0.07% | 0.48x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 7.48377 | 88.59 | +0.25% | 3.93x | 7443 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 35.97 | 87.72 | +0.31% | 2.31x | 13203 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | AAVE/USD ⭐ | 91.84 | 84.05 | +0.58% | 1.06x | 6385 | STRONG 87/100 | HIGH 62/100 | Watch |

**Same-run overlap:** LTC/USD, AAVE/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
