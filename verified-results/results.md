# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T15:44:27.983128+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47367250000
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 1e02aeb72eb1ca3474e22cf696d4c2ba6e14ecf0 (atomic ledger/results publication)
**Ledger generation:** 3016 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 597; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02621 | 89.941 | 81.419 | +9.21% | +0.15% | 1.78x | 11.4 | 2026-12-04T15:44:23.124672+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09945 | 86.254 | 90.792 | +5.83% | -0.43% | 0.76x | 10.1 | 2026-12-04T15:44:23.124672+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | STRK/USD | 0.03436 | 45.581 | 52.861 | +0.53% | -0.41% | 0.47x | 11.7 | 2026-12-04T15:44:23.124672+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 4 | STABLE/USD | 0.02283 | 40.998 | 57.376 | +5.45% | -2.09% | 0.41x | 26.3 | 2026-12-04T15:44:23.124672+00:00 | Not calibrated | WEAK 15/100 | EXTREME 97/100 | Do nothing | WATCH |
| 5 | MEGA/USD | 0.03732 | 40.819 | 29.677 | +1.33% | -0.40% | 2.31x | 21.4 | 2026-12-04T15:44:23.124672+00:00 | Not calibrated | WEAK 40/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | ARB/USD | 0.1206 | 39.222 | 40.627 | +0.50% | +0.58% | 0.57x | 8.3 | 2026-12-04T15:44:23.124672+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | LUNA/USD | 4.113e-05 | 34.656 | 20.263 | +0.98% | -0.12% | 5.09x | 36.4 | 2026-12-04T15:44:23.124672+00:00 | Not calibrated | WEAK 32/100 | EXTREME 85/100 | Do nothing | WATCH |
| 8 | WIF/USD | 0.1365 | 29.727 | 32.218 | +1.11% | +0.29% | 0.60x | 14.7 | 2026-12-04T15:44:23.124672+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 90.792 | 0.09945 | -0.43% | 0.76x |
| 2 | XDC/USD | 81.419 | 0.02621 | +0.15% | 1.78x |
| 3 | STABLE/USD | 57.376 | 0.02283 | -2.09% | 0.41x |
| 4 | STRK/USD | 52.861 | 0.03436 | -0.41% | 0.47x |
| 5 | ARB/USD | 40.627 | 0.1206 | +0.58% | 0.57x |
| 6 | WIF/USD | 32.218 | 0.1365 | +0.29% | 0.60x |
| 7 | MEGA/USD | 29.677 | 0.03732 | -0.40% | 2.31x |
| 8 | LUNA/USD | 20.263 | 4.113e-05 | -0.12% | 5.09x |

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

- Persisted scans: 3016; predictions: 27463; observations: 1829363.
- Matured sampled outcomes across 1/6/24/48h: 75615; gap abstentions: 30114. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47367250000 · **Generation:** 3016 · **Legacy run:** 47367250000
**Main quote time:** 2026-12-04T15:44:27.983128+00:00 · **Legacy report time:** 2026-12-04T15:44:49.744353+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD ⭐ | 0.02621 | 89.94 | +0.15% | 1.78x | STRONG 85/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD | 0.09945 | 86.25 | -0.43% | 0.76x | WEAK 43/100 | VERY_HIGH 74/100 | Watch |
| 3 | STRK/USD | 0.03436 | 45.58 | -0.41% | 0.47x | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing |
| 4 | STABLE/USD | 0.02283 | 41.00 | -2.09% | 0.41x | WEAK 15/100 | EXTREME 97/100 | Do nothing |
| 5 | MEGA/USD | 0.03732 | 40.82 | -0.40% | 2.31x | WEAK 40/100 | EXTREME 85/100 | Do nothing |
| 6 | ARB/USD | 0.1206 | 39.22 | +0.58% | 0.57x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 7 | LUNA/USD | 4.113e-05 | 34.66 | -0.12% | 5.09x | WEAK 32/100 | EXTREME 85/100 | Do nothing |
| 8 | WIF/USD | 0.1365 | 29.73 | +0.29% | 0.60x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD ⭐ | 0.02625 | 80.86 | +0.15% | 1.78x | 8215 | STRONG 80/100 | HIGH 61/100 | Watch |

**Same-run overlap:** XDC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
