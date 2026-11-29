# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T20:09:13.253584+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46304419517
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** e83b68b954bb44b04621273f5201b919cdfdb77d (atomic ledger/results publication)
**Ledger generation:** 2347 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.512e-06 | 86.463 | 71.605 | +4.03% | -0.03% | 6.71x | 2.8 | 2026-11-29T20:09:04.797604+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05513 | 85.219 | 86.926 | +4.69% | +1.06% | 0.30x | 1.8 | 2026-11-29T20:09:04.797604+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ZEC/USD | 753.65 | 82.254 | 87.504 | +4.79% | -0.11% | 0.53x | 2.0 | 2026-11-29T20:09:04.797604+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | HYPE/USD | 65.47 | 79.516 | 84.928 | +4.38% | +0.14% | 0.39x | 1.5 | 2026-11-29T20:09:04.797604+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | DRV/USD | 0.3738 | 77.151 | 77.063 | +8.08% | +0.11% | 0.96x | 1.3 | 2026-11-29T20:09:04.797604+00:00 | Not calibrated | MODERATE 59/100 | HIGH 67/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.0027 | 74.188 | 76.115 | +6.34% | +1.04% | 0.29x | 7.4 | 2026-11-29T20:09:04.797604+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | SOL/USD | 72.12 | 69.278 | 70.595 | +2.33% | +0.22% | 0.76x | 1.4 | 2026-11-29T20:09:04.797604+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XBT/USD | 60372 | 64.695 | 67.367 | +1.77% | +0.12% | 0.67x | 0.0 | 2026-11-29T20:09:04.797604+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TAO/USD | 186.5744 | 64.093 | 69.425 | +2.62% | +0.18% | 0.38x | 5.8 | 2026-11-29T20:09:04.797604+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ETH/USD | 1665.69 | 63.536 | 63.318 | +1.19% | +0.15% | 0.95x | 0.1 | 2026-11-29T20:09:04.797604+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 11 | ZRO/USD | 1.139 | 58.486 | 68.018 | +7.45% | -0.26% | 0.18x | 26.4 | 2026-11-29T20:09:04.797604+00:00 | Not calibrated | WEAK 24/100 | EXTREME 93/100 | Do nothing | WATCH |
| 12 | XDG/USD | 0.0580088 | 58.041 | 65.884 | +2.30% | +0.23% | 0.10x | 0.7 | 2026-11-29T20:09:04.797604+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 87.504 | 753.65 | -0.11% | 0.53x |
| 2 | NIGHT/USD | 86.926 | 0.05513 | +1.06% | 0.30x |
| 3 | HYPE/USD | 84.928 | 65.47 | +0.14% | 0.39x |
| 4 | DRV/USD | 77.063 | 0.3738 | +0.11% | 0.96x |
| 5 | PUMP/USD | 76.115 | 0.0027 | +1.04% | 0.29x |
| 6 | PEPE/USD | 71.605 | 3.512e-06 | -0.03% | 6.71x |
| 7 | SOL/USD | 70.595 | 72.12 | +0.22% | 0.76x |
| 8 | TAO/USD | 69.425 | 186.5744 | +0.18% | 0.38x |
| 9 | ZRO/USD | 68.018 | 1.139 | -0.26% | 0.18x |
| 10 | XBT/USD | 67.367 | 60372 | +0.12% | 0.67x |
| 11 | XDG/USD | 65.884 | 0.0580088 | +0.23% | 0.10x |
| 12 | ETH/USD | 63.318 | 1665.69 | +0.15% | 0.95x |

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

- Persisted scans: 2347; predictions: 20577; observations: 1421737.
- Matured sampled outcomes across 1/6/24/48h: 52233; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 170 (sampled only; not a success-rate estimate).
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

**Writer:** 46304419517 · **Generation:** 2347 · **Legacy run:** 46304419517
**Main quote time:** 2026-11-29T20:09:13.253584+00:00 · **Legacy report time:** 2026-11-29T20:10:15.804644+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 3.512e-06 | 86.46 | -0.03% | 6.71x | STRONG 73/100 | HIGH 61/100 | Watch |
| 2 | NIGHT/USD | 0.05513 | 85.22 | +1.06% | 0.30x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 3 | ZEC/USD | 753.65 | 82.25 | -0.11% | 0.53x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 4 | HYPE/USD | 65.47 | 79.52 | +0.14% | 0.39x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 5 | DRV/USD | 0.3738 | 77.15 | +0.11% | 0.96x | MODERATE 59/100 | HIGH 67/100 | Watch |
| 6 | PUMP/USD | 0.0027 | 74.19 | +1.04% | 0.29x | MODERATE 67/100 | VERY_HIGH 75/100 | Watch |
| 7 | SOL/USD | 72.12 | 69.28 | +0.22% | 0.76x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 8 | XBT/USD | 60372 | 64.69 | +0.12% | 0.67x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 9 | TAO/USD | 186.5744 | 64.09 | +0.18% | 0.38x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 10 | ETH/USD | 1665.69 | 63.54 | +0.15% | 0.95x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 11 | ZRO/USD | 1.139 | 58.49 | -0.26% | 0.18x | WEAK 24/100 | EXTREME 93/100 | Do nothing |
| 12 | XDG/USD | 0.0580088 | 58.04 | +0.23% | 0.10x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |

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
