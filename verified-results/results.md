# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T22:26:33.902864+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48887887625
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b4761c240a645cd8c4dfdeb9b87066e7c3ca50ae (atomic ledger/results publication)
**Ledger generation:** 3838 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEARL/USD | 1.6369 | 100.558 | 80.780 | +11.66% | +0.96% | 2.63x | 1.8 | 2026-12-11T22:26:25.409089+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | LTC/USD | 38.72 | 92.630 | 98.708 | +7.47% | -0.26% | 0.52x | 2.6 | 2026-12-11T22:26:25.409089+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | SENT/USD | 0.025602 | 77.614 | 72.569 | +10.31% | +0.04% | 1.48x | 7.0 | 2026-12-11T22:26:25.409089+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.1004 | 75.353 | 78.362 | +3.98% | +0.43% | 0.48x | 9.0 | 2026-12-11T22:26:25.409089+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5751 | 75.320 | 60.146 | +0.86% | +0.03% | 8.66x | 1.7 | 2026-12-11T22:26:25.409089+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XLM/USD | 0.122124 | 74.102 | 79.857 | +4.12% | +0.19% | 0.33x | 4.9 | 2026-12-11T22:26:25.409089+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | BCH/USD | 190.27 | 72.339 | 66.180 | +4.70% | +0.37% | 1.43x | 7.9 | 2026-12-11T22:26:25.409089+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0471085 | 68.106 | 52.731 | +0.45% | +0.08% | 2.50x | 0.2 | 2026-12-11T22:26:25.409089+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 9 | AUD/USD | 0.65208 | 51.205 | 40.444 | +0.47% | +0.00% | 2.07x | 4.3 | 2026-12-11T22:26:25.409089+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 10 | PAXG/USD | 3703.7 | 44.520 | 52.023 | +1.51% | -0.08% | 0.29x | 0.0 | 2026-12-11T22:26:25.409089+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ADA/USD | 0.12466 | 43.555 | 46.953 | +0.30% | -0.05% | 0.69x | 2.6 | 2026-12-11T22:26:25.409089+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | UNI/USD | 3.74 | 39.379 | 35.293 | +0.28% | +0.11% | 1.35x | 5.1 | 2026-12-11T22:26:25.409089+00:00 | Not calibrated | MODERATE 55/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 98.708 | 38.72 | -0.26% | 0.52x |
| 2 | PEARL/USD | 80.780 | 1.6369 | +0.96% | 2.63x |
| 3 | XLM/USD | 79.857 | 0.122124 | +0.19% | 0.33x |
| 4 | ALGO/USD | 78.362 | 0.1004 | +0.43% | 0.48x |
| 5 | SENT/USD | 72.569 | 0.025602 | +0.04% | 1.48x |
| 6 | BCH/USD | 66.180 | 190.27 | +0.37% | 1.43x |
| 7 | SUI/USD | 60.146 | 0.5751 | +0.03% | 8.66x |
| 8 | XDG/USD | 52.731 | 0.0471085 | +0.08% | 2.50x |
| 9 | PAXG/USD | 52.023 | 3703.7 | -0.08% | 0.29x |
| 10 | ADA/USD | 46.953 | 0.12466 | -0.05% | 0.69x |
| 11 | AUD/USD | 40.444 | 0.65208 | +0.00% | 2.07x |
| 12 | UNI/USD | 35.293 | 3.74 | +0.11% | 1.35x |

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

- Persisted scans: 3838; predictions: 36307; observations: 2322926.
- Matured sampled outcomes across 1/6/24/48h: 104414; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 748 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48887887625 · **Generation:** 3838 · **Legacy run:** 48887887625
**Main quote time:** 2026-12-11T22:26:33.902864+00:00 · **Legacy report time:** 2026-12-11T22:27:23.982231+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.6369 | 100.56 | +0.96% | 2.63x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD | 38.72 | 92.63 | -0.26% | 0.52x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 3 | SENT/USD | 0.025602 | 77.61 | +0.04% | 1.48x | STRONG 74/100 | HIGH 67/100 | Watch |
| 4 | ALGO/USD | 0.1004 | 75.35 | +0.43% | 0.48x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 5 | SUI/USD | 0.5751 | 75.32 | +0.03% | 8.66x | STRONG 83/100 | HIGH 55/100 | Watch |
| 6 | XLM/USD | 0.122124 | 74.10 | +0.19% | 0.33x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 7 | BCH/USD ⭐ | 190.27 | 72.34 | +0.37% | 1.43x | STRONG 91/100 | HIGH 55/100 | Watch |
| 8 | XDG/USD | 0.0471085 | 68.11 | +0.08% | 2.50x | STRONG 79/100 | HIGH 55/100 | Watch |
| 9 | AUD/USD | 0.65208 | 51.20 | +0.00% | 2.07x | STRONG 71/100 | HIGH 55/100 | Watch |
| 10 | PAXG/USD | 3703.7 | 44.52 | -0.08% | 0.29x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ADA/USD | 0.12466 | 43.56 | -0.05% | 0.69x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | UNI/USD | 3.74 | 39.38 | +0.11% | 1.35x | MODERATE 55/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.6075 | 92.10 | +0.96% | 2.63x | 8381 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | BCH/USD ⭐ | 190.59 | 76.49 | +0.37% | 1.43x | 2397 | STRONG 93/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PEARL/USD, BCH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
