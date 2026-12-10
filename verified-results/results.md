# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T11:49:33.904876+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48538441735
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 756df42e99c9e29a9be1c726e124fd72b0d372cf (atomic ledger/results publication)
**Ledger generation:** 3672 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 579; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FET/USD | 0.09 | 75.998 | 57.638 | +3.57% | +0.67% | 2.65x | 22.2 | 2026-12-10T11:49:29.139299+00:00 | Not calibrated | STRONG 83/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 25.679 | 67.072 | 73.295 | +3.32% | -0.19% | 0.47x | 8.6 | 2026-12-10T11:49:29.139299+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | TAO/USD | 150.9317 | 65.590 | 56.379 | +0.54% | -0.02% | 1.93x | 4.8 | 2026-12-10T11:49:29.139299+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.4835 | 54.685 | 46.478 | +3.12% | +0.05% | 1.80x | 16.2 | 2026-12-10T11:49:29.139299+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 5 | DOT/USD | 0.5432 | 46.345 | 52.679 | +0.87% | +0.26% | 0.24x | 3.7 | 2026-12-10T11:49:29.139299+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XDC/USD | 0.02436 | 31.812 | 41.602 | +1.80% | -1.06% | 0.55x | 8.2 | 2026-12-10T11:49:29.139299+00:00 | Not calibrated | WEAK 21/100 | EXTREME 85/100 | Do nothing | WATCH |
| 7 | CAP/USD | 0.093762 | 28.068 | 28.338 | +0.67% | -3.05% | 2.85x | 36.7 | 2026-12-10T11:49:29.139299+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 77/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 73.295 | 25.679 | -0.19% | 0.47x |
| 2 | FET/USD | 57.638 | 0.09 | +0.67% | 2.65x |
| 3 | TAO/USD | 56.379 | 150.9317 | -0.02% | 1.93x |
| 4 | DOT/USD | 52.679 | 0.5432 | +0.26% | 0.24x |
| 5 | PEARL/USD | 46.478 | 1.4835 | +0.05% | 1.80x |
| 6 | XDC/USD | 41.602 | 0.02436 | -1.06% | 0.55x |
| 7 | CAP/USD | 28.338 | 0.093762 | -3.05% | 2.85x |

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

- Persisted scans: 3672; predictions: 34472; observations: 2224339.
- Matured sampled outcomes across 1/6/24/48h: 97240; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48538441735 · **Generation:** 3672 · **Legacy run:** 48538441735
**Main quote time:** 2026-12-10T11:49:33.904876+00:00 · **Legacy report time:** 2026-12-10T11:50:19.433085+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD ⭐ | 0.09 | 76.00 | +0.67% | 2.65x | STRONG 93/100 | HIGH 67/100 | Consider small entry |
| 2 | VVV/USD | 25.679 | 67.07 | -0.19% | 0.47x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 3 | TAO/USD | 150.9317 | 65.59 | -0.02% | 1.93x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 4 | PEARL/USD ⭐ | 1.4835 | 54.69 | +0.05% | 1.80x | MODERATE 67/100 | HIGH 66/100 | Watch |
| 5 | DOT/USD | 0.5432 | 46.34 | +0.26% | 0.24x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 6 | XDC/USD | 0.02436 | 31.81 | -1.06% | 0.55x | WEAK 21/100 | EXTREME 85/100 | Do nothing |
| 7 | CAP/USD | 0.093762 | 28.07 | -3.05% | 2.85x | WEAK 29/100 | VERY_HIGH 77/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD ⭐ | 0.09 | 77.62 | +0.33% | 1.88x | 6609 | STRONG 89/100 | HIGH 61/100 | Consider small entry |
| 2 | TRUST/USD | 0.07856 | 66.77 | +2.13% | 4.83x | 6412 | STRONG 78/100 | HIGH 67/100 | Watch |
| 3 | PEARL/USD ⭐ | 1.4847 | 63.63 | +0.30% | 1.16x | 3962 | STRONG 72/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** FET/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
