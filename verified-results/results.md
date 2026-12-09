# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T09:54:17.564610+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48274741385
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d9e7104943307fe917f2b4dd0025087f3b464c9a (atomic ledger/results publication)
**Ledger generation:** 3529 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1434.83 | 71.730 | 58.126 | +0.45% | -0.19% | 2.46x | 0.1 | 2026-12-09T09:54:11.301630+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | HYPE/USD | 60.36 | 66.690 | 66.444 | +1.75% | -0.03% | 1.04x | 1.7 | 2026-12-09T09:54:11.301630+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 3 | SYRUP/USD | 0.08075 | 66.408 | 69.301 | +7.70% | +0.69% | 0.36x | 14.9 | 2026-12-09T09:54:11.301630+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | XBT/USD | 48136.8 | 64.145 | 67.467 | +1.78% | -0.15% | 0.74x | 0.0 | 2026-12-09T09:54:11.301630+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | APE/USD | 0.04318 | 61.465 | 65.831 | +7.23% | -0.53% | 0.83x | 23.3 | 2026-12-09T09:54:11.301630+00:00 | Not calibrated | WEAK 26/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | ICNT/USD | 0.2991 | 54.750 | 60.583 | +7.01% | +0.03% | 0.40x | 33.1 | 2026-12-09T09:54:11.301630+00:00 | Not calibrated | WEAK 37/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | LTC/USD | 35.03 | 54.537 | 54.894 | +0.26% | +0.11% | 0.91x | 2.9 | 2026-12-09T09:54:11.301630+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SOL/USD | 60.09 | 54.046 | 58.977 | +0.69% | -0.13% | 0.57x | 1.7 | 2026-12-09T09:54:11.301630+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XRP/USD | 0.79536 | 53.416 | 60.578 | +0.87% | -0.06% | 0.31x | 1.0 | 2026-12-09T09:54:11.301630+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | BNB/USD | 447.29 | 49.466 | 37.713 | +0.30% | -0.01% | 2.18x | 2.5 | 2026-12-09T09:54:11.301630+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ONDO/USD | 0.22919 | 39.137 | 47.725 | +1.90% | -0.14% | 0.21x | 4.4 | 2026-12-09T09:54:11.301630+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | TRUST/USD | 0.07355 | 33.076 | 57.933 | +4.55% | -7.51% | 1.01x | 42.2 | 2026-12-09T09:54:11.301630+00:00 | Not calibrated | WEAK 12/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SYRUP/USD | 69.301 | 0.08075 | +0.69% | 0.36x |
| 2 | XBT/USD | 67.467 | 48136.8 | -0.15% | 0.74x |
| 3 | HYPE/USD | 66.444 | 60.36 | -0.03% | 1.04x |
| 4 | APE/USD | 65.831 | 0.04318 | -0.53% | 0.83x |
| 5 | ICNT/USD | 60.583 | 0.2991 | +0.03% | 0.40x |
| 6 | XRP/USD | 60.578 | 0.79536 | -0.06% | 0.31x |
| 7 | SOL/USD | 58.977 | 60.09 | -0.13% | 0.57x |
| 8 | ETH/USD | 58.126 | 1434.83 | -0.19% | 2.46x |
| 9 | TRUST/USD | 57.933 | 0.07355 | -7.51% | 1.01x |
| 10 | LTC/USD | 54.894 | 35.03 | +0.11% | 0.91x |
| 11 | ONDO/USD | 47.725 | 0.22919 | -0.14% | 0.21x |
| 12 | BNB/USD | 37.713 | 447.29 | -0.01% | 2.18x |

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

- Persisted scans: 3529; predictions: 33076; observations: 2138963.
- Matured sampled outcomes across 1/6/24/48h: 93258; gap abstentions: 35809. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48274741385 · **Generation:** 3529 · **Legacy run:** 48274741385
**Main quote time:** 2026-12-09T09:54:17.564610+00:00 · **Legacy report time:** 2026-12-09T09:54:54.243051+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1434.83 | 71.73 | -0.19% | 2.46x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD | 60.36 | 66.69 | -0.03% | 1.04x | WEAK 43/100 | HIGH 68/100 | Watch |
| 3 | SYRUP/USD | 0.08075 | 66.41 | +0.69% | 0.36x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |
| 4 | XBT/USD | 48136.8 | 64.15 | -0.15% | 0.74x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 5 | APE/USD | 0.04318 | 61.46 | -0.53% | 0.83x | WEAK 26/100 | EXTREME 85/100 | Do nothing |
| 6 | ICNT/USD | 0.2991 | 54.75 | +0.03% | 0.40x | WEAK 37/100 | EXTREME 87/100 | Do nothing |
| 7 | LTC/USD | 35.03 | 54.54 | +0.11% | 0.91x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 8 | SOL/USD | 60.09 | 54.05 | -0.13% | 0.57x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XRP/USD | 0.79536 | 53.42 | -0.06% | 0.31x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | BNB/USD | 447.29 | 49.47 | -0.01% | 2.18x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 11 | ONDO/USD | 0.22919 | 39.14 | -0.14% | 0.21x | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | TRUST/USD | 0.07355 | 33.08 | -7.51% | 1.01x | WEAK 12/100 | EXTREME 94/100 | Do nothing |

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
