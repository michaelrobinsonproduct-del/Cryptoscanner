# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T00:40:43.115311+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49185908918
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 702e7078e96b9a234120f32bf0de48d7de7b1ef9 (atomic ledger/results publication)
**Ledger generation:** 4055 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.641e-06 | 39.185 | 37.801 | +0.61% | -0.49% | 1.38x | 5.5 | 2026-12-14T00:40:35.233169+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 2 | UNI/USD | 3.9734 | 33.608 | 43.294 | +0.44% | -0.64% | 0.35x | 8.1 | 2026-12-14T00:40:35.233169+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | ALGO/USD | 0.09327 | 31.768 | 38.658 | +0.34% | +0.43% | 0.10x | 9.7 | 2026-12-14T00:40:35.233169+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1015 | 23.903 | 31.904 | +0.79% | -0.78% | 0.59x | 19.7 | 2026-12-14T00:40:35.233169+00:00 | Not calibrated | WEAK 12/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | AVAX/USD | 5.76 | 23.792 | 33.545 | +0.26% | -0.29% | 0.17x | 3.5 | 2026-12-14T00:40:35.233169+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | UNI/USD | 43.294 | 3.9734 | -0.64% | 0.35x |
| 2 | ALGO/USD | 38.658 | 0.09327 | +0.43% | 0.10x |
| 3 | PEPE/USD | 37.801 | 3.641e-06 | -0.49% | 1.38x |
| 4 | AVAX/USD | 33.545 | 5.76 | -0.29% | 0.17x |
| 5 | ENA/USD | 31.904 | 0.1015 | -0.78% | 0.59x |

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

- Persisted scans: 4055; predictions: 38874; observations: 2453466.
- Matured sampled outcomes across 1/6/24/48h: 114799; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 974 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 19; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49185908918 · **Generation:** 4055 · **Legacy run:** 49185908918
**Main quote time:** 2026-12-14T00:40:43.115311+00:00 · **Legacy report time:** 2026-12-14T00:41:18.111132+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 3.641e-06 | 39.18 | -0.49% | 1.38x | WEAK 40/100 | HIGH 66/100 | Watch |
| 2 | UNI/USD | 3.9734 | 33.61 | -0.64% | 0.35x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | ALGO/USD | 0.09327 | 31.77 | +0.43% | 0.10x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 4 | ENA/USD | 0.1015 | 23.90 | -0.78% | 0.59x | WEAK 12/100 | EXTREME 87/100 | Do nothing |
| 5 | AVAX/USD | 5.76 | 23.79 | -0.29% | 0.17x | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00681 | 38.97 | +0.44% | 2.03x | 3282 | MODERATE 69/100 | HIGH 66/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
