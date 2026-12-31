# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T16:59:02.263035+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53001759166
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 822d9a52800d93a1a37bd9f1a74d670bd02a8e42 (atomic ledger/results publication)
**Ledger generation:** 6069 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 70.06 | 99.901 | 95.438 | +5.88% | +0.46% | 1.22x | 1.4 | 2026-12-31T16:58:53.945744+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ZEC/USD | 1011.7 | 80.531 | 80.631 | +3.94% | +0.63% | 0.68x | 3.9 | 2026-12-31T16:58:53.945744+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | SOMI/USD | 0.1917 | 68.216 | 70.947 | +9.79% | -0.05% | 0.75x | 10.4 | 2026-12-31T16:58:53.945744+00:00 | Not calibrated | WEAK 34/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | ACU/USD | 0.1113 | 64.690 | 71.054 | +5.90% | +0.09% | 0.32x | 9.0 | 2026-12-31T16:58:53.945744+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | STRK/USD | 0.07487 | 64.241 | 57.820 | +1.74% | -0.24% | 1.76x | 18.7 | 2026-12-31T16:58:53.945744+00:00 | Not calibrated | MODERATE 47/100 | HIGH 67/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.003566 | 59.243 | 63.632 | +2.41% | -0.06% | 0.59x | 8.4 | 2026-12-31T16:58:53.945744+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ATOM/USD | 0.9522 | 56.642 | 54.682 | +3.97% | -0.14% | 1.26x | 11.5 | 2026-12-31T16:58:53.945744+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.09877 | 51.585 | 61.318 | +1.48% | -0.64% | 0.34x | 8.1 | 2026-12-31T16:58:53.945744+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PAXG/USD | 3553.75 | 44.451 | 50.922 | +1.33% | +0.04% | 0.33x | 1.6 | 2026-12-31T16:58:53.945744+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | GRASS/USD | 0.3396 | 43.540 | 49.252 | +2.91% | -1.03% | 0.94x | 11.8 | 2026-12-31T16:58:53.945744+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 11 | PEARL/USD | 1.4418 | 35.572 | 37.163 | +0.56% | +0.47% | 0.60x | 5.6 | 2026-12-31T16:58:53.945744+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | XDC/USD | 0.02276 | 34.486 | 26.495 | +0.26% | -0.09% | 1.84x | 13.2 | 2026-12-31T16:58:53.945744+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 95.438 | 70.06 | +0.46% | 1.22x |
| 2 | ZEC/USD | 80.631 | 1011.7 | +0.63% | 0.68x |
| 3 | ACU/USD | 71.054 | 0.1113 | +0.09% | 0.32x |
| 4 | SOMI/USD | 70.947 | 0.1917 | -0.05% | 0.75x |
| 5 | PUMP/USD | 63.632 | 0.003566 | -0.06% | 0.59x |
| 6 | CC/USD | 61.318 | 0.09877 | -0.64% | 0.34x |
| 7 | STRK/USD | 57.820 | 0.07487 | -0.24% | 1.76x |
| 8 | ATOM/USD | 54.682 | 0.9522 | -0.14% | 1.26x |
| 9 | PAXG/USD | 50.922 | 3553.75 | +0.04% | 0.33x |
| 10 | GRASS/USD | 49.252 | 0.3396 | -1.03% | 0.94x |
| 11 | PEARL/USD | 37.163 | 1.4418 | +0.47% | 0.60x |
| 12 | XDC/USD | 26.495 | 0.02276 | -0.09% | 1.84x |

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

- Persisted scans: 6069; predictions: 58848; observations: 3665288.
- Matured sampled outcomes across 1/6/24/48h: 181363; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1280 (sampled only; not a success-rate estimate).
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

**Writer:** 53001759166 · **Generation:** 6069 · **Legacy run:** 53001759166
**Main quote time:** 2026-12-31T16:59:02.263035+00:00 · **Legacy report time:** 2026-12-31T16:59:54.588666+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.06 | 99.90 | +0.46% | 1.22x | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | ZEC/USD | 1011.7 | 80.53 | +0.63% | 0.68x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 3 | SOMI/USD | 0.1917 | 68.22 | -0.05% | 0.75x | WEAK 34/100 | EXTREME 86/100 | Do nothing |
| 4 | ACU/USD | 0.1113 | 64.69 | +0.09% | 0.32x | MODERATE 52/100 | VERY_HIGH 75/100 | Watch |
| 5 | STRK/USD | 0.07487 | 64.24 | -0.24% | 1.76x | MODERATE 47/100 | HIGH 67/100 | Watch |
| 6 | PUMP/USD | 0.003566 | 59.24 | -0.06% | 0.59x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 7 | ATOM/USD | 0.9522 | 56.64 | -0.14% | 1.26x | WEAK 33/100 | VERY_HIGH 72/100 | Do nothing |
| 8 | CC/USD | 0.09877 | 51.59 | -0.64% | 0.34x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PAXG/USD | 3553.75 | 44.45 | +0.04% | 0.33x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 10 | GRASS/USD | 0.3396 | 43.54 | -1.03% | 0.94x | WEAK 22/100 | VERY_HIGH 83/100 | Do nothing |
| 11 | PEARL/USD | 1.4418 | 35.57 | +0.47% | 0.60x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |
| 12 | XDC/USD | 0.02276 | 34.49 | -0.09% | 1.84x | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 69.97 | 96.53 | +0.46% | 1.22x | 19272 | STRONG 93/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
