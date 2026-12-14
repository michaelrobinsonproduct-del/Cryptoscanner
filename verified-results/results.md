# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T09:17:24.584630+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49252061422
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 17a7cb2902324b5c40f91ed2b6f906d00ba36cc0 (atomic ledger/results publication)
**Ledger generation:** 4091 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00746 | 67.235 | 70.087 | +10.36% | -0.40% | 0.92x | 26.8 | 2026-12-14T09:17:18.171879+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 2 | TRX/USD | 0.277676 | 53.002 | 37.704 | +0.53% | +0.06% | 2.52x | 0.8 | 2026-12-14T09:17:18.171879+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 3 | UNI/USD | 4.02 | 43.804 | 47.434 | +1.62% | +0.14% | 0.57x | 4.2 | 2026-12-14T09:17:18.171879+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | CC/USD | 0.07108 | 41.872 | 39.203 | +1.35% | +0.16% | 1.19x | 5.6 | 2026-12-14T09:17:18.171879+00:00 | Not calibrated | MODERATE 46/100 | HIGH 67/100 | Watch | WATCH |
| 5 | TIA/USD | 0.2404 | 39.985 | 45.309 | +2.17% | -0.04% | 0.49x | 4.2 | 2026-12-14T09:17:18.171879+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 6 | XDC/USD | 0.02469 | 36.882 | 45.703 | +3.18% | -0.12% | 0.18x | 16.2 | 2026-12-14T09:17:18.171879+00:00 | Not calibrated | WEAK 18/100 | EXTREME 94/100 | Do nothing | WATCH |
| 7 | ALGO/USD | 0.09409 | 35.361 | 44.411 | +1.23% | -0.26% | 0.23x | 9.6 | 2026-12-14T09:17:18.171879+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | DOT/USD | 0.558 | 26.781 | 32.864 | +0.31% | -0.18% | 0.48x | 3.6 | 2026-12-14T09:17:18.171879+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 70.087 | 0.00746 | -0.40% | 0.92x |
| 2 | UNI/USD | 47.434 | 4.02 | +0.14% | 0.57x |
| 3 | XDC/USD | 45.703 | 0.02469 | -0.12% | 0.18x |
| 4 | TIA/USD | 45.309 | 0.2404 | -0.04% | 0.49x |
| 5 | ALGO/USD | 44.411 | 0.09409 | -0.26% | 0.23x |
| 6 | CC/USD | 39.203 | 0.07108 | +0.16% | 1.19x |
| 7 | TRX/USD | 37.704 | 0.277676 | +0.06% | 2.52x |
| 8 | DOT/USD | 32.864 | 0.558 | -0.18% | 0.48x |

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

- Persisted scans: 4091; predictions: 39279; observations: 2475138.
- Matured sampled outcomes across 1/6/24/48h: 116456; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49252061422 · **Generation:** 4091 · **Legacy run:** 49252061422
**Main quote time:** 2026-12-14T09:17:24.584630+00:00 · **Legacy report time:** 2026-12-14T09:18:19.128689+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00746 | 67.24 | -0.40% | 0.92x | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing |
| 2 | TRX/USD | 0.277676 | 53.00 | +0.06% | 2.52x | STRONG 72/100 | HIGH 60/100 | Watch |
| 3 | UNI/USD | 4.02 | 43.80 | +0.14% | 0.57x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 4 | CC/USD ⭐ | 0.07108 | 41.87 | +0.16% | 1.19x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 5 | TIA/USD | 0.2404 | 39.98 | -0.04% | 0.49x | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing |
| 6 | XDC/USD | 0.02469 | 36.88 | -0.12% | 0.18x | WEAK 18/100 | EXTREME 94/100 | Do nothing |
| 7 | ALGO/USD | 0.09409 | 35.36 | -0.26% | 0.23x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | DOT/USD | 0.558 | 26.78 | -0.18% | 0.48x | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07108 | 46.93 | +0.16% | 1.19x | 2565 | MODERATE 58/100 | HIGH 67/100 | Watch |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
