# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T07:09:14.340052+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49740404095
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4ea564fbd0e5546bcb9703212c91f74d6bcd45cd (atomic ledger/results publication)
**Ledger generation:** 4351 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZBCN/USD | 0.001541 | 91.617 | 62.284 | +10.55% | +2.87% | 10.36x | 32.5 | 2026-12-16T07:09:07.818770+00:00 | Not calibrated | STRONG 91/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | TAO/USD | 150.3256 | 86.522 | 80.540 | +4.10% | +0.36% | 1.42x | 6.3 | 2026-12-16T07:09:07.818770+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09958 | 72.681 | 53.590 | +0.37% | +0.82% | 6.04x | 8.0 | 2026-12-16T07:09:07.818770+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | VVV/USD | 23.789 | 70.003 | 70.614 | +3.35% | -0.10% | 0.99x | 2.9 | 2026-12-16T07:09:07.818770+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.8055 | 68.759 | 62.318 | +6.27% | +0.69% | 1.30x | 29.8 | 2026-12-16T07:09:07.818770+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | LTC/USD | 41.8 | 68.649 | 74.317 | +2.93% | -0.31% | 0.59x | 2.4 | 2026-12-16T07:09:07.818770+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | PONS/USD | 0.1453 | 65.523 | 68.834 | +5.83% | +0.27% | 0.53x | 6.9 | 2026-12-16T07:09:07.818770+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | ZEC/USD | 619.16 | 57.737 | 53.977 | +0.35% | -0.59% | 1.67x | 6.9 | 2026-12-16T07:09:07.818770+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XMR/USD | 356.09 | 56.406 | 60.432 | +1.94% | +0.22% | 0.49x | 16.3 | 2026-12-16T07:09:07.818770+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | HYPE/USD | 62.59 | 53.985 | 59.722 | +0.90% | +0.02% | 0.42x | 3.2 | 2026-12-16T07:09:07.818770+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | PENGU/USD | 0.003076 | 52.879 | 39.492 | +1.38% | -0.32% | 3.90x | 6.5 | 2026-12-16T07:09:07.818770+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 12 | TRX/USD | 0.281379 | 52.134 | 46.459 | +0.95% | +0.30% | 1.42x | 2.0 | 2026-12-16T07:09:07.818770+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 80.540 | 150.3256 | +0.36% | 1.42x |
| 2 | LTC/USD | 74.317 | 41.8 | -0.31% | 0.59x |
| 3 | VVV/USD | 70.614 | 23.789 | -0.10% | 0.99x |
| 4 | PONS/USD | 68.834 | 0.1453 | +0.27% | 0.53x |
| 5 | TRUMP/USD | 62.318 | 0.8055 | +0.69% | 1.30x |
| 6 | ZBCN/USD | 62.284 | 0.001541 | +2.87% | 10.36x |
| 7 | XMR/USD | 60.432 | 356.09 | +0.22% | 0.49x |
| 8 | HYPE/USD | 59.722 | 62.59 | +0.02% | 0.42x |
| 9 | ZEC/USD | 53.977 | 619.16 | -0.59% | 1.67x |
| 10 | ALGO/USD | 53.590 | 0.09958 | +0.82% | 6.04x |
| 11 | TRX/USD | 46.459 | 0.281379 | +0.30% | 1.42x |
| 12 | PENGU/USD | 39.492 | 0.003076 | -0.32% | 3.90x |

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

- Persisted scans: 4351; predictions: 42106; observations: 2630653.
- Matured sampled outcomes across 1/6/24/48h: 123905; gap abstentions: 39364. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49740404095 · **Generation:** 4351 · **Legacy run:** 49740404095
**Main quote time:** 2026-12-16T07:09:14.340052+00:00 · **Legacy report time:** 2026-12-16T07:09:44.952300+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZBCN/USD ⭐ | 0.001541 | 91.62 | +2.87% | 10.36x | STRONG 100/100 | VERY_HIGH 72/100 | Watch |
| 2 | TAO/USD ⭐ | 150.3256 | 86.52 | +0.36% | 1.42x | STRONG 98/100 | HIGH 55/100 | Watch |
| 3 | ALGO/USD | 0.09958 | 72.68 | +0.82% | 6.04x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 4 | VVV/USD | 23.789 | 70.00 | -0.10% | 0.99x | WEAK 40/100 | HIGH 68/100 | Watch |
| 5 | TRUMP/USD ⭐ | 0.8055 | 68.76 | +0.69% | 1.30x | STRONG 79/100 | VERY_HIGH 72/100 | Watch |
| 6 | LTC/USD | 41.8 | 68.65 | -0.31% | 0.59x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 7 | PONS/USD | 0.1453 | 65.52 | +0.27% | 0.53x | MODERATE 63/100 | VERY_HIGH 82/100 | Watch |
| 8 | ZEC/USD | 619.16 | 57.74 | -0.59% | 1.67x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 9 | XMR/USD | 356.09 | 56.41 | +0.22% | 0.49x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 10 | HYPE/USD | 62.59 | 53.98 | +0.02% | 0.42x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 11 | PENGU/USD | 0.003076 | 52.88 | -0.32% | 3.90x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 12 | TRX/USD ⭐ | 0.281379 | 52.13 | +0.30% | 1.42x | STRONG 81/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZBCN/USD ⭐ | 0.001534 | 88.11 | +2.87% | 10.36x | 7188 | STRONG 94/100 | VERY_HIGH 82/100 | Watch |
| 2 | TAO/USD ⭐ | 150.3256 | 87.75 | +0.36% | 1.42x | 8351 | STRONG 99/100 | HIGH 55/100 | Watch |
| 3 | TRUMP/USD ⭐ | 0.8069 | 75.29 | +0.69% | 1.30x | 4795 | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 4 | TRX/USD ⭐ | 0.281336 | 56.37 | +0.30% | 1.42x | 5009 | STRONG 83/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZBCN/USD, TAO/USD, TRUMP/USD, TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
