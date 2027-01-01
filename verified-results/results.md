# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T03:17:52.611544+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53080288379
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1f30b811b1ee8e0ab692c3f71b3876f01f5a0ef1 (atomic ledger/results publication)
**Ledger generation:** 6112 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DRIFT/USD | 0.006609 | 69.010 | 65.215 | +10.50% | -0.54% | 1.65x | 21.3 | 2027-01-01T03:17:44.686134+00:00 | Not calibrated | MODERATE 45/100 | EXTREME 85/100 | Do nothing | WATCH |
| 2 | XMR/USD | 398.83 | 65.568 | 50.493 | +0.81% | +0.01% | 5.17x | 4.0 | 2027-01-01T03:17:44.686134+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 3 | HYPE/USD | 70.35 | 63.834 | 57.279 | +0.53% | -0.24% | 1.78x | 2.8 | 2027-01-01T03:17:44.686134+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 4 | STRK/USD | 0.07781 | 62.053 | 54.642 | +0.87% | +0.56% | 1.46x | 12.9 | 2027-01-01T03:17:44.686134+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XRP/USD | 0.7413 | 58.077 | 57.330 | +0.34% | +0.04% | 1.05x | 0.1 | 2027-01-01T03:17:44.686134+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 6 | SOL/USD | 59.99 | 54.581 | 57.213 | +0.44% | -0.10% | 0.79x | 1.7 | 2027-01-01T03:17:44.686134+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | SEI/USD | 0.02997 | 52.798 | 38.297 | +1.42% | -0.10% | 3.79x | 6.7 | 2027-01-01T03:17:44.686134+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 8 | ONDO/USD | 0.13836 | 51.528 | 55.496 | +2.99% | -0.26% | 0.73x | 6.5 | 2027-01-01T03:17:44.686134+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | VVV/USD | 34.912 | 51.321 | 53.206 | +0.50% | -0.30% | 0.96x | 10.6 | 2027-01-01T03:17:44.686134+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 10 | AVNT/USD | 0.04363 | 42.263 | 46.474 | +3.19% | +0.23% | 0.46x | 13.8 | 2027-01-01T03:17:44.686134+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | TAO/USD | 153.2197 | 40.526 | 49.498 | +0.47% | -0.65% | 0.43x | 17.6 | 2027-01-01T03:17:44.686134+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | SHIB/USD | 2.966e-06 | 39.958 | 34.939 | +0.27% | -0.27% | 1.64x | 3.4 | 2027-01-01T03:17:44.686134+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DRIFT/USD | 65.215 | 0.006609 | -0.54% | 1.65x |
| 2 | XRP/USD | 57.330 | 0.7413 | +0.04% | 1.05x |
| 3 | HYPE/USD | 57.279 | 70.35 | -0.24% | 1.78x |
| 4 | SOL/USD | 57.213 | 59.99 | -0.10% | 0.79x |
| 5 | ONDO/USD | 55.496 | 0.13836 | -0.26% | 0.73x |
| 6 | STRK/USD | 54.642 | 0.07781 | +0.56% | 1.46x |
| 7 | VVV/USD | 53.206 | 34.912 | -0.30% | 0.96x |
| 8 | XMR/USD | 50.493 | 398.83 | +0.01% | 5.17x |
| 9 | TAO/USD | 49.498 | 153.2197 | -0.65% | 0.43x |
| 10 | AVNT/USD | 46.474 | 0.04363 | +0.23% | 0.46x |
| 11 | SEI/USD | 38.297 | 0.02997 | -0.10% | 3.79x |
| 12 | SHIB/USD | 34.939 | 2.966e-06 | -0.27% | 1.64x |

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

- Persisted scans: 6112; predictions: 59249; observations: 3691315.
- Matured sampled outcomes across 1/6/24/48h: 183499; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1361 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53080288379 · **Generation:** 6112 · **Legacy run:** 53080288379
**Main quote time:** 2027-01-01T03:17:52.611544+00:00 · **Legacy report time:** 2027-01-01T03:18:41.963255+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DRIFT/USD | 0.006609 | 69.01 | -0.54% | 1.65x | MODERATE 45/100 | EXTREME 85/100 | Do nothing |
| 2 | XMR/USD | 398.83 | 65.57 | +0.01% | 5.17x | STRONG 78/100 | HIGH 55/100 | Watch |
| 3 | HYPE/USD | 70.35 | 63.83 | -0.24% | 1.78x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 4 | STRK/USD ⭐ | 0.07781 | 62.05 | +0.56% | 1.46x | STRONG 81/100 | HIGH 61/100 | Watch |
| 5 | XRP/USD | 0.7413 | 58.08 | +0.04% | 1.05x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 6 | SOL/USD | 59.99 | 54.58 | -0.10% | 0.79x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 7 | SEI/USD | 0.02997 | 52.80 | -0.10% | 3.79x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 8 | ONDO/USD | 0.13836 | 51.53 | -0.26% | 0.73x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | VVV/USD | 34.912 | 51.32 | -0.30% | 0.96x | WEAK 26/100 | VERY_HIGH 74/100 | Do nothing |
| 10 | AVNT/USD | 0.04363 | 42.26 | +0.23% | 0.46x | MODERATE 46/100 | EXTREME 88/100 | Do nothing |
| 11 | TAO/USD | 153.2197 | 40.53 | -0.65% | 0.43x | WEAK 20/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | SHIB/USD | 2.966e-06 | 39.96 | -0.27% | 1.64x | WEAK 40/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.0777 | 49.24 | +0.56% | 1.46x | 14626 | STRONG 75/100 | HIGH 61/100 | Watch |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
