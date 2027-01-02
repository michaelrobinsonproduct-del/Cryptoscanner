# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T07:51:46.315245+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53267865497
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f50ee27562b5b63e1d1b08c350c3c8eaa6cab539 (atomic ledger/results publication)
**Ledger generation:** 6229 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.07558 | 80.826 | 73.786 | +3.53% | -1.59% | 3.51x | 11.9 | 2027-01-02T07:51:42.998760+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 2 | MON/USD | 0.00921 | 49.170 | 55.961 | +4.54% | -1.18% | 0.91x | 21.8 | 2027-01-02T07:51:42.998760+00:00 | Not calibrated | WEAK 20/100 | EXTREME 89/100 | Do nothing | WATCH |
| 3 | DGAI/USD | 0.75828 | 38.383 | 40.693 | +1.05% | -0.45% | 0.99x | 23.2 | 2027-01-02T07:51:42.998760+00:00 | Not calibrated | WEAK 14/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 4 | NIGHT/USD | 0.04087 | 28.693 | 37.347 | +0.27% | -0.46% | 0.37x | 2.4 | 2027-01-02T07:51:42.998760+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | CAP/USD | 0.089101 | 28.134 | 36.334 | +0.69% | +0.15% | 0.11x | 6.2 | 2027-01-02T07:51:42.998760+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 73.786 | 0.07558 | -1.59% | 3.51x |
| 2 | MON/USD | 55.961 | 0.00921 | -1.18% | 0.91x |
| 3 | DGAI/USD | 40.693 | 0.75828 | -0.45% | 0.99x |
| 4 | NIGHT/USD | 37.347 | 0.04087 | -0.46% | 0.37x |
| 5 | CAP/USD | 36.334 | 0.089101 | +0.15% | 0.11x |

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

- Persisted scans: 6229; predictions: 60364; observations: 3762213.
- Matured sampled outcomes across 1/6/24/48h: 188944; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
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

**Writer:** 53267865497 · **Generation:** 6229 · **Legacy run:** 53267865497
**Main quote time:** 2027-01-02T07:51:46.315245+00:00 · **Legacy report time:** 2027-01-02T07:52:18.913772+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.07558 | 80.83 | -1.59% | 3.51x | MODERATE 65/100 | VERY_HIGH 71/100 | Do nothing |
| 2 | MON/USD | 0.00921 | 49.17 | -1.18% | 0.91x | WEAK 20/100 | EXTREME 89/100 | Do nothing |
| 3 | DGAI/USD | 0.75828 | 38.38 | -0.45% | 0.99x | WEAK 14/100 | VERY_HIGH 80/100 | Do nothing |
| 4 | NIGHT/USD | 0.04087 | 28.69 | -0.46% | 0.37x | WEAK 19/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | CAP/USD | 0.089101 | 28.13 | +0.15% | 0.11x | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing |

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
