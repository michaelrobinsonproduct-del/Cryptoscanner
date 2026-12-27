# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T22:11:59.857168+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52178389272
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1acd241e740ed81c58cd6979eddac164671687bd (atomic ledger/results publication)
**Ledger generation:** 5611 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003393 | 81.438 | 80.166 | +8.44% | +1.49% | 0.38x | 5.9 | 2026-12-27T22:11:52.085266+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | XMR/USD | 403.4 | 81.369 | 78.971 | +3.67% | +0.40% | 1.04x | 3.5 | 2026-12-27T22:11:52.085266+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03975 | 66.709 | 69.507 | +3.68% | +0.66% | 0.39x | 2.5 | 2026-12-27T22:11:52.085266+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.71766 | 61.824 | 66.258 | +4.15% | -0.71% | 0.91x | 11.7 | 2026-12-27T22:11:52.085266+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 5 | HYPE/USD | 70.19 | 59.799 | 60.566 | +1.01% | +0.66% | 0.59x | 1.4 | 2026-12-27T22:11:52.085266+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XBT/USD | 49810 | 56.442 | 62.259 | +1.04% | +0.30% | 0.27x | 0.0 | 2026-12-27T22:11:52.085266+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 60.45 | 56.352 | 59.537 | +0.88% | +0.32% | 0.52x | 3.3 | 2026-12-27T22:11:52.085266+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ZEC/USD | 809.4 | 56.085 | 57.916 | +0.72% | +0.98% | 0.33x | 4.2 | 2026-12-27T22:11:52.085266+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ETH/USD | 1590.62 | 55.814 | 59.539 | +0.79% | +0.38% | 0.44x | 2.0 | 2026-12-27T22:11:52.085266+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | UNI/USD | 4.5871 | 49.981 | 46.385 | +0.95% | +0.82% | 0.95x | 5.9 | 2026-12-27T22:11:52.085266+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 11 | TRX/USD | 0.286452 | 33.429 | 35.175 | +0.26% | +0.03% | 0.81x | 1.3 | 2026-12-27T22:11:52.085266+00:00 | Not calibrated | WEAK 37/100 | HIGH 67/100 | Watch | WATCH |
| 12 | BNB/USD | 468.24 | 30.682 | 33.532 | +0.35% | +0.38% | 0.53x | 2.8 | 2026-12-27T22:11:52.085266+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 80.166 | 0.003393 | +1.49% | 0.38x |
| 2 | XMR/USD | 78.971 | 403.4 | +0.40% | 1.04x |
| 3 | NIGHT/USD | 69.507 | 0.03975 | +0.66% | 0.39x |
| 4 | DGAI/USD | 66.258 | 0.71766 | -0.71% | 0.91x |
| 5 | XBT/USD | 62.259 | 49810 | +0.30% | 0.27x |
| 6 | HYPE/USD | 60.566 | 70.19 | +0.66% | 0.59x |
| 7 | ETH/USD | 59.539 | 1590.62 | +0.38% | 0.44x |
| 8 | SOL/USD | 59.537 | 60.45 | +0.32% | 0.52x |
| 9 | ZEC/USD | 57.916 | 809.4 | +0.98% | 0.33x |
| 10 | UNI/USD | 46.385 | 4.5871 | +0.82% | 0.95x |
| 11 | TRX/USD | 35.175 | 0.286452 | +0.03% | 0.81x |
| 12 | BNB/USD | 33.532 | 468.24 | +0.38% | 0.53x |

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

- Persisted scans: 5611; predictions: 54199; observations: 3388339.
- Matured sampled outcomes across 1/6/24/48h: 164461; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52178389272 · **Generation:** 5611 · **Legacy run:** 52178389272
**Main quote time:** 2026-12-27T22:11:59.857168+00:00 · **Legacy report time:** 2026-12-27T22:12:32.053396+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.003393 | 81.44 | +1.49% | 0.38x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 2 | XMR/USD ⭐ | 403.4 | 81.37 | +0.40% | 1.04x | STRONG 86/100 | HIGH 62/100 | Watch |
| 3 | NIGHT/USD | 0.03975 | 66.71 | +0.66% | 0.39x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 4 | DGAI/USD | 0.71766 | 61.82 | -0.71% | 0.91x | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing |
| 5 | HYPE/USD | 70.19 | 59.80 | +0.66% | 0.59x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 6 | XBT/USD | 49810 | 56.44 | +0.30% | 0.27x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD | 60.45 | 56.35 | +0.32% | 0.52x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 8 | ZEC/USD | 809.4 | 56.08 | +0.98% | 0.33x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 9 | ETH/USD | 1590.62 | 55.81 | +0.38% | 0.44x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 10 | UNI/USD | 4.5871 | 49.98 | +0.82% | 0.95x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 11 | TRX/USD | 0.286452 | 33.43 | +0.03% | 0.81x | WEAK 37/100 | HIGH 67/100 | Watch |
| 12 | BNB/USD | 468.24 | 30.68 | +0.38% | 0.53x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 403.4 | 91.98 | +0.40% | 1.04x | 9939 | STRONG 91/100 | HIGH 62/100 | Watch |
| 2 | RIVER/USD | 1.3741 | 80.24 | +2.15% | 1.58x | 2671 | STRONG 80/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
