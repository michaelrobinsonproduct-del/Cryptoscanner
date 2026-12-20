# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T16:22:11.322968+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50648878354
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b62783df7a4c19a366160b7c6741134c8bb786ce (atomic ledger/results publication)
**Ledger generation:** 4797 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04082 | 84.869 | 73.156 | +4.64% | +1.31% | 1.52x | 2.4 | 2026-12-20T16:22:05.581277+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.10823 | 76.611 | 62.470 | +3.59% | +0.37% | 2.23x | 10.1 | 2026-12-20T16:22:05.581277+00:00 | Not calibrated | STRONG 88/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | PIEVERSE/USD | 3.8601 | 76.422 | 77.613 | +7.36% | -0.78% | 1.27x | 2.1 | 2026-12-20T16:22:05.581277+00:00 | Not calibrated | MODERATE 48/100 | HIGH 66/100 | Watch | WATCH |
| 4 | PROS/USD | 0.6691 | 67.269 | 68.496 | +11.44% | -0.40% | 1.08x | 18.0 | 2026-12-20T16:22:05.581277+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1622 | 59.162 | 64.230 | +5.46% | +0.49% | 0.25x | 12.3 | 2026-12-20T16:22:05.581277+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | LUNA/USD | 3.855e-05 | 48.041 | 34.981 | +2.44% | -0.39% | 5.66x | 26.0 | 2026-12-20T16:22:05.581277+00:00 | Not calibrated | WEAK 44/100 | EXTREME 85/100 | Do nothing | WATCH |
| 7 | PEARL/USD | 1.5017 | 40.391 | 39.946 | +2.68% | +0.04% | 1.02x | 29.3 | 2026-12-20T16:22:05.581277+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | BCH/USD | 184.84 | 29.994 | 34.421 | +0.62% | +0.20% | 0.46x | 6.0 | 2026-12-20T16:22:05.581277+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PIEVERSE/USD | 77.613 | 3.8601 | -0.78% | 1.27x |
| 2 | NIGHT/USD | 73.156 | 0.04082 | +1.31% | 1.52x |
| 3 | PROS/USD | 68.496 | 0.6691 | -0.40% | 1.08x |
| 4 | PONS/USD | 64.230 | 0.1622 | +0.49% | 0.25x |
| 5 | ALGO/USD | 62.470 | 0.10823 | +0.37% | 2.23x |
| 6 | PEARL/USD | 39.946 | 1.5017 | +0.04% | 1.02x |
| 7 | LUNA/USD | 34.981 | 3.855e-05 | -0.39% | 5.66x |
| 8 | BCH/USD | 34.421 | 184.84 | +0.20% | 0.46x |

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

- Persisted scans: 4797; predictions: 47179; observations: 2898537.
- Matured sampled outcomes across 1/6/24/48h: 139351; gap abstentions: 45858. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50648878354 · **Generation:** 4797 · **Legacy run:** 50648878354
**Main quote time:** 2026-12-20T16:22:11.322968+00:00 · **Legacy report time:** 2026-12-20T16:22:45.499355+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04082 | 84.87 | +1.31% | 1.52x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10823 | 76.61 | +0.37% | 2.23x | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 3 | PIEVERSE/USD | 3.8601 | 76.42 | -0.78% | 1.27x | MODERATE 48/100 | HIGH 66/100 | Watch |
| 4 | PROS/USD | 0.6691 | 67.27 | -0.40% | 1.08x | WEAK 39/100 | VERY_HIGH 79/100 | Watch |
| 5 | PONS/USD | 0.1622 | 59.16 | +0.49% | 0.25x | MODERATE 55/100 | VERY_HIGH 81/100 | Watch |
| 6 | LUNA/USD | 3.855e-05 | 48.04 | -0.39% | 5.66x | WEAK 44/100 | EXTREME 85/100 | Do nothing |
| 7 | PEARL/USD | 1.5017 | 40.39 | +0.04% | 1.02x | WEAK 35/100 | VERY_HIGH 79/100 | Watch |
| 8 | BCH/USD | 184.84 | 29.99 | +0.20% | 0.46x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04097 | 93.30 | +1.31% | 1.52x | 16532 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.1086 | 82.92 | +0.37% | 2.23x | 7281 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | VET/USD | 0.00471 | 67.53 | +1.39% | 1.90x | 2330 | STRONG 74/100 | HIGH 66/100 | Watch |

**Same-run overlap:** NIGHT/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
