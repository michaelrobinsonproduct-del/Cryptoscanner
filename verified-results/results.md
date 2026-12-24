# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T01:39:43.575658+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51482846290
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0d09b030e2492031892dc897068f37183d7c35cf (atomic ledger/results publication)
**Ledger generation:** 5219 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 169.9083 | 59.685 | 57.371 | +0.68% | +0.31% | 1.08x | 4.7 | 2026-12-24T01:39:38.722327+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 2 | HYPE/USD | 68.36 | 55.391 | 55.900 | +0.34% | -0.01% | 0.96x | 2.9 | 2026-12-24T01:39:38.722327+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 3 | ONDO/USD | 0.16247 | 47.487 | 38.393 | +0.54% | -0.06% | 1.94x | 8.0 | 2026-12-24T01:39:38.722327+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 4 | VVV/USD | 32.593 | 45.309 | 47.641 | +0.60% | +0.22% | 0.66x | 8.0 | 2026-12-24T01:39:38.722327+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.4445 | 39.798 | 38.457 | +0.86% | -0.46% | 1.37x | 7.6 | 2026-12-24T01:39:38.722327+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.899e-06 | 38.980 | 40.676 | +0.36% | +0.26% | 0.70x | 5.1 | 2026-12-24T01:39:38.722327+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | LINK/USD | 7.74112 | 34.291 | 41.524 | +0.39% | +0.06% | 0.25x | 2.7 | 2026-12-24T01:39:38.722327+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 57.371 | 169.9083 | +0.31% | 1.08x |
| 2 | HYPE/USD | 55.900 | 68.36 | -0.01% | 0.96x |
| 3 | VVV/USD | 47.641 | 32.593 | +0.22% | 0.66x |
| 4 | LINK/USD | 41.524 | 7.74112 | +0.06% | 0.25x |
| 5 | PEPE/USD | 40.676 | 3.899e-06 | +0.26% | 0.70x |
| 6 | PEARL/USD | 38.457 | 1.4445 | -0.46% | 1.37x |
| 7 | ONDO/USD | 38.393 | 0.16247 | -0.06% | 1.94x |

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

- Persisted scans: 5219; predictions: 50401; observations: 3151884.
- Matured sampled outcomes across 1/6/24/48h: 148823; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1076 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51482846290 · **Generation:** 5219 · **Legacy run:** 51482846290
**Main quote time:** 2026-12-24T01:39:43.575658+00:00 · **Legacy report time:** 2026-12-24T01:40:37.968023+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 169.9083 | 59.69 | +0.31% | 1.08x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 2 | HYPE/USD ⭐ | 68.36 | 55.39 | -0.01% | 0.96x | WEAK 43/100 | HIGH 68/100 | Watch |
| 3 | ONDO/USD ⭐ | 0.16247 | 47.49 | -0.06% | 1.94x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 4 | VVV/USD | 32.593 | 45.31 | +0.22% | 0.66x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 5 | PEARL/USD | 1.4445 | 39.80 | -0.46% | 1.37x | WEAK 40/100 | HIGH 66/100 | Watch |
| 6 | PEPE/USD | 3.899e-06 | 38.98 | +0.26% | 0.70x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 7 | LINK/USD | 7.74112 | 34.29 | +0.06% | 0.25x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 68.36 | 51.27 | +0.21% | 1.11x | 12757 | STRONG 71/100 | HIGH 62/100 | Watch |
| 2 | ONDO/USD ⭐ | 0.16298 | 48.50 | +1.00% | 3.08x | 8184 | STRONG 89/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, ONDO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
