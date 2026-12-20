# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T01:11:24.013610+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50562837290
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 130ff34153a11744bb85ceb99080f44fa4c1cf82 (atomic ledger/results publication)
**Ledger generation:** 4734 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 66.87 | 72.728 | 57.505 | +0.57% | +0.04% | 24.15x | 3.0 | 2026-12-20T01:11:15.242704+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.432 | 66.758 | 50.832 | +0.35% | +0.19% | 5.83x | 2.5 | 2026-12-20T01:11:15.242704+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 3 | VVV/USD | 29.728 | 64.105 | 72.231 | +4.04% | -0.31% | 0.34x | 1.7 | 2026-12-20T01:11:15.242704+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | RIVER/USD | 1.2396 | 55.816 | 52.390 | +3.51% | +0.54% | 1.08x | 11.3 | 2026-12-20T01:11:15.242704+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1576 | 54.879 | 42.374 | +2.47% | +1.09% | 1.71x | 12.7 | 2026-12-20T01:11:15.242704+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | VET/USD | 0.004707 | 51.421 | 40.188 | +3.18% | +1.40% | 1.42x | 25.6 | 2026-12-20T01:11:15.242704+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.002927 | 37.990 | 40.954 | +0.93% | +0.03% | 0.69x | 6.8 | 2026-12-20T01:11:15.242704+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XPL/USD | 0.02632 | 33.515 | 32.519 | +0.69% | +0.42% | 0.89x | 7.6 | 2026-12-20T01:11:15.242704+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | DOT/USD | 0.5981 | 31.955 | 35.720 | +0.50% | +0.05% | 0.60x | 1.7 | 2026-12-20T01:11:15.242704+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 72.231 | 29.728 | -0.31% | 0.34x |
| 2 | HYPE/USD | 57.505 | 66.87 | +0.04% | 24.15x |
| 3 | RIVER/USD | 52.390 | 1.2396 | +0.54% | 1.08x |
| 4 | NEAR/USD | 50.832 | 2.432 | +0.19% | 5.83x |
| 5 | PONS/USD | 42.374 | 0.1576 | +1.09% | 1.71x |
| 6 | PUMP/USD | 40.954 | 0.002927 | +0.03% | 0.69x |
| 7 | VET/USD | 40.188 | 0.004707 | +1.40% | 1.42x |
| 8 | DOT/USD | 35.720 | 0.5981 | +0.05% | 0.60x |
| 9 | XPL/USD | 32.519 | 0.02632 | +0.42% | 0.89x |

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

- Persisted scans: 4734; predictions: 46653; observations: 2860579.
- Matured sampled outcomes across 1/6/24/48h: 137518; gap abstentions: 45170. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50562837290 · **Generation:** 4734 · **Legacy run:** 50562837290
**Main quote time:** 2026-12-20T01:11:24.013610+00:00 · **Legacy report time:** 2026-12-20T01:11:53.065593+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 66.87 | 72.73 | +0.04% | 24.15x | STRONG 81/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.432 | 66.76 | +0.19% | 5.83x | STRONG 88/100 | HIGH 55/100 | Watch |
| 3 | VVV/USD | 29.728 | 64.10 | -0.31% | 0.34x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 4 | RIVER/USD ⭐ | 1.2396 | 55.82 | +0.54% | 1.08x | MODERATE 68/100 | VERY_HIGH 73/100 | Watch |
| 5 | PONS/USD ⭐ | 0.1576 | 54.88 | +1.09% | 1.71x | STRONG 77/100 | VERY_HIGH 73/100 | Watch |
| 6 | VET/USD ⭐ | 0.004707 | 51.42 | +1.40% | 1.42x | STRONG 71/100 | VERY_HIGH 79/100 | Watch |
| 7 | PUMP/USD | 0.002927 | 37.99 | +0.03% | 0.69x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 8 | XPL/USD | 0.02632 | 33.51 | +0.42% | 0.89x | MODERATE 47/100 | VERY_HIGH 74/100 | Watch |
| 9 | DOT/USD | 0.5981 | 31.96 | +0.05% | 0.60x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.2384 | 66.88 | +0.54% | 1.08x | 4229 | MODERATE 68/100 | VERY_HIGH 79/100 | Watch |
| 2 | PONS/USD ⭐ | 0.1573 | 58.54 | +1.09% | 1.71x | 4800 | STRONG 84/100 | HIGH 67/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.432 | 58.24 | +0.19% | 5.83x | 9664 | STRONG 84/100 | HIGH 55/100 | Watch |
| 4 | VET/USD ⭐ | 0.004707 | 53.68 | +1.40% | 1.42x | 1104 | MODERATE 67/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** NEAR/USD, RIVER/USD, PONS/USD, VET/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
