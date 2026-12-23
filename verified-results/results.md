# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T22:55:55.551501+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51457082097
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cca12bf9e4d3341cba8198a10f0349493cce6b6c (atomic ledger/results publication)
**Ledger generation:** 5206 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 32.028 | 73.728 | 88.194 | +8.34% | -1.88% | 0.50x | 9.4 | 2026-12-23T22:55:49.276885+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 2 | PUMP/USD | 0.002759 | 63.243 | 72.647 | +5.02% | -1.00% | 0.56x | 7.2 | 2026-12-23T22:55:49.276885+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 3 | TRX/USD | 0.284462 | 59.356 | 43.932 | +0.53% | +0.08% | 14.65x | 0.8 | 2026-12-23T22:55:49.276885+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TAO/USD | 168.3053 | 55.022 | 55.262 | +0.59% | -0.80% | 1.38x | 7.8 | 2026-12-23T22:55:49.276885+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1255 | 44.452 | 57.977 | +3.21% | -1.49% | 0.39x | 15.9 | 2026-12-23T22:55:49.276885+00:00 | Not calibrated | WEAK 22/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | VIRTUAL/USD | 0.308 | 42.631 | 56.587 | +4.16% | -1.09% | 0.15x | 9.7 | 2026-12-23T22:55:49.276885+00:00 | Not calibrated | WEAK 26/100 | EXTREME 85/100 | Do nothing | WATCH |
| 7 | XPL/USD | 0.02494 | 37.576 | 48.830 | +3.06% | -0.80% | 0.27x | 8.0 | 2026-12-23T22:55:49.276885+00:00 | Not calibrated | WEAK 24/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | ONDO/USD | 0.15997 | 33.710 | 48.512 | +2.01% | -1.50% | 0.27x | 10.0 | 2026-12-23T22:55:49.276885+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | SKY/USD | 0.04482 | 31.084 | 34.834 | +0.47% | -0.27% | 0.76x | 6.7 | 2026-12-23T22:55:49.276885+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | XDC/USD | 0.02508 | 29.822 | 29.785 | +0.93% | +0.24% | 0.88x | 16.0 | 2026-12-23T22:55:49.276885+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 11 | PONS/USD | 0.1347 | 13.725 | 26.227 | +0.37% | -0.81% | 0.15x | 14.8 | 2026-12-23T22:55:49.276885+00:00 | Not calibrated | WEAK 7/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 88.194 | 32.028 | -1.88% | 0.50x |
| 2 | PUMP/USD | 72.647 | 0.002759 | -1.00% | 0.56x |
| 3 | ENA/USD | 57.977 | 0.1255 | -1.49% | 0.39x |
| 4 | VIRTUAL/USD | 56.587 | 0.308 | -1.09% | 0.15x |
| 5 | TAO/USD | 55.262 | 168.3053 | -0.80% | 1.38x |
| 6 | XPL/USD | 48.830 | 0.02494 | -0.80% | 0.27x |
| 7 | ONDO/USD | 48.512 | 0.15997 | -1.50% | 0.27x |
| 8 | TRX/USD | 43.932 | 0.284462 | +0.08% | 14.65x |
| 9 | SKY/USD | 34.834 | 0.04482 | -0.27% | 0.76x |
| 10 | XDC/USD | 29.785 | 0.02508 | +0.24% | 0.88x |
| 11 | PONS/USD | 26.227 | 0.1347 | -0.81% | 0.15x |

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

- Persisted scans: 5206; predictions: 50312; observations: 3144058.
- Matured sampled outcomes across 1/6/24/48h: 148370; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1073 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51457082097 · **Generation:** 5206 · **Legacy run:** 51457082097
**Main quote time:** 2026-12-23T22:55:55.551501+00:00 · **Legacy report time:** 2026-12-23T22:57:01.735167+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 32.028 | 73.73 | -1.88% | 0.50x | WEAK 42/100 | VERY_HIGH 80/100 | Do nothing |
| 2 | PUMP/USD | 0.002759 | 63.24 | -1.00% | 0.56x | WEAK 37/100 | VERY_HIGH 80/100 | Watch |
| 3 | TRX/USD ⭐ | 0.284462 | 59.36 | +0.08% | 14.65x | STRONG 85/100 | HIGH 55/100 | Watch |
| 4 | TAO/USD | 168.3053 | 55.02 | -0.80% | 1.38x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 5 | ENA/USD | 0.1255 | 44.45 | -1.49% | 0.39x | WEAK 22/100 | EXTREME 86/100 | Do nothing |
| 6 | VIRTUAL/USD | 0.308 | 42.63 | -1.09% | 0.15x | WEAK 26/100 | EXTREME 85/100 | Do nothing |
| 7 | XPL/USD | 0.02494 | 37.58 | -0.80% | 0.27x | WEAK 24/100 | EXTREME 88/100 | Do nothing |
| 8 | ONDO/USD | 0.15997 | 33.71 | -1.50% | 0.27x | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | SKY/USD | 0.04482 | 31.08 | -0.27% | 0.76x | WEAK 21/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | XDC/USD | 0.02508 | 29.82 | +0.24% | 0.88x | WEAK 40/100 | VERY_HIGH 80/100 | Watch |
| 11 | PONS/USD | 0.1347 | 13.72 | -0.81% | 0.15x | WEAK 7/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRX/USD ⭐ | 0.284465 | 57.75 | +0.08% | 14.65x | 4757 | STRONG 84/100 | HIGH 55/100 | Watch |
| 2 | PIEVERSE/USD | 4.081 | 50.10 | +1.04% | 1.24x | 1922 | MODERATE 50/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
