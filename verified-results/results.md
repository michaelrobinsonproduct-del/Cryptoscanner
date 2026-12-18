# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T08:41:58.021634+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50258033691
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0b531e0c0f633568770a50a13d1a2ac641278be7 (atomic ledger/results publication)
**Ledger generation:** 4573 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00862 | 85.706 | 84.915 | +8.16% | +0.70% | 0.73x | 23.2 | 2026-12-18T08:41:51.723463+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10532 | 83.891 | 70.715 | +3.19% | +0.35% | 2.14x | 13.3 | 2026-12-18T08:41:51.723463+00:00 | Not calibrated | STRONG 92/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 2.2466 | 72.076 | 58.493 | +0.75% | -0.28% | 3.88x | 3.6 | 2026-12-18T08:41:51.723463+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XDG/USD | 0.045824 | 68.279 | 55.735 | +0.44% | -0.49% | 4.81x | 0.2 | 2026-12-18T08:41:51.723463+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LINK/USD | 7.55651 | 60.576 | 64.478 | +1.44% | -0.13% | 0.67x | 1.2 | 2026-12-18T08:41:51.723463+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | CC/USD | 0.07381 | 59.004 | 44.612 | +0.85% | -0.12% | 2.55x | 1.4 | 2026-12-18T08:41:51.723463+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 7 | HYPE/USD | 63.19 | 55.428 | 61.033 | +1.09% | +0.25% | 0.31x | 3.2 | 2026-12-18T08:41:51.723463+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XMR/USD | 362.59 | 54.084 | 58.970 | +1.36% | -0.25% | 0.64x | 11.0 | 2026-12-18T08:41:51.723463+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | PEPE/USD | 3.761e-06 | 47.450 | 46.489 | +0.29% | -1.18% | 1.69x | 5.3 | 2026-12-18T08:41:51.723463+00:00 | Not calibrated | WEAK 44/100 | HIGH 65/100 | Watch | WATCH |
| 10 | TRX/USD | 0.280102 | 47.098 | 44.665 | +0.68% | -0.06% | 1.27x | 1.8 | 2026-12-18T08:41:51.723463+00:00 | Not calibrated | WEAK 34/100 | HIGH 61/100 | Do nothing | WATCH |
| 11 | ENA/USD | 0.1158 | 42.742 | 52.500 | +0.26% | -0.17% | 0.11x | 8.6 | 2026-12-18T08:41:51.723463+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | AUD/USD | 0.64705 | 40.054 | 41.969 | +0.38% | +0.02% | 0.80x | 1.2 | 2026-12-18T08:41:51.723463+00:00 | Not calibrated | WEAK 40/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 84.915 | 0.00862 | +0.70% | 0.73x |
| 2 | ALGO/USD | 70.715 | 0.10532 | +0.35% | 2.14x |
| 3 | LINK/USD | 64.478 | 7.55651 | -0.13% | 0.67x |
| 4 | HYPE/USD | 61.033 | 63.19 | +0.25% | 0.31x |
| 5 | XMR/USD | 58.970 | 362.59 | -0.25% | 0.64x |
| 6 | NEAR/USD | 58.493 | 2.2466 | -0.28% | 3.88x |
| 7 | XDG/USD | 55.735 | 0.045824 | -0.49% | 4.81x |
| 8 | ENA/USD | 52.500 | 0.1158 | -0.17% | 0.11x |
| 9 | PEPE/USD | 46.489 | 3.761e-06 | -1.18% | 1.69x |
| 10 | TRX/USD | 44.665 | 0.280102 | -0.06% | 1.27x |
| 11 | CC/USD | 44.612 | 0.07381 | -0.12% | 2.55x |
| 12 | AUD/USD | 41.969 | 0.64705 | +0.02% | 0.80x |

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

- Persisted scans: 4573; predictions: 44745; observations: 2763726.
- Matured sampled outcomes across 1/6/24/48h: 133724; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50258033691 · **Generation:** 4573 · **Legacy run:** 50258033691
**Main quote time:** 2026-12-18T08:41:58.021634+00:00 · **Legacy report time:** 2026-12-18T08:42:36.716173+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00862 | 85.71 | +0.70% | 0.73x | MODERATE 63/100 | VERY_HIGH 82/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.10532 | 83.89 | +0.35% | 2.14x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | NEAR/USD | 2.2466 | 72.08 | -0.28% | 3.88x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | XDG/USD | 0.045824 | 68.28 | -0.49% | 4.81x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | LINK/USD | 7.55651 | 60.58 | -0.13% | 0.67x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 6 | CC/USD | 0.07381 | 59.00 | -0.12% | 2.55x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 7 | HYPE/USD | 63.19 | 55.43 | +0.25% | 0.31x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 8 | XMR/USD | 362.59 | 54.08 | -0.25% | 0.64x | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | PEPE/USD | 3.761e-06 | 47.45 | -1.18% | 1.69x | WEAK 44/100 | HIGH 65/100 | Watch |
| 10 | TRX/USD | 0.280102 | 47.10 | -0.06% | 1.27x | WEAK 34/100 | HIGH 61/100 | Do nothing |
| 11 | ENA/USD | 0.1158 | 42.74 | -0.17% | 0.11x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | AUD/USD | 0.64705 | 40.05 | +0.02% | 0.80x | WEAK 40/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10545 | 82.48 | +0.35% | 2.14x | 11305 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
