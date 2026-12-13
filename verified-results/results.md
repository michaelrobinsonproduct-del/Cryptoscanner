# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T01:15:18.757097+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49049564891
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d46e31c0fab547bd78bbd6dd9cbd13dd9888bcd6 (atomic ledger/results publication)
**Ledger generation:** 3955 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 40.04 | 61.591 | 57.265 | +0.50% | -0.60% | 1.73x | 2.5 | 2026-12-13T01:15:10.876087+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 724.56 | 59.421 | 63.914 | +1.48% | +0.48% | 0.31x | 2.9 | 2026-12-13T01:15:10.876087+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XRP/USD | 0.7817 | 55.610 | 58.815 | +0.58% | +0.14% | 0.61x | 0.5 | 2026-12-13T01:15:10.876087+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XBT/USD | 47765 | 54.130 | 57.376 | +0.34% | +0.11% | 0.62x | 0.0 | 2026-12-13T01:15:10.876087+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SOL/USD | 57.37 | 52.480 | 57.562 | +0.49% | +0.12% | 0.43x | 1.7 | 2026-12-13T01:15:10.876087+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | BNB/USD | 451.46 | 51.731 | 36.443 | +0.38% | +0.06% | 5.50x | 1.6 | 2026-12-13T01:15:10.876087+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 7 | XMR/USD | 347.1 | 50.157 | 57.503 | +0.75% | -0.43% | 0.48x | 5.5 | 2026-12-13T01:15:10.876087+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | ETH/USD | 1463.77 | 49.199 | 57.972 | +0.43% | +0.02% | 0.11x | 0.1 | 2026-12-13T01:15:10.876087+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.5034 | 48.577 | 56.147 | +1.22% | -0.02% | 0.26x | 4.4 | 2026-12-13T01:15:10.876087+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TRUMP/USD | 0.7448 | 38.505 | 23.102 | +0.39% | +0.08% | 18.94x | 21.5 | 2026-12-13T01:15:10.876087+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 11 | TAO/USD | 148.8056 | 38.402 | 46.641 | +0.70% | +0.02% | 0.17x | 4.9 | 2026-12-13T01:15:10.876087+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ADA/USD | 0.124052 | 37.228 | 42.607 | +0.49% | +0.03% | 0.45x | 5.3 | 2026-12-13T01:15:10.876087+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 63.914 | 724.56 | +0.48% | 0.31x |
| 2 | XRP/USD | 58.815 | 0.7817 | +0.14% | 0.61x |
| 3 | ETH/USD | 57.972 | 1463.77 | +0.02% | 0.11x |
| 4 | SOL/USD | 57.562 | 57.37 | +0.12% | 0.43x |
| 5 | XMR/USD | 57.503 | 347.1 | -0.43% | 0.48x |
| 6 | XBT/USD | 57.376 | 47765 | +0.11% | 0.62x |
| 7 | LTC/USD | 57.265 | 40.04 | -0.60% | 1.73x |
| 8 | NEAR/USD | 56.147 | 2.5034 | -0.02% | 0.26x |
| 9 | TAO/USD | 46.641 | 148.8056 | +0.02% | 0.17x |
| 10 | ADA/USD | 42.607 | 0.124052 | +0.03% | 0.45x |
| 11 | BNB/USD | 36.443 | 451.46 | +0.06% | 5.50x |
| 12 | TRUMP/USD | 23.102 | 0.7448 | +0.08% | 18.94x |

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

- Persisted scans: 3955; predictions: 37688; observations: 2393266.
- Matured sampled outcomes across 1/6/24/48h: 109898; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 887 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49049564891 · **Generation:** 3955 · **Legacy run:** 49049564891
**Main quote time:** 2026-12-13T01:15:18.757097+00:00 · **Legacy report time:** 2026-12-13T01:15:56.719254+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 40.04 | 61.59 | -0.60% | 1.73x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 724.56 | 59.42 | +0.48% | 0.31x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 3 | XRP/USD | 0.7817 | 55.61 | +0.14% | 0.61x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 4 | XBT/USD | 47765 | 54.13 | +0.11% | 0.62x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 5 | SOL/USD | 57.37 | 52.48 | +0.12% | 0.43x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 6 | BNB/USD | 451.46 | 51.73 | +0.06% | 5.50x | STRONG 71/100 | HIGH 60/100 | Watch |
| 7 | XMR/USD | 347.1 | 50.16 | -0.43% | 0.48x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | ETH/USD | 1463.77 | 49.20 | +0.02% | 0.11x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 9 | NEAR/USD | 2.5034 | 48.58 | -0.02% | 0.26x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TRUMP/USD | 0.7448 | 38.51 | +0.08% | 18.94x | MODERATE 54/100 | VERY_HIGH 79/100 | Watch |
| 11 | TAO/USD | 148.8056 | 38.40 | +0.02% | 0.17x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 12 | ADA/USD | 0.124052 | 37.23 | +0.03% | 0.45x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |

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
