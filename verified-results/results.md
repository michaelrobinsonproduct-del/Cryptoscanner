# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T06:10:21.915181+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51523212453
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** aa4c509c1fd6a428d4c76a6c51996366d382893f (atomic ledger/results publication)
**Ledger generation:** 5243 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 47680.6 | 70.110 | 65.057 | +1.44% | -0.19% | 1.60x | 0.0 | 2026-12-24T06:10:16.690280+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ETH/USD | 1541.11 | 65.468 | 62.571 | +1.09% | -0.24% | 1.41x | 0.1 | 2026-12-24T06:10:16.690280+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HYPE/USD | 69.24 | 65.058 | 65.682 | +1.63% | -0.04% | 0.96x | 1.4 | 2026-12-24T06:10:16.690280+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XRP/USD | 0.78492 | 63.737 | 64.565 | +1.38% | -0.13% | 0.98x | 0.1 | 2026-12-24T06:10:16.690280+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 5 | SOL/USD | 59.46 | 62.355 | 57.709 | +0.51% | -0.30% | 1.62x | 1.7 | 2026-12-24T06:10:16.690280+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TAO/USD | 170.9223 | 60.757 | 60.425 | +1.28% | -0.16% | 1.11x | 7.0 | 2026-12-24T06:10:16.690280+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0500019 | 57.945 | 58.354 | +0.53% | -0.36% | 1.14x | 0.7 | 2026-12-24T06:10:16.690280+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ZEC/USD | 721.71 | 53.981 | 62.668 | +1.40% | -0.29% | 0.28x | 4.3 | 2026-12-24T06:10:16.690280+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XLM/USD | 0.115559 | 53.578 | 40.308 | +0.30% | +0.00% | 2.32x | 4.7 | 2026-12-24T06:10:16.690280+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 10 | CC/USD | 0.08159 | 53.032 | 53.225 | +3.28% | -0.33% | 1.15x | 11.0 | 2026-12-24T06:10:16.690280+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 11 | NIGHT/USD | 0.03696 | 50.860 | 48.946 | +1.43% | -0.54% | 1.46x | 2.7 | 2026-12-24T06:10:16.690280+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ONDO/USD | 0.16549 | 45.746 | 50.861 | +2.41% | -0.07% | 0.52x | 11.5 | 2026-12-24T06:10:16.690280+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 65.682 | 69.24 | -0.04% | 0.96x |
| 2 | XBT/USD | 65.057 | 47680.6 | -0.19% | 1.60x |
| 3 | XRP/USD | 64.565 | 0.78492 | -0.13% | 0.98x |
| 4 | ZEC/USD | 62.668 | 721.71 | -0.29% | 0.28x |
| 5 | ETH/USD | 62.571 | 1541.11 | -0.24% | 1.41x |
| 6 | TAO/USD | 60.425 | 170.9223 | -0.16% | 1.11x |
| 7 | XDG/USD | 58.354 | 0.0500019 | -0.36% | 1.14x |
| 8 | SOL/USD | 57.709 | 59.46 | -0.30% | 1.62x |
| 9 | CC/USD | 53.225 | 0.08159 | -0.33% | 1.15x |
| 10 | ONDO/USD | 50.861 | 0.16549 | -0.07% | 0.52x |
| 11 | NIGHT/USD | 48.946 | 0.03696 | -0.54% | 1.46x |
| 12 | XLM/USD | 40.308 | 0.115559 | +0.00% | 2.32x |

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

- Persisted scans: 5243; predictions: 50658; observations: 3166342.
- Matured sampled outcomes across 1/6/24/48h: 149574; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1091 (sampled only; not a success-rate estimate).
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

**Writer:** 51523212453 · **Generation:** 5243 · **Legacy run:** 51523212453
**Main quote time:** 2026-12-24T06:10:21.915181+00:00 · **Legacy report time:** 2026-12-24T06:11:03.884795+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 47680.6 | 70.11 | -0.19% | 1.60x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 2 | ETH/USD | 1541.11 | 65.47 | -0.24% | 1.41x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 3 | HYPE/USD | 69.24 | 65.06 | -0.04% | 0.96x | WEAK 38/100 | HIGH 68/100 | Watch |
| 4 | XRP/USD | 0.78492 | 63.74 | -0.13% | 0.98x | WEAK 37/100 | HIGH 68/100 | Watch |
| 5 | SOL/USD | 59.46 | 62.36 | -0.30% | 1.62x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 6 | TAO/USD | 170.9223 | 60.76 | -0.16% | 1.11x | WEAK 40/100 | HIGH 68/100 | Watch |
| 7 | XDG/USD | 0.0500019 | 57.95 | -0.36% | 1.14x | WEAK 39/100 | HIGH 68/100 | Watch |
| 8 | ZEC/USD | 721.71 | 53.98 | -0.29% | 0.28x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XLM/USD | 0.115559 | 53.58 | +0.00% | 2.32x | STRONG 72/100 | HIGH 55/100 | Watch |
| 10 | CC/USD | 0.08159 | 53.03 | -0.33% | 1.15x | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing |
| 11 | NIGHT/USD | 0.03696 | 50.86 | -0.54% | 1.46x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 12 | ONDO/USD | 0.16549 | 45.75 | -0.07% | 0.52x | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 4.4375 | 58.61 | +0.17% | 17.46x | 3594 | STRONG 74/100 | HIGH 60/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
