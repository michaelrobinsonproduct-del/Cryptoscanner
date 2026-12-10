# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T22:40:08.574804+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48663765659
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 07c3c14774ade6a989a57ae3b96596a6fafa7c7d (atomic ledger/results publication)
**Ledger generation:** 3728 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | APE/USD | 0.05125 | 80.774 | 68.348 | +5.37% | +0.33% | 2.08x | 3.9 | 2026-12-10T22:40:04.291669+00:00 | Not calibrated | STRONG 95/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | CAP/USD | 0.100704 | 80.318 | 84.961 | +8.13% | +0.51% | 0.28x | 0.6 | 2026-12-10T22:40:04.291669+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09792 | 63.968 | 79.635 | +4.09% | -2.24% | 0.55x | 7.1 | 2026-12-10T22:40:04.291669+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 4 | GRASS/USD | 0.3097 | 56.727 | 70.166 | +9.36% | -1.84% | 0.58x | 22.5 | 2026-12-10T22:40:04.291669+00:00 | Not calibrated | WEAK 23/100 | EXTREME 97/100 | Do nothing | WATCH |
| 5 | LTC/USD | 36.18 | 49.498 | 59.077 | +0.78% | -0.60% | 0.34x | 2.8 | 2026-12-10T22:40:04.291669+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | FET/USD | 0.0884 | 34.947 | 41.536 | +1.73% | -0.34% | 0.51x | 22.7 | 2026-12-10T22:40:04.291669+00:00 | Not calibrated | WEAK 12/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | PEARL/USD | 1.4584 | 34.748 | 38.146 | +1.38% | -0.54% | 0.93x | 8.2 | 2026-12-10T22:40:04.291669+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 84.961 | 0.100704 | +0.51% | 0.28x |
| 2 | ALGO/USD | 79.635 | 0.09792 | -2.24% | 0.55x |
| 3 | GRASS/USD | 70.166 | 0.3097 | -1.84% | 0.58x |
| 4 | APE/USD | 68.348 | 0.05125 | +0.33% | 2.08x |
| 5 | LTC/USD | 59.077 | 36.18 | -0.60% | 0.34x |
| 6 | FET/USD | 41.536 | 0.0884 | -0.34% | 0.51x |
| 7 | PEARL/USD | 38.146 | 1.4584 | -0.54% | 0.93x |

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

- Persisted scans: 3728; predictions: 35057; observations: 2257273.
- Matured sampled outcomes across 1/6/24/48h: 99384; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 652 (sampled only; not a success-rate estimate).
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

**Writer:** 48663765659 · **Generation:** 3728 · **Legacy run:** 48663765659
**Main quote time:** 2026-12-10T22:40:08.574804+00:00 · **Legacy report time:** 2026-12-10T22:40:55.898922+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.05125 | 80.77 | +0.33% | 2.08x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | CAP/USD | 0.100704 | 80.32 | +0.51% | 0.28x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 3 | ALGO/USD | 0.09792 | 63.97 | -2.24% | 0.55x | WEAK 37/100 | VERY_HIGH 80/100 | Do nothing |
| 4 | GRASS/USD | 0.3097 | 56.73 | -1.84% | 0.58x | WEAK 23/100 | EXTREME 97/100 | Do nothing |
| 5 | LTC/USD | 36.18 | 49.50 | -0.60% | 0.34x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | FET/USD | 0.0884 | 34.95 | -0.34% | 0.51x | WEAK 12/100 | EXTREME 88/100 | Do nothing |
| 7 | PEARL/USD | 1.4584 | 34.75 | -0.54% | 0.93x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.05133 | 76.95 | +0.33% | 2.08x | 6895 | STRONG 98/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** APE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
