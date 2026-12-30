# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T12:20:07.610218+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52747769070
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 74965841ca5479b3a84a2ac467d91fb1fc583f22 (atomic ledger/results publication)
**Ledger generation:** 5939 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09891 | 112.006 | 97.104 | +10.42% | +1.53% | 1.73x | 2.0 | 2026-12-30T12:20:01.559276+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 945.6 | 102.470 | 97.619 | +9.34% | +0.17% | 1.40x | 4.8 | 2026-12-30T12:20:01.559276+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | PENGU/USD | 0.003535 | 99.612 | 95.258 | +7.87% | -0.11% | 1.49x | 2.8 | 2026-12-30T12:20:01.559276+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.4421 | 95.624 | 97.745 | +7.13% | +0.11% | 0.73x | 4.5 | 2026-12-30T12:20:01.559276+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1254 | 94.927 | 79.128 | +7.36% | +0.16% | 2.87x | 8.0 | 2026-12-30T12:20:01.559276+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.003568 | 93.895 | 74.370 | +4.54% | +0.91% | 8.16x | 8.4 | 2026-12-30T12:20:01.559276+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ALGO/USD | 0.1191 | 90.543 | 84.014 | +4.80% | +0.00% | 1.65x | 9.2 | 2026-12-30T12:20:01.559276+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.04344 | 88.524 | 98.850 | +6.44% | -0.84% | 0.39x | 2.3 | 2026-12-30T12:20:01.559276+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | DASH/USD | 32.368 | 78.993 | 87.194 | +10.84% | -0.67% | 0.51x | 8.3 | 2026-12-30T12:20:01.559276+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XPL/USD | 0.02533 | 76.175 | 70.079 | +7.06% | +0.32% | 1.45x | 11.9 | 2026-12-30T12:20:01.559276+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | ETH/USD | 1573 | 75.407 | 71.138 | +2.40% | -0.36% | 1.61x | 1.3 | 2026-12-30T12:20:01.559276+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 12 | OP/USD | 0.06572 | 69.379 | 73.191 | +7.46% | -0.57% | 0.91x | 7.6 | 2026-12-30T12:20:01.559276+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 98.850 | 0.04344 | -0.84% | 0.39x |
| 2 | NEAR/USD | 97.745 | 2.4421 | +0.11% | 0.73x |
| 3 | ZEC/USD | 97.619 | 945.6 | +0.17% | 1.40x |
| 4 | CC/USD | 97.104 | 0.09891 | +1.53% | 1.73x |
| 5 | PENGU/USD | 95.258 | 0.003535 | -0.11% | 1.49x |
| 6 | DASH/USD | 87.194 | 32.368 | -0.67% | 0.51x |
| 7 | ALGO/USD | 84.014 | 0.1191 | +0.00% | 1.65x |
| 8 | ENA/USD | 79.128 | 0.1254 | +0.16% | 2.87x |
| 9 | PUMP/USD | 74.370 | 0.003568 | +0.91% | 8.16x |
| 10 | OP/USD | 73.191 | 0.06572 | -0.57% | 0.91x |
| 11 | ETH/USD | 71.138 | 1573 | -0.36% | 1.61x |
| 12 | XPL/USD | 70.079 | 0.02533 | +0.32% | 1.45x |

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

- Persisted scans: 5939; predictions: 57298; observations: 3586636.
- Matured sampled outcomes across 1/6/24/48h: 174680; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52747769070 · **Generation:** 5939 · **Legacy run:** 52747769070
**Main quote time:** 2026-12-30T12:20:07.610218+00:00 · **Legacy report time:** 2026-12-30T12:20:55.125041+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09891 | 112.01 | +1.53% | 1.73x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 945.6 | 102.47 | +0.17% | 1.40x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | PENGU/USD | 0.003535 | 99.61 | -0.11% | 1.49x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | NEAR/USD | 2.4421 | 95.62 | +0.11% | 0.73x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 5 | ENA/USD ⭐ | 0.1254 | 94.93 | +0.16% | 2.87x | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | PUMP/USD ⭐ | 0.003568 | 93.90 | +0.91% | 8.16x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | ALGO/USD | 0.1191 | 90.54 | +0.00% | 1.65x | STRONG 80/100 | HIGH 55/100 | Watch |
| 8 | NIGHT/USD | 0.04344 | 88.52 | -0.84% | 0.39x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 9 | DASH/USD | 32.368 | 78.99 | -0.67% | 0.51x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 10 | XPL/USD ⭐ | 0.02533 | 76.18 | +0.32% | 1.45x | STRONG 88/100 | VERY_HIGH 73/100 | Watch |
| 11 | ETH/USD | 1573 | 75.41 | -0.36% | 1.61x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 12 | OP/USD | 0.06572 | 69.38 | -0.57% | 0.91x | WEAK 40/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09901 | 100.00 | +1.53% | 1.73x | 16933 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 945.89 | 100.00 | +0.17% | 1.40x | 60663 | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | PUMP/USD ⭐ | 0.003567 | 90.18 | +0.91% | 8.16x | 5770 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ENA/USD ⭐ | 0.1254 | 82.82 | +0.16% | 2.87x | 3817 | STRONG 91/100 | HIGH 61/100 | Watch |
| 5 | XPL/USD ⭐ | 0.02527 | 76.08 | +0.32% | 1.45x | 2116 | STRONG 93/100 | HIGH 67/100 | Watch |

**Same-run overlap:** CC/USD, ZEC/USD, ENA/USD, PUMP/USD, XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
