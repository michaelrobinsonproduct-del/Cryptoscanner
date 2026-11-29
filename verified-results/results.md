# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T22:04:45.929257+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46314754306
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 3b116c6e07a191b1a1322a30f80ee79128c922f8 (atomic ledger/results publication)
**Ledger generation:** 2359 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.0545 | 93.541 | 78.541 | +3.49% | +0.00% | 5.39x | 1.8 | 2026-11-29T22:04:39.128708+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 2 | HYPE/USD | 63.81 | 81.303 | 66.381 | +1.74% | -0.02% | 6.27x | 1.6 | 2026-11-29T22:04:39.128708+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1147 | 70.533 | 72.121 | +7.80% | +0.17% | 0.75x | 8.7 | 2026-11-29T22:04:39.128708+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | ZRO/USD | 1.12 | 65.912 | 67.448 | +5.66% | +0.09% | 0.80x | 17.9 | 2026-11-29T22:04:39.128708+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 5 | TRUST/USD | 0.04959 | 64.084 | 65.359 | +5.94% | +0.67% | 0.54x | 14.1 | 2026-11-29T22:04:39.128708+00:00 | Not calibrated | MODERATE 57/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | ZEC/USD | 728.99 | 62.447 | 63.676 | +1.36% | +0.27% | 0.74x | 1.6 | 2026-11-29T22:04:39.128708+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | VELO/USD | 0.002455 | 57.831 | 44.452 | +2.25% | -0.32% | 3.76x | 4.1 | 2026-11-29T22:04:39.128708+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | TAO/USD | 183.1072 | 55.179 | 58.426 | +0.72% | +0.37% | 0.49x | 3.2 | 2026-11-29T22:04:39.128708+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | DCR/USD | 10.375 | 49.747 | 37.482 | +1.01% | -0.55% | 2.78x | 1.0 | 2026-11-29T22:04:39.128708+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.413e-06 | 49.126 | 49.495 | +1.10% | +0.47% | 0.73x | 5.9 | 2026-11-29T22:04:39.128708+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | LINK/USD | 9.10215 | 41.645 | 46.673 | +0.69% | +0.40% | 0.30x | 4.5 | 2026-11-29T22:04:39.128708+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | WIF/USD | 0.1358 | 31.698 | 28.029 | +0.37% | +0.00% | 1.37x | 14.8 | 2026-11-29T22:04:39.128708+00:00 | Not calibrated | MODERATE 46/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 78.541 | 0.0545 | +0.00% | 5.39x |
| 2 | PONS/USD | 72.121 | 0.1147 | +0.17% | 0.75x |
| 3 | ZRO/USD | 67.448 | 1.12 | +0.09% | 0.80x |
| 4 | HYPE/USD | 66.381 | 63.81 | -0.02% | 6.27x |
| 5 | TRUST/USD | 65.359 | 0.04959 | +0.67% | 0.54x |
| 6 | ZEC/USD | 63.676 | 728.99 | +0.27% | 0.74x |
| 7 | TAO/USD | 58.426 | 183.1072 | +0.37% | 0.49x |
| 8 | PEPE/USD | 49.495 | 3.413e-06 | +0.47% | 0.73x |
| 9 | LINK/USD | 46.673 | 9.10215 | +0.40% | 0.30x |
| 10 | VELO/USD | 44.452 | 0.002455 | -0.32% | 3.76x |
| 11 | DCR/USD | 37.482 | 10.375 | -0.55% | 2.78x |
| 12 | WIF/USD | 28.029 | 0.1358 | +0.00% | 1.37x |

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

- Persisted scans: 2359; predictions: 20721; observations: 1429045.
- Matured sampled outcomes across 1/6/24/48h: 52765; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 172 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46314754306 · **Generation:** 2359 · **Legacy run:** 46314754306
**Main quote time:** 2026-11-29T22:04:45.929257+00:00 · **Legacy report time:** 2026-11-29T22:05:41.720749+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.0545 | 93.54 | +0.00% | 5.39x | STRONG 92/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD | 63.81 | 81.30 | -0.02% | 6.27x | STRONG 71/100 | HIGH 61/100 | Watch |
| 3 | PONS/USD | 0.1147 | 70.53 | +0.17% | 0.75x | MODERATE 55/100 | VERY_HIGH 74/100 | Watch |
| 4 | ZRO/USD | 1.12 | 65.91 | +0.09% | 0.80x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 5 | TRUST/USD | 0.04959 | 64.08 | +0.67% | 0.54x | MODERATE 57/100 | EXTREME 88/100 | Do nothing |
| 6 | ZEC/USD | 728.99 | 62.45 | +0.27% | 0.74x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 7 | VELO/USD | 0.002455 | 57.83 | -0.32% | 3.76x | MODERATE 59/100 | VERY_HIGH 73/100 | Watch |
| 8 | TAO/USD | 183.1072 | 55.18 | +0.37% | 0.49x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 9 | DCR/USD | 10.375 | 49.75 | -0.55% | 2.78x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |
| 10 | PEPE/USD | 3.413e-06 | 49.13 | +0.47% | 0.73x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 11 | LINK/USD | 9.10215 | 41.65 | +0.40% | 0.30x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 12 | WIF/USD | 0.1358 | 31.70 | +0.00% | 1.37x | MODERATE 46/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD | 0.0116 | 73.45 | +0.52% | 1.08x | 5134 | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
