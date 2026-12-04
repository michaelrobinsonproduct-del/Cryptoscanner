# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T10:39:07.684611+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47317211332
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 0ab603a01c6f2256cdc5997a2e5bb7d40342fb5f (atomic ledger/results publication)
**Ledger generation:** 2987 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.1012 | 103.621 | 91.601 | +7.69% | +2.53% | 0.94x | 16.8 | 2026-12-04T10:39:01.257308+00:00 | Not calibrated | STRONG 75/100 | HIGH 68/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 2.8048 | 85.053 | 56.000 | +9.39% | +2.81% | 8.93x | 44.7 | 2026-12-04T10:39:01.257308+00:00 | Not calibrated | STRONG 83/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | ASTER/USD | 0.40428 | 66.550 | 45.272 | +0.61% | +1.26% | 5.09x | 8.9 | 2026-12-04T10:39:01.257308+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 4 | STABLE/USD | 0.02295 | 61.983 | 67.545 | +6.00% | +0.40% | 0.25x | 13.1 | 2026-12-04T10:39:01.257308+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | WIF/USD | 0.1377 | 43.788 | 35.202 | +2.00% | +1.47% | 1.12x | 21.8 | 2026-12-04T10:39:01.257308+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | BILL/USD | 0.004469 | 40.587 | 39.014 | +1.55% | +1.03% | 0.64x | 11.2 | 2026-12-04T10:39:01.257308+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | CAP/USD | 0.090282 | 39.432 | 31.393 | +0.26% | -0.04% | 1.82x | 5.9 | 2026-12-04T10:39:01.257308+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 8 | DCR/USD | 9.859 | 36.711 | 33.794 | +0.58% | +0.60% | 0.99x | 3.0 | 2026-12-04T10:39:01.257308+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 91.601 | 0.1012 | +2.53% | 0.94x |
| 2 | STABLE/USD | 67.545 | 0.02295 | +0.40% | 0.25x |
| 3 | PIEVERSE/USD | 56.000 | 2.8048 | +2.81% | 8.93x |
| 4 | ASTER/USD | 45.272 | 0.40428 | +1.26% | 5.09x |
| 5 | BILL/USD | 39.014 | 0.004469 | +1.03% | 0.64x |
| 6 | WIF/USD | 35.202 | 0.1377 | +1.47% | 1.12x |
| 7 | DCR/USD | 33.794 | 9.859 | +0.60% | 0.99x |
| 8 | CAP/USD | 31.393 | 0.090282 | -0.04% | 1.82x |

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

- Persisted scans: 2987; predictions: 27251; observations: 1812044.
- Matured sampled outcomes across 1/6/24/48h: 75022; gap abstentions: 29780. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47317211332 · **Generation:** 2987 · **Legacy run:** 47317211332
**Main quote time:** 2026-12-04T10:39:07.684611+00:00 · **Legacy report time:** 2026-12-04T10:39:47.199468+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.1012 | 103.62 | +2.53% | 0.94x | STRONG 75/100 | HIGH 68/100 | Watch |
| 2 | PIEVERSE/USD | 2.8048 | 85.05 | +2.81% | 8.93x | STRONG 83/100 | VERY_HIGH 82/100 | Watch |
| 3 | ASTER/USD ⭐ | 0.40428 | 66.55 | +1.26% | 5.09x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 4 | STABLE/USD | 0.02295 | 61.98 | +0.40% | 0.25x | MODERATE 56/100 | VERY_HIGH 81/100 | Watch |
| 5 | WIF/USD ⭐ | 0.1377 | 43.79 | +1.47% | 1.12x | MODERATE 57/100 | VERY_HIGH 79/100 | Watch |
| 6 | BILL/USD | 0.004469 | 40.59 | +1.03% | 0.64x | MODERATE 45/100 | VERY_HIGH 81/100 | Watch |
| 7 | CAP/USD | 0.090282 | 39.43 | -0.04% | 1.82x | WEAK 40/100 | HIGH 66/100 | Watch |
| 8 | DCR/USD | 9.859 | 36.71 | +0.60% | 0.99x | MODERATE 48/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ASTER/USD ⭐ | 0.40555 | 56.35 | +1.26% | 5.09x | 10576 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 2 | WIF/USD ⭐ | 0.1377 | 48.44 | +1.47% | 1.12x | 2192 | MODERATE 64/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** ASTER/USD, WIF/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
