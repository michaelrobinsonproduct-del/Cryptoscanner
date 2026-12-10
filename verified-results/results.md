# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T20:11:13.468097+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48635634523
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d89d083b9d887887c74fd7852692a50bbc1488c6 (atomic ledger/results publication)
**Ledger generation:** 3715 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 593; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09782 | 76.456 | 69.072 | +3.99% | -0.81% | 2.14x | 17.4 | 2026-12-10T20:11:07.736670+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 2 | APE/USD | 0.0512 | 71.715 | 62.830 | +5.26% | +0.00% | 1.89x | 13.6 | 2026-12-10T20:11:07.736670+00:00 | Not calibrated | MODERATE 66/100 | HIGH 66/100 | Watch | WATCH |
| 3 | LTC/USD | 36.05 | 71.261 | 55.149 | +0.42% | +0.22% | 2.87x | 5.6 | 2026-12-10T20:11:07.736670+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | GRASS/USD | 0.303 | 69.635 | 72.020 | +6.99% | -0.82% | 1.17x | 16.5 | 2026-12-10T20:11:07.736670+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | FET/USD | 0.0896 | 68.243 | 52.683 | +3.11% | +0.11% | 2.56x | 22.4 | 2026-12-10T20:11:07.736670+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 6 | STRK/USD | 0.04417 | 55.433 | 53.287 | +2.53% | +0.20% | 1.11x | 13.6 | 2026-12-10T20:11:07.736670+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 7 | MORPHO/USD | 1.30311 | 40.688 | 36.577 | +1.60% | +0.51% | 1.16x | 12.1 | 2026-12-10T20:11:07.736670+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 8 | ZBCN/USD | 0.001359 | 31.433 | 32.533 | +2.33% | +0.30% | 0.74x | 29.5 | 2026-12-10T20:11:07.736670+00:00 | Not calibrated | WEAK 36/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | AKE/USD | 0.00055051 | 11.375 | 20.901 | +0.97% | -0.80% | 0.45x | 34.7 | 2026-12-10T20:11:07.736670+00:00 | Not calibrated | WEAK 1/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GRASS/USD | 72.020 | 0.303 | -0.82% | 1.17x |
| 2 | ALGO/USD | 69.072 | 0.09782 | -0.81% | 2.14x |
| 3 | APE/USD | 62.830 | 0.0512 | +0.00% | 1.89x |
| 4 | LTC/USD | 55.149 | 36.05 | +0.22% | 2.87x |
| 5 | STRK/USD | 53.287 | 0.04417 | +0.20% | 1.11x |
| 6 | FET/USD | 52.683 | 0.0896 | +0.11% | 2.56x |
| 7 | MORPHO/USD | 36.577 | 1.30311 | +0.51% | 1.16x |
| 8 | ZBCN/USD | 32.533 | 0.001359 | +0.30% | 0.74x |
| 9 | AKE/USD | 20.901 | 0.00055051 | -0.80% | 0.45x |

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

- Persisted scans: 3715; predictions: 34954; observations: 2249543.
- Matured sampled outcomes across 1/6/24/48h: 98755; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 652 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48635634523 · **Generation:** 3715 · **Legacy run:** 48635634523
**Main quote time:** 2026-12-10T20:11:13.468097+00:00 · **Legacy report time:** 2026-12-10T20:12:03.685197+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09782 | 76.46 | -0.81% | 2.14x | MODERATE 63/100 | HIGH 67/100 | Watch |
| 2 | APE/USD | 0.0512 | 71.72 | +0.00% | 1.89x | MODERATE 66/100 | HIGH 66/100 | Watch |
| 3 | LTC/USD ⭐ | 36.05 | 71.26 | +0.22% | 2.87x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | GRASS/USD | 0.303 | 69.63 | -0.82% | 1.17x | WEAK 40/100 | VERY_HIGH 79/100 | Watch |
| 5 | FET/USD ⭐ | 0.0896 | 68.24 | +0.11% | 2.56x | STRONG 79/100 | HIGH 67/100 | Watch |
| 6 | STRK/USD ⭐ | 0.04417 | 55.43 | +0.20% | 1.11x | MODERATE 68/100 | HIGH 68/100 | Watch |
| 7 | MORPHO/USD ⭐ | 1.30311 | 40.69 | +0.51% | 1.16x | MODERATE 60/100 | VERY_HIGH 80/100 | Watch |
| 8 | ZBCN/USD | 0.001359 | 31.43 | +0.30% | 0.74x | WEAK 36/100 | EXTREME 94/100 | Do nothing |
| 9 | AKE/USD | 0.00055051 | 11.37 | -0.80% | 0.45x | WEAK 1/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD ⭐ | 0.0896 | 73.14 | +0.11% | 2.56x | 6435 | STRONG 82/100 | HIGH 67/100 | Watch |
| 2 | STRK/USD ⭐ | 0.04416 | 60.56 | +0.20% | 1.11x | 7272 | MODERATE 65/100 | VERY_HIGH 74/100 | Watch |
| 3 | LTC/USD ⭐ | 36.06 | 54.38 | +0.22% | 2.87x | 13383 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 4 | MORPHO/USD ⭐ | 1.3039 | 47.97 | +0.51% | 1.16x | 3293 | MODERATE 69/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** LTC/USD, FET/USD, STRK/USD, MORPHO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
