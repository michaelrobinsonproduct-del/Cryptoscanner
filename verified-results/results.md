# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T16:37:47.361708+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53324886357
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 44972280637c62e6edcdab9d745f7db4ea16a0e3 (atomic ledger/results publication)
**Ledger generation:** 6264 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DASH/USD | 34.898 | 67.975 | 86.099 | +7.49% | -3.46% | 0.92x | 11.8 | 2027-01-02T16:37:43.519992+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 2 | GRASS/USD | 0.362 | 61.470 | 68.910 | +6.28% | +0.41% | 0.05x | 16.6 | 2027-01-02T16:37:43.519992+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 3 | LIGHTER/USD | 2.387 | 38.510 | 46.813 | +1.62% | -0.71% | 0.52x | 12.6 | 2027-01-02T16:37:43.519992+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 4 | ZBCN/USD | 0.00128 | 23.618 | 31.866 | +0.71% | -0.62% | 0.49x | 7.8 | 2027-01-02T16:37:43.519992+00:00 | Not calibrated | WEAK 17/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | CRV/USD | 0.12255 | 20.967 | 29.766 | +0.71% | +0.15% | 0.05x | 18.8 | 2027-01-02T16:37:43.519992+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DASH/USD | 86.099 | 34.898 | -3.46% | 0.92x |
| 2 | GRASS/USD | 68.910 | 0.362 | +0.41% | 0.05x |
| 3 | LIGHTER/USD | 46.813 | 2.387 | -0.71% | 0.52x |
| 4 | ZBCN/USD | 31.866 | 0.00128 | -0.62% | 0.49x |
| 5 | CRV/USD | 29.766 | 0.12255 | +0.15% | 0.05x |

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

- Persisted scans: 6264; predictions: 60541; observations: 3783422.
- Matured sampled outcomes across 1/6/24/48h: 190182; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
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

**Writer:** 53324886357 · **Generation:** 6264 · **Legacy run:** 53324886357
**Main quote time:** 2027-01-02T16:37:47.361708+00:00 · **Legacy report time:** 2027-01-02T16:38:36.352266+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DASH/USD | 34.898 | 67.98 | -3.46% | 0.92x | WEAK 34/100 | VERY_HIGH 78/100 | Do nothing |
| 2 | GRASS/USD | 0.362 | 61.47 | +0.41% | 0.05x | MODERATE 56/100 | VERY_HIGH 81/100 | Watch |
| 3 | LIGHTER/USD | 2.387 | 38.51 | -0.71% | 0.52x | WEAK 19/100 | VERY_HIGH 82/100 | Do nothing |
| 4 | ZBCN/USD | 0.00128 | 23.62 | -0.62% | 0.49x | WEAK 17/100 | EXTREME 88/100 | Do nothing |
| 5 | CRV/USD | 0.12255 | 20.97 | +0.15% | 0.05x | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing |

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
