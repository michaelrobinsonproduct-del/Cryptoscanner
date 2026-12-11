# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T03:20:04.899127+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48704295337
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b67544c6436d1a26557728f611fbe05723d86fda (atomic ledger/results publication)
**Ledger generation:** 3752 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 36.3 | 72.212 | 57.489 | +0.75% | -0.06% | 2.51x | 5.5 | 2026-12-11T03:19:59.131671+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | STRK/USD | 0.04423 | 66.039 | 68.704 | +4.96% | +0.39% | 0.54x | 15.8 | 2026-12-11T03:19:59.131671+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ZRO/USD | 0.662 | 56.618 | 35.502 | +1.22% | +1.22% | 5.35x | 15.1 | 2026-12-11T03:19:59.131671+00:00 | Not calibrated | STRONG 78/100 | HIGH 66/100 | Watch | WATCH |
| 4 | FET/USD | 0.0881 | 55.002 | 49.559 | +2.09% | +1.03% | 1.03x | 11.4 | 2026-12-11T03:19:59.131671+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XMR/USD | 347.43 | 53.721 | 54.995 | +1.15% | -0.88% | 1.31x | 8.3 | 2026-12-11T03:19:59.131671+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.09722 | 53.175 | 54.134 | +0.68% | +0.64% | 0.58x | 11.3 | 2026-12-11T03:19:59.131671+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0470289 | 42.673 | 44.668 | +0.28% | -0.35% | 0.98x | 0.6 | 2026-12-11T03:19:59.131671+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | XDC/USD | 0.02386 | 42.065 | 27.065 | +0.46% | +0.00% | 15.79x | 16.8 | 2026-12-11T03:19:59.131671+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |
| 9 | CAP/USD | 0.100644 | 36.359 | 28.321 | +0.34% | +0.62% | 1.49x | 26.6 | 2026-12-11T03:19:59.131671+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |
| 10 | PONS/USD | 0.1061 | 26.226 | 25.510 | +0.47% | -0.28% | 1.21x | 18.9 | 2026-12-11T03:19:59.131671+00:00 | Not calibrated | WEAK 18/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 68.704 | 0.04423 | +0.39% | 0.54x |
| 2 | LTC/USD | 57.489 | 36.3 | -0.06% | 2.51x |
| 3 | XMR/USD | 54.995 | 347.43 | -0.88% | 1.31x |
| 4 | ALGO/USD | 54.134 | 0.09722 | +0.64% | 0.58x |
| 5 | FET/USD | 49.559 | 0.0881 | +1.03% | 1.03x |
| 6 | XDG/USD | 44.668 | 0.0470289 | -0.35% | 0.98x |
| 7 | ZRO/USD | 35.502 | 0.662 | +1.22% | 5.35x |
| 8 | CAP/USD | 28.321 | 0.100644 | +0.62% | 1.49x |
| 9 | XDC/USD | 27.065 | 0.02386 | +0.00% | 15.79x |
| 10 | PONS/USD | 25.510 | 0.1061 | -0.28% | 1.21x |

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

- Persisted scans: 3752; predictions: 35278; observations: 2271549.
- Matured sampled outcomes across 1/6/24/48h: 100284; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 666 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48704295337 · **Generation:** 3752 · **Legacy run:** 48704295337
**Main quote time:** 2026-12-11T03:20:04.899127+00:00 · **Legacy report time:** 2026-12-11T03:20:41.490793+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 36.3 | 72.21 | -0.06% | 2.51x | STRONG 76/100 | HIGH 61/100 | Watch |
| 2 | STRK/USD ⭐ | 0.04423 | 66.04 | +0.39% | 0.54x | MODERATE 68/100 | VERY_HIGH 76/100 | Watch |
| 3 | ZRO/USD ⭐ | 0.662 | 56.62 | +1.22% | 5.35x | STRONG 88/100 | HIGH 66/100 | Consider small entry |
| 4 | FET/USD ⭐ | 0.0881 | 55.00 | +1.03% | 1.03x | MODERATE 68/100 | HIGH 68/100 | Watch |
| 5 | XMR/USD | 347.43 | 53.72 | -0.88% | 1.31x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 6 | ALGO/USD | 0.09722 | 53.17 | +0.64% | 0.58x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 7 | XDG/USD ⭐ | 0.0470289 | 42.67 | -0.35% | 0.98x | WEAK 36/100 | HIGH 68/100 | Watch |
| 8 | XDC/USD | 0.02386 | 42.07 | +0.00% | 15.79x | MODERATE 61/100 | HIGH 66/100 | Watch |
| 9 | CAP/USD ⭐ | 0.100644 | 36.36 | +0.62% | 1.49x | MODERATE 63/100 | HIGH 67/100 | Watch |
| 10 | PONS/USD | 0.1061 | 26.23 | -0.28% | 1.21x | WEAK 18/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04423 | 83.08 | +1.96% | 1.02x | 7413 | STRONG 82/100 | HIGH 68/100 | Watch |
| 2 | LTC/USD ⭐ | 36.3 | 64.72 | +0.78% | 2.72x | 14120 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 3 | FET/USD ⭐ | 0.0881 | 56.62 | +1.03% | 1.03x | 5751 | MODERATE 68/100 | HIGH 68/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0470366 | 51.63 | +0.30% | 1.74x | 5651 | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 5 | CAP/USD ⭐ | 0.100586 | 49.52 | +0.62% | 1.49x | 9995 | STRONG 80/100 | HIGH 55/100 | Watch |
| 6 | AVAX/USD | 5.597 | 41.91 | +0.29% | 1.64x | 3106 | MODERATE 66/100 | HIGH 55/100 | Watch |
| 7 | ZRO/USD ⭐ | 0.662 | 41.17 | +1.22% | 5.35x | 1454 | STRONG 76/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** LTC/USD, STRK/USD, ZRO/USD, FET/USD, XDG/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
