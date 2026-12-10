# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T07:19:30.034298+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48493960467
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 25ff9bfe88941b5a0b8ccfc5f6c40183b5722913 (atomic ledger/results publication)
**Ledger generation:** 3646 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02515 | 83.636 | 60.486 | +5.10% | +1.97% | 2.33x | 15.9 | 2026-12-10T07:19:23.335253+00:00 | Not calibrated | STRONG 92/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | STRN/USD | 0.119739 | 76.204 | 78.978 | +5.13% | -1.42% | 1.43x | 11.6 | 2026-12-10T07:19:23.335253+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 3 | TAO/USD | 152.3536 | 75.263 | 62.702 | +1.48% | -0.49% | 3.10x | 5.4 | 2026-12-10T07:19:23.335253+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LTC/USD | 36.22 | 74.171 | 59.859 | +0.89% | -0.14% | 2.61x | 2.8 | 2026-12-10T07:19:23.335253+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 5 | VVV/USD | 25.408 | 59.747 | 61.685 | +2.22% | +0.14% | 0.74x | 9.0 | 2026-12-10T07:19:23.335253+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | DOT/USD | 0.5495 | 49.055 | 61.975 | +2.04% | -0.92% | 0.17x | 1.8 | 2026-12-10T07:19:23.335253+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XPL/USD | 0.02487 | 43.884 | 40.311 | +1.22% | -0.32% | 1.52x | 8.1 | 2026-12-10T07:19:23.335253+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |
| 8 | FET/USD | 0.0881 | 41.356 | 43.195 | +1.38% | +0.57% | 0.53x | 22.7 | 2026-12-10T07:19:23.335253+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | HBAR/USD | 0.04907 | 36.815 | 39.625 | +0.49% | -0.24% | 0.84x | 6.1 | 2026-12-10T07:19:23.335253+00:00 | Not calibrated | WEAK 23/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | MORPHO/USD | 1.2873 | 34.494 | 31.367 | +0.36% | -0.07% | 1.35x | 5.9 | 2026-12-10T07:19:23.335253+00:00 | Not calibrated | WEAK 37/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRN/USD | 78.978 | 0.119739 | -1.42% | 1.43x |
| 2 | TAO/USD | 62.702 | 152.3536 | -0.49% | 3.10x |
| 3 | DOT/USD | 61.975 | 0.5495 | -0.92% | 0.17x |
| 4 | VVV/USD | 61.685 | 25.408 | +0.14% | 0.74x |
| 5 | XDC/USD | 60.486 | 0.02515 | +1.97% | 2.33x |
| 6 | LTC/USD | 59.859 | 36.22 | -0.14% | 2.61x |
| 7 | FET/USD | 43.195 | 0.0881 | +0.57% | 0.53x |
| 8 | XPL/USD | 40.311 | 0.02487 | -0.32% | 1.52x |
| 9 | HBAR/USD | 39.625 | 0.04907 | -0.24% | 0.84x |
| 10 | MORPHO/USD | 31.367 | 1.2873 | -0.07% | 1.35x |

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

- Persisted scans: 3646; predictions: 34304; observations: 2208874.
- Matured sampled outcomes across 1/6/24/48h: 96583; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48493960467 · **Generation:** 3646 · **Legacy run:** 48493960467
**Main quote time:** 2026-12-10T07:19:30.034298+00:00 · **Legacy report time:** 2026-12-10T07:20:13.031901+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD ⭐ | 0.02515 | 83.64 | +1.97% | 2.33x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | STRN/USD | 0.119739 | 76.20 | -1.42% | 1.43x | MODERATE 53/100 | VERY_HIGH 71/100 | Do nothing |
| 3 | TAO/USD | 152.3536 | 75.26 | -0.49% | 3.10x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | LTC/USD | 36.22 | 74.17 | -0.14% | 2.61x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 5 | VVV/USD | 25.408 | 59.75 | +0.14% | 0.74x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 6 | DOT/USD | 0.5495 | 49.06 | -0.92% | 0.17x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XPL/USD | 0.02487 | 43.88 | -0.32% | 1.52x | WEAK 42/100 | HIGH 66/100 | Watch |
| 8 | FET/USD | 0.0881 | 41.36 | +0.57% | 0.53x | WEAK 41/100 | VERY_HIGH 82/100 | Watch |
| 9 | HBAR/USD | 0.04907 | 36.82 | -0.24% | 0.84x | WEAK 23/100 | HIGH 68/100 | Do nothing |
| 10 | MORPHO/USD | 1.2873 | 34.49 | -0.07% | 1.35x | WEAK 37/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD ⭐ | 0.02511 | 83.46 | +1.66% | 2.71x | 3601 | STRONG 100/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** XDC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
