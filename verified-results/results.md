# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T12:25:01.171091+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47333185945
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 69e351c8dc1424a4f5b41d15e3738dd2cbb61487 (atomic ledger/results publication)
**Ledger generation:** 2997 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10466 | 99.450 | 99.522 | +11.38% | +0.75% | 0.62x | 1.0 | 2026-12-04T12:24:54.167042+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | MEGA/USD | 0.03846 | 79.671 | 47.852 | +4.43% | +4.58% | 1.89x | 28.6 | 2026-12-04T12:24:54.167042+00:00 | Not calibrated | STRONG 75/100 | EXTREME 89/100 | Do nothing | WATCH |
| 3 | STABLE/USD | 0.02398 | 75.387 | 60.490 | +10.76% | +0.08% | 2.45x | 33.4 | 2026-12-04T12:24:54.167042+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | STRK/USD | 0.03465 | 75.256 | 45.834 | +1.38% | +2.88% | 4.02x | 37.6 | 2026-12-04T12:24:54.167042+00:00 | Not calibrated | STRONG 78/100 | HIGH 67/100 | Consider small entry | WATCH |
| 5 | PUMP/USD | 0.002612 | 56.228 | 46.798 | +0.62% | +0.74% | 1.57x | 7.7 | 2026-12-04T12:24:54.167042+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 6 | FET/USD | 0.1184 | 55.195 | 36.201 | +0.51% | +1.03% | 2.38x | 8.5 | 2026-12-04T12:24:54.167042+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 7 | CAP/USD | 0.090863 | 51.411 | 35.733 | +0.91% | +0.14% | 4.49x | 6.2 | 2026-12-04T12:24:54.167042+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 8 | ASTER/USD | 0.4048 | 50.324 | 39.010 | +0.74% | +1.46% | 1.40x | 11.1 | 2026-12-04T12:24:54.167042+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XPL/USD | 0.04623 | 42.995 | 38.109 | +1.14% | +0.59% | 1.19x | 6.5 | 2026-12-04T12:24:54.167042+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 10 | DCR/USD | 9.856 | 36.265 | 34.646 | +0.55% | +0.07% | 1.13x | 1.0 | 2026-12-04T12:24:54.167042+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 11 | TRUMP/USD | 0.822 | 34.262 | 35.201 | +0.43% | +0.12% | 0.84x | 19.5 | 2026-12-04T12:24:54.167042+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 99.522 | 0.10466 | +0.75% | 0.62x |
| 2 | STABLE/USD | 60.490 | 0.02398 | +0.08% | 2.45x |
| 3 | MEGA/USD | 47.852 | 0.03846 | +4.58% | 1.89x |
| 4 | PUMP/USD | 46.798 | 0.002612 | +0.74% | 1.57x |
| 5 | STRK/USD | 45.834 | 0.03465 | +2.88% | 4.02x |
| 6 | ASTER/USD | 39.010 | 0.4048 | +1.46% | 1.40x |
| 7 | XPL/USD | 38.109 | 0.04623 | +0.59% | 1.19x |
| 8 | FET/USD | 36.201 | 0.1184 | +1.03% | 2.38x |
| 9 | CAP/USD | 35.733 | 0.090863 | +0.14% | 4.49x |
| 10 | TRUMP/USD | 35.201 | 0.822 | +0.12% | 0.84x |
| 11 | DCR/USD | 34.646 | 9.856 | +0.07% | 1.13x |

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

- Persisted scans: 2997; predictions: 27323; observations: 1818055.
- Matured sampled outcomes across 1/6/24/48h: 75188; gap abstentions: 29874. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47333185945 · **Generation:** 2997 · **Legacy run:** 47333185945
**Main quote time:** 2026-12-04T12:25:01.171091+00:00 · **Legacy report time:** 2026-12-04T12:25:59.815986+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10466 | 99.45 | +0.75% | 0.62x | STRONG 90/100 | VERY_HIGH 70/100 | Watch |
| 2 | MEGA/USD ⭐ | 0.03846 | 79.67 | +4.58% | 1.89x | STRONG 85/100 | EXTREME 89/100 | Do nothing |
| 3 | STABLE/USD | 0.02398 | 75.39 | +0.08% | 2.45x | STRONG 73/100 | VERY_HIGH 72/100 | Watch |
| 4 | STRK/USD ⭐ | 0.03465 | 75.26 | +2.88% | 4.02x | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 5 | PUMP/USD ⭐ | 0.002612 | 56.23 | +0.74% | 1.57x | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 6 | FET/USD | 0.1184 | 55.20 | +1.03% | 2.38x | STRONG 83/100 | HIGH 55/100 | Watch |
| 7 | CAP/USD | 0.090863 | 51.41 | +0.14% | 4.49x | STRONG 71/100 | HIGH 60/100 | Watch |
| 8 | ASTER/USD | 0.4048 | 50.32 | +1.46% | 1.40x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 9 | XPL/USD ⭐ | 0.04623 | 42.99 | +0.59% | 1.19x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 10 | DCR/USD ⭐ | 9.856 | 36.26 | +0.07% | 1.13x | MODERATE 53/100 | VERY_HIGH 74/100 | Watch |
| 11 | TRUMP/USD | 0.822 | 34.26 | +0.12% | 0.84x | WEAK 32/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10527 | 88.86 | +1.00% | 1.21x | 45558 | STRONG 84/100 | HIGH 68/100 | Watch |
| 2 | MEGA/USD ⭐ | 0.03839 | 68.92 | +3.59% | 1.56x | 1196 | STRONG 74/100 | EXTREME 89/100 | Do nothing |
| 3 | DCR/USD ⭐ | 9.856 | 52.01 | +0.55% | 7.23x | 3458 | STRONG 91/100 | HIGH 67/100 | Consider small entry |
| 4 | PUMP/USD ⭐ | 0.002603 | 48.50 | +1.83% | 6.13x | 7353 | STRONG 84/100 | HIGH 61/100 | Consider small entry |
| 5 | STRK/USD ⭐ | 0.03435 | 47.78 | +0.61% | 1.75x | 25904 | STRONG 74/100 | HIGH 61/100 | Watch |
| 6 | XPL/USD ⭐ | 0.04615 | 38.12 | +0.59% | 1.19x | 6461 | MODERATE 64/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ALGO/USD, MEGA/USD, STRK/USD, PUMP/USD, XPL/USD, DCR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
