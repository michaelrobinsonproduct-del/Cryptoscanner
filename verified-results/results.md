# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T05:36:34.975957+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52062966035
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0a548d2e04e14d2f3707c7ab8d6e599e3fee24ee (atomic ledger/results publication)
**Ledger generation:** 5543 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 390.13 | 71.323 | 53.501 | +0.26% | +0.56% | 3.19x | 6.7 | 2026-12-27T05:36:31.026135+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 808.94 | 63.742 | 58.936 | +0.66% | +0.20% | 1.38x | 1.4 | 2026-12-27T05:36:31.026135+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 3 | STRK/USD | 0.06298 | 61.819 | 51.936 | +3.23% | +1.67% | 1.15x | 12.7 | 2026-12-27T05:36:31.026135+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03911 | 49.836 | 51.455 | +2.01% | +0.03% | 0.83x | 2.6 | 2026-12-27T05:36:31.026135+00:00 | Not calibrated | MODERATE 45/100 | HIGH 62/100 | Watch | WATCH |
| 5 | RIVER/USD | 1.2367 | 41.968 | 42.373 | +2.21% | -0.06% | 0.99x | 10.5 | 2026-12-27T05:36:31.026135+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 6 | DGAI/USD | 0.69737 | 41.157 | 41.385 | +1.20% | -0.10% | 1.03x | 20.5 | 2026-12-27T05:36:31.026135+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 7 | ALGO/USD | 0.10644 | 33.926 | 39.429 | +0.26% | -0.27% | 0.59x | 5.6 | 2026-12-27T05:36:31.026135+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 58.936 | 808.94 | +0.20% | 1.38x |
| 2 | XMR/USD | 53.501 | 390.13 | +0.56% | 3.19x |
| 3 | STRK/USD | 51.936 | 0.06298 | +1.67% | 1.15x |
| 4 | NIGHT/USD | 51.455 | 0.03911 | +0.03% | 0.83x |
| 5 | RIVER/USD | 42.373 | 1.2367 | -0.06% | 0.99x |
| 6 | DGAI/USD | 41.385 | 0.69737 | -0.10% | 1.03x |
| 7 | ALGO/USD | 39.429 | 0.10644 | -0.27% | 0.59x |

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

- Persisted scans: 5543; predictions: 53414; observations: 3347268.
- Matured sampled outcomes across 1/6/24/48h: 162002; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52062966035 · **Generation:** 5543 · **Legacy run:** 52062966035
**Main quote time:** 2026-12-27T05:36:34.975957+00:00 · **Legacy report time:** 2026-12-27T05:37:01.604026+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 390.13 | 71.32 | +0.56% | 3.19x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 808.94 | 63.74 | +0.20% | 1.38x | STRONG 87/100 | HIGH 55/100 | Watch |
| 3 | STRK/USD ⭐ | 0.06298 | 61.82 | +1.67% | 1.15x | STRONG 71/100 | VERY_HIGH 73/100 | Watch |
| 4 | NIGHT/USD | 0.03911 | 49.84 | +0.03% | 0.83x | MODERATE 45/100 | HIGH 62/100 | Watch |
| 5 | RIVER/USD | 1.2367 | 41.97 | -0.06% | 0.99x | WEAK 21/100 | VERY_HIGH 79/100 | Do nothing |
| 6 | DGAI/USD | 0.69737 | 41.16 | -0.10% | 1.03x | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing |
| 7 | ALGO/USD | 0.10644 | 33.93 | -0.27% | 0.59x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06298 | 69.79 | +1.67% | 1.15x | 5374 | STRONG 75/100 | VERY_HIGH 73/100 | Watch |
| 2 | ZEC/USD ⭐ | 808.94 | 58.58 | +0.20% | 1.38x | 13871 | STRONG 84/100 | HIGH 55/100 | Watch |
| 3 | XMR/USD ⭐ | 390.22 | 50.75 | +0.56% | 3.19x | 9947 | STRONG 90/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XMR/USD, ZEC/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
