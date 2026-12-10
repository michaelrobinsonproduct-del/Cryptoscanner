# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T12:30:12.176863+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48545257830
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bfedcf90ab2b7bd9c0c35cf4ea27f3db57124bde (atomic ledger/results publication)
**Ledger generation:** 3676 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 579; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.238 | 107.631 | 89.371 | +5.56% | +0.65% | 4.03x | 9.2 | 2026-12-10T12:30:03.581706+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | FET/USD | 0.0922 | 77.511 | 70.642 | +6.10% | +0.88% | 1.25x | 32.7 | 2026-12-10T12:30:03.581706+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | TAO/USD | 151.346 | 73.584 | 57.854 | +0.81% | +0.15% | 3.17x | 5.7 | 2026-12-10T12:30:03.581706+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 4 | DOT/USD | 0.5438 | 65.440 | 50.072 | +0.98% | +0.07% | 10.54x | 3.7 | 2026-12-10T12:30:03.581706+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TRUST/USD | 0.0799 | 53.553 | 54.688 | +3.90% | -0.75% | 1.26x | 20.0 | 2026-12-10T12:30:03.581706+00:00 | Not calibrated | WEAK 32/100 | HIGH 67/100 | Do nothing | WATCH |
| 6 | APE/USD | 0.04894 | 51.704 | 34.728 | +0.62% | +1.49% | 1.95x | 2.0 | 2026-12-10T12:30:03.581706+00:00 | Not calibrated | STRONG 71/100 | HIGH 67/100 | Watch | WATCH |
| 7 | XDC/USD | 0.02442 | 35.245 | 41.345 | +2.05% | +0.00% | 0.39x | 12.3 | 2026-12-10T12:30:03.581706+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 89.371 | 26.238 | +0.65% | 4.03x |
| 2 | FET/USD | 70.642 | 0.0922 | +0.88% | 1.25x |
| 3 | TAO/USD | 57.854 | 151.346 | +0.15% | 3.17x |
| 4 | TRUST/USD | 54.688 | 0.0799 | -0.75% | 1.26x |
| 5 | DOT/USD | 50.072 | 0.5438 | +0.07% | 10.54x |
| 6 | XDC/USD | 41.345 | 0.02442 | +0.00% | 0.39x |
| 7 | APE/USD | 34.728 | 0.04894 | +1.49% | 1.95x |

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

- Persisted scans: 3676; predictions: 34505; observations: 2226655.
- Matured sampled outcomes across 1/6/24/48h: 97344; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 17; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48545257830 · **Generation:** 3676 · **Legacy run:** 48545257830
**Main quote time:** 2026-12-10T12:30:12.176863+00:00 · **Legacy report time:** 2026-12-10T12:31:02.208688+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.238 | 107.63 | +0.65% | 4.03x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | FET/USD ⭐ | 0.0922 | 77.51 | +0.88% | 1.25x | STRONG 74/100 | VERY_HIGH 74/100 | Watch |
| 3 | TAO/USD ⭐ | 151.346 | 73.58 | +0.15% | 3.17x | STRONG 92/100 | HIGH 55/100 | Watch |
| 4 | DOT/USD ⭐ | 0.5438 | 65.44 | +0.07% | 10.54x | STRONG 88/100 | HIGH 55/100 | Watch |
| 5 | TRUST/USD | 0.0799 | 53.55 | -0.75% | 1.26x | WEAK 32/100 | HIGH 67/100 | Do nothing |
| 6 | APE/USD | 0.04894 | 51.70 | +1.49% | 1.95x | STRONG 71/100 | HIGH 67/100 | Watch |
| 7 | XDC/USD | 0.02442 | 35.24 | +0.00% | 0.39x | WEAK 33/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.283 | 94.96 | +0.65% | 4.03x | 11806 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | FET/USD ⭐ | 0.092 | 82.21 | +0.88% | 1.25x | 6695 | STRONG 76/100 | VERY_HIGH 74/100 | Watch |
| 3 | DOT/USD ⭐ | 0.5435 | 61.70 | +0.07% | 10.54x | 9497 | STRONG 86/100 | HIGH 55/100 | Watch |
| 4 | CAP/USD | 0.095104 | 59.04 | +1.08% | 1.24x | 17512 | MODERATE 55/100 | VERY_HIGH 74/100 | Watch |
| 5 | TAO/USD ⭐ | 151.346 | 58.30 | +0.15% | 3.17x | 9443 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, FET/USD, TAO/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
