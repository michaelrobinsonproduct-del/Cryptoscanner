# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T02:08:00.610848+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46214077158
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** f1fd549e384cde101bce68e3630f9bb4c31ee113 (atomic ledger/results publication)
**Ledger generation:** 2237 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05502 | 86.254 | 82.737 | +4.48% | +0.27% | 1.22x | 7.3 | 2026-11-29T02:07:53.960137+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 2 | BCH/USD | 213.7 | 54.992 | 42.317 | +1.07% | +0.13% | 2.20x | 6.1 | 2026-11-29T02:07:53.960137+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZEC/USD | 723.33 | 50.770 | 56.985 | +0.57% | +0.33% | 0.21x | 4.0 | 2026-11-29T02:07:53.960137+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | LTC/USD | 43.99 | 48.458 | 51.220 | +0.50% | -0.25% | 0.85x | 2.3 | 2026-11-29T02:07:53.960137+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | ONDO/USD | 0.28941 | 46.819 | 41.714 | +1.10% | -0.26% | 1.64x | 3.8 | 2026-11-29T02:07:53.960137+00:00 | Not calibrated | WEAK 43/100 | HIGH 66/100 | Watch | WATCH |
| 6 | SPX/USD | 0.2697 | 42.187 | 26.256 | +0.41% | +0.19% | 4.71x | 14.9 | 2026-11-29T02:07:53.960137+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | ASTER/USD | 0.49542 | 35.803 | 37.328 | +1.02% | -0.28% | 0.99x | 4.4 | 2026-11-29T02:07:53.960137+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 8 | PEPE/USD | 3.413e-06 | 34.348 | 44.787 | +1.10% | -0.23% | 0.07x | 8.8 | 2026-11-29T02:07:53.960137+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | SYRUP/USD | 0.06673 | 29.045 | 35.279 | +1.99% | +0.32% | 0.22x | 19.5 | 2026-11-29T02:07:53.960137+00:00 | Not calibrated | WEAK 40/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | SEI/USD | 0.03724 | 28.214 | 32.383 | +0.65% | +0.13% | 0.52x | 8.1 | 2026-11-29T02:07:53.960137+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing | WATCH |
| 11 | WIF/USD | 0.1357 | 23.657 | 26.288 | +0.30% | +0.07% | 0.70x | 14.8 | 2026-11-29T02:07:53.960137+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | W/USD | 0.00872 | 23.635 | 22.940 | +0.46% | +0.11% | 1.01x | 23.0 | 2026-11-29T02:07:53.960137+00:00 | Not calibrated | WEAK 27/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 82.737 | 0.05502 | +0.27% | 1.22x |
| 2 | ZEC/USD | 56.985 | 723.33 | +0.33% | 0.21x |
| 3 | LTC/USD | 51.220 | 43.99 | -0.25% | 0.85x |
| 4 | PEPE/USD | 44.787 | 3.413e-06 | -0.23% | 0.07x |
| 5 | BCH/USD | 42.317 | 213.7 | +0.13% | 2.20x |
| 6 | ONDO/USD | 41.714 | 0.28941 | -0.26% | 1.64x |
| 7 | ASTER/USD | 37.328 | 0.49542 | -0.28% | 0.99x |
| 8 | SYRUP/USD | 35.279 | 0.06673 | +0.32% | 0.22x |
| 9 | SEI/USD | 32.383 | 0.03724 | +0.13% | 0.52x |
| 10 | WIF/USD | 26.288 | 0.1357 | +0.07% | 0.70x |
| 11 | SPX/USD | 26.256 | 0.2697 | +0.19% | 4.71x |
| 12 | W/USD | 22.940 | 0.00872 | +0.11% | 1.01x |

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

- Persisted scans: 2237; predictions: 19662; observations: 1354764.
- Matured sampled outcomes across 1/6/24/48h: 48676; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46214077158 · **Generation:** 2237 · **Legacy run:** 46214077158
**Main quote time:** 2026-11-29T02:08:00.610848+00:00 · **Legacy report time:** 2026-11-29T02:08:48.108567+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05502 | 86.25 | +0.27% | 1.22x | STRONG 88/100 | HIGH 62/100 | Watch |
| 2 | BCH/USD ⭐ | 213.7 | 54.99 | +0.13% | 2.20x | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD | 723.33 | 50.77 | +0.33% | 0.21x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 4 | LTC/USD | 43.99 | 48.46 | -0.25% | 0.85x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 5 | ONDO/USD | 0.28941 | 46.82 | -0.26% | 1.64x | WEAK 43/100 | HIGH 66/100 | Watch |
| 6 | SPX/USD | 0.2697 | 42.19 | +0.19% | 4.71x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |
| 7 | ASTER/USD | 0.49542 | 35.80 | -0.28% | 0.99x | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing |
| 8 | PEPE/USD | 3.413e-06 | 34.35 | -0.23% | 0.07x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | SYRUP/USD | 0.06673 | 29.04 | +0.32% | 0.22x | WEAK 40/100 | EXTREME 88/100 | Do nothing |
| 10 | SEI/USD | 0.03724 | 28.21 | +0.13% | 0.52x | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing |
| 11 | WIF/USD | 0.1357 | 23.66 | +0.07% | 0.70x | WEAK 27/100 | EXTREME 88/100 | Do nothing |
| 12 | W/USD | 0.00872 | 23.63 | +0.11% | 1.01x | WEAK 27/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05492 | 94.39 | +0.27% | 1.22x | 18393 | STRONG 92/100 | HIGH 62/100 | Watch |
| 2 | BCH/USD ⭐ | 213.4 | 47.78 | +0.13% | 2.20x | 2832 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD, BCH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
