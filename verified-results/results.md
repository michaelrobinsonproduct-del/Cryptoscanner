# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T20:58:46.370657+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46309136553
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 1906607803a6590822d1da354125277ebc5b48cf (atomic ledger/results publication)
**Ledger generation:** 2352 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZRO/USD | 1.138 | 88.606 | 72.730 | +7.36% | +0.18% | 3.35x | 17.6 | 2026-11-29T20:58:38.568761+00:00 | Not calibrated | STRONG 84/100 | HIGH 66/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05515 | 87.321 | 84.475 | +4.73% | +0.47% | 1.05x | 7.2 | 2026-11-29T20:58:38.568761+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 3 | HYPE/USD | 65.36 | 80.171 | 82.934 | +4.21% | +0.49% | 0.48x | 3.1 | 2026-11-29T20:58:38.568761+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ETH/USD | 1663.28 | 77.506 | 62.293 | +1.05% | +0.04% | 6.96x | 0.1 | 2026-11-29T20:58:38.568761+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ZEC/USD | 744.72 | 73.204 | 77.995 | +3.54% | -0.08% | 0.56x | 3.6 | 2026-11-29T20:58:38.568761+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | TAO/USD | 186.0468 | 72.504 | 69.403 | +2.33% | +0.08% | 1.27x | 2.3 | 2026-11-29T20:58:38.568761+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SOL/USD | 71.86 | 71.447 | 68.010 | +1.96% | -0.04% | 1.36x | 1.4 | 2026-11-29T20:58:38.568761+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 8 | PONS/USD | 0.1178 | 69.856 | 67.551 | +10.71% | +0.94% | 0.76x | 17.0 | 2026-11-29T20:58:38.568761+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0577704 | 66.829 | 63.456 | +1.88% | -0.04% | 1.36x | 0.2 | 2026-11-29T20:58:38.568761+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.497e-06 | 65.358 | 67.132 | +3.58% | +0.26% | 0.69x | 5.7 | 2026-11-29T20:58:38.568761+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | PUMP/USD | 0.002674 | 64.340 | 68.989 | +5.32% | -0.07% | 0.57x | 7.5 | 2026-11-29T20:58:38.568761+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | XBT/USD | 60173.7 | 59.148 | 65.027 | +1.43% | -0.01% | 0.42x | 0.0 | 2026-11-29T20:58:38.568761+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 84.475 | 0.05515 | +0.47% | 1.05x |
| 2 | HYPE/USD | 82.934 | 65.36 | +0.49% | 0.48x |
| 3 | ZEC/USD | 77.995 | 744.72 | -0.08% | 0.56x |
| 4 | ZRO/USD | 72.730 | 1.138 | +0.18% | 3.35x |
| 5 | TAO/USD | 69.403 | 186.0468 | +0.08% | 1.27x |
| 6 | PUMP/USD | 68.989 | 0.002674 | -0.07% | 0.57x |
| 7 | SOL/USD | 68.010 | 71.86 | -0.04% | 1.36x |
| 8 | PONS/USD | 67.551 | 0.1178 | +0.94% | 0.76x |
| 9 | PEPE/USD | 67.132 | 3.497e-06 | +0.26% | 0.69x |
| 10 | XBT/USD | 65.027 | 60173.7 | -0.01% | 0.42x |
| 11 | XDG/USD | 63.456 | 0.0577704 | -0.04% | 1.36x |
| 12 | ETH/USD | 62.293 | 1663.28 | +0.04% | 6.96x |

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

- Persisted scans: 2352; predictions: 20637; observations: 1424782.
- Matured sampled outcomes across 1/6/24/48h: 52455; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 170 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46309136553 · **Generation:** 2352 · **Legacy run:** 46309136553
**Main quote time:** 2026-11-29T20:58:46.370657+00:00 · **Legacy report time:** 2026-11-29T20:59:31.456178+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZRO/USD | 1.138 | 88.61 | +0.18% | 3.35x | STRONG 84/100 | HIGH 66/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.05515 | 87.32 | +0.47% | 1.05x | STRONG 89/100 | HIGH 62/100 | Watch |
| 3 | HYPE/USD | 65.36 | 80.17 | +0.49% | 0.48x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 4 | ETH/USD | 1663.28 | 77.51 | +0.04% | 6.96x | STRONG 84/100 | HIGH 55/100 | Watch |
| 5 | ZEC/USD | 744.72 | 73.20 | -0.08% | 0.56x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 6 | TAO/USD ⭐ | 186.0468 | 72.50 | +0.08% | 1.27x | STRONG 71/100 | HIGH 55/100 | Watch |
| 7 | SOL/USD | 71.86 | 71.45 | -0.04% | 1.36x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 8 | PONS/USD | 0.1178 | 69.86 | +0.94% | 0.76x | MODERATE 60/100 | VERY_HIGH 80/100 | Watch |
| 9 | XDG/USD | 0.0577704 | 66.83 | -0.04% | 1.36x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 10 | PEPE/USD | 3.497e-06 | 65.36 | +0.26% | 0.69x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 11 | PUMP/USD | 0.002674 | 64.34 | -0.07% | 0.57x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |
| 12 | XBT/USD | 60173.7 | 59.15 | -0.01% | 0.42x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05527 | 87.13 | +0.47% | 1.05x | 21481 | STRONG 89/100 | HIGH 62/100 | Watch |
| 2 | FUN/USD | 0.01156 | 79.00 | +0.09% | 2.76x | 6426 | STRONG 80/100 | HIGH 66/100 | Watch |
| 3 | TAO/USD ⭐ | 186.0468 | 76.40 | +0.08% | 1.27x | 7255 | STRONG 73/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
