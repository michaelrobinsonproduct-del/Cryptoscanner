# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T10:57:45.887371+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50784835008
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a8d4554dfc25ba53d306ad085faaf09db2617e31 (atomic ledger/results publication)
**Ledger generation:** 4875 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DRIFT/USD | 0.006319 | 57.618 | 63.378 | +7.08% | -1.14% | 0.99x | 25.4 | 2026-12-21T10:57:43.431937+00:00 | Not calibrated | WEAK 24/100 | EXTREME 96/100 | Do nothing | WATCH |
| 2 | SKY/USD | 0.04587 | 49.600 | 47.239 | +2.89% | +0.48% | 1.00x | 8.7 | 2026-12-21T10:57:43.431937+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | AUD/USD | 0.64879 | 45.815 | 39.470 | +0.37% | +0.05% | 1.61x | 0.6 | 2026-12-21T10:57:43.431937+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 3.8868 | 43.972 | 47.788 | +3.16% | -0.26% | 0.75x | 15.7 | 2026-12-21T10:57:43.431937+00:00 | Not calibrated | WEAK 22/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | INJ/USD | 4.969 | 38.668 | 41.632 | +1.41% | +0.04% | 0.68x | 8.1 | 2026-12-21T10:57:43.431937+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | PROS/USD | 0.6818 | 28.293 | 35.651 | +2.16% | -0.86% | 0.69x | 23.4 | 2026-12-21T10:57:43.431937+00:00 | Not calibrated | WEAK 9/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DRIFT/USD | 63.378 | 0.006319 | -1.14% | 0.99x |
| 2 | PIEVERSE/USD | 47.788 | 3.8868 | -0.26% | 0.75x |
| 3 | SKY/USD | 47.239 | 0.04587 | +0.48% | 1.00x |
| 4 | INJ/USD | 41.632 | 4.969 | +0.04% | 0.68x |
| 5 | AUD/USD | 39.470 | 0.64879 | +0.05% | 1.61x |
| 6 | PROS/USD | 35.651 | 0.6818 | -0.86% | 0.69x |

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

- Persisted scans: 4875; predictions: 47768; observations: 2945620.
- Matured sampled outcomes across 1/6/24/48h: 140853; gap abstentions: 47229. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50784835008 · **Generation:** 4875 · **Legacy run:** 50784835008
**Main quote time:** 2026-12-21T10:57:45.887371+00:00 · **Legacy report time:** 2026-12-21T10:58:29.605839+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DRIFT/USD | 0.006319 | 57.62 | -1.14% | 0.99x | WEAK 24/100 | EXTREME 96/100 | Do nothing |
| 2 | SKY/USD | 0.04587 | 49.60 | +0.48% | 1.00x | MODERATE 55/100 | VERY_HIGH 74/100 | Watch |
| 3 | AUD/USD ⭐ | 0.64879 | 45.82 | +0.05% | 1.61x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 4 | PIEVERSE/USD | 3.8868 | 43.97 | -0.26% | 0.75x | WEAK 22/100 | EXTREME 87/100 | Do nothing |
| 5 | INJ/USD | 4.969 | 38.67 | +0.04% | 0.68x | WEAK 39/100 | VERY_HIGH 75/100 | Watch |
| 6 | PROS/USD | 0.6818 | 28.29 | -0.86% | 0.69x | WEAK 9/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AUD/USD ⭐ | 0.64874 | 46.42 | +0.05% | 1.61x | 4013 | MODERATE 68/100 | HIGH 55/100 | Watch |

**Same-run overlap:** AUD/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
