# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T23:39:18.464389+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48673685531
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 45928850e43454e99d551dc54167f25b8e11dbc7 (atomic ledger/results publication)
**Ledger generation:** 3733 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GRASS/USD | 0.3119 | 66.979 | 72.120 | +10.13% | -0.22% | 0.60x | 19.2 | 2026-12-10T23:39:15.495817+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 2 | ALGO/USD | 0.09562 | 46.825 | 60.778 | +1.65% | -1.18% | 0.20x | 11.5 | 2026-12-10T23:39:15.495817+00:00 | Not calibrated | WEAK 23/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | APE/USD | 0.05068 | 40.428 | 53.147 | +4.19% | -1.13% | 0.29x | 17.8 | 2026-12-10T23:39:15.495817+00:00 | Not calibrated | WEAK 20/100 | EXTREME 91/100 | Do nothing | WATCH |
| 4 | PEARL/USD | 1.4578 | 33.540 | 33.821 | +1.33% | +0.04% | 0.95x | 16.5 | 2026-12-10T23:39:15.495817+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GRASS/USD | 72.120 | 0.3119 | -0.22% | 0.60x |
| 2 | ALGO/USD | 60.778 | 0.09562 | -1.18% | 0.20x |
| 3 | APE/USD | 53.147 | 0.05068 | -1.13% | 0.29x |
| 4 | PEARL/USD | 33.821 | 1.4578 | +0.04% | 0.95x |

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

- Persisted scans: 3733; predictions: 35078; observations: 2260248.
- Matured sampled outcomes across 1/6/24/48h: 99596; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 653 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48673685531 · **Generation:** 3733 · **Legacy run:** 48673685531
**Main quote time:** 2026-12-10T23:39:18.464389+00:00 · **Legacy report time:** 2026-12-10T23:39:52.775434+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD | 0.3119 | 66.98 | -0.22% | 0.60x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 2 | ALGO/USD | 0.09562 | 46.82 | -1.18% | 0.20x | WEAK 23/100 | EXTREME 86/100 | Do nothing |
| 3 | APE/USD | 0.05068 | 40.43 | -1.13% | 0.29x | WEAK 20/100 | EXTREME 91/100 | Do nothing |
| 4 | PEARL/USD | 1.4578 | 33.54 | +0.04% | 0.95x | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
