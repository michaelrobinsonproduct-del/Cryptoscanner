# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T14:33:51.114056+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46273014484
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** c92a3113893e5e2a3a800f2229af2ebd596c67b3 (atomic ledger/results publication)
**Ledger generation:** 2313 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1657.58 | 74.029 | 59.356 | +0.70% | -0.07% | 14.31x | 1.1 | 2026-11-29T14:33:44.268112+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SOL/USD | 72 | 73.241 | 69.402 | +2.16% | +0.11% | 1.33x | 1.4 | 2026-11-29T14:33:44.268112+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 3 | FUN/USD | 0.01077 | 73.072 | 71.632 | +6.53% | +0.28% | 1.00x | 9.3 | 2026-11-29T14:33:44.268112+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | LIGHTER/USD | 2.761 | 67.855 | 68.730 | +8.15% | +0.33% | 0.75x | 18.1 | 2026-11-29T14:33:44.268112+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.505e-06 | 67.026 | 69.411 | +3.82% | +0.55% | 0.49x | 5.7 | 2026-11-29T14:33:44.268112+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | HYPE/USD | 64.02 | 66.032 | 67.945 | +2.07% | +0.30% | 0.66x | 3.1 | 2026-11-29T14:33:44.268112+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XBT/USD | 59767.9 | 65.251 | 60.239 | +0.75% | +0.13% | 1.44x | 0.0 | 2026-11-29T14:33:44.268112+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.05375 | 63.158 | 67.622 | +2.07% | +0.17% | 0.47x | 3.7 | 2026-11-29T14:33:44.268112+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0576526 | 59.706 | 56.840 | +1.67% | +0.01% | 1.28x | 4.9 | 2026-11-29T14:33:44.268112+00:00 | Not calibrated | MODERATE 55/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XRP/USD | 0.94605 | 58.799 | 59.803 | +0.72% | +0.25% | 0.78x | 0.5 | 2026-11-29T14:33:44.268112+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 11 | ZEC/USD | 729.25 | 56.526 | 61.253 | +1.39% | +0.19% | 0.43x | 7.0 | 2026-11-29T14:33:44.268112+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LINK/USD | 9.30575 | 55.126 | 62.720 | +2.94% | +0.04% | 0.22x | 5.9 | 2026-11-29T14:33:44.268112+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 71.632 | 0.01077 | +0.28% | 1.00x |
| 2 | PEPE/USD | 69.411 | 3.505e-06 | +0.55% | 0.49x |
| 3 | SOL/USD | 69.402 | 72 | +0.11% | 1.33x |
| 4 | LIGHTER/USD | 68.730 | 2.761 | +0.33% | 0.75x |
| 5 | HYPE/USD | 67.945 | 64.02 | +0.30% | 0.66x |
| 6 | NIGHT/USD | 67.622 | 0.05375 | +0.17% | 0.47x |
| 7 | LINK/USD | 62.720 | 9.30575 | +0.04% | 0.22x |
| 8 | ZEC/USD | 61.253 | 729.25 | +0.19% | 0.43x |
| 9 | XBT/USD | 60.239 | 59767.9 | +0.13% | 1.44x |
| 10 | XRP/USD | 59.803 | 0.94605 | +0.25% | 0.78x |
| 11 | ETH/USD | 59.356 | 1657.58 | -0.07% | 14.31x |
| 12 | XDG/USD | 56.840 | 0.0576526 | +0.01% | 1.28x |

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

- Persisted scans: 2313; predictions: 20169; observations: 1401031.
- Matured sampled outcomes across 1/6/24/48h: 51124; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46273014484 · **Generation:** 2313 · **Legacy run:** 46273014484
**Main quote time:** 2026-11-29T14:33:51.114056+00:00 · **Legacy report time:** 2026-11-29T14:34:29.537779+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1657.58 | 74.03 | -0.07% | 14.31x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | SOL/USD ⭐ | 72 | 73.24 | +0.11% | 1.33x | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | FUN/USD ⭐ | 0.01077 | 73.07 | +0.28% | 1.00x | STRONG 82/100 | VERY_HIGH 74/100 | Watch |
| 4 | LIGHTER/USD | 2.761 | 67.85 | +0.33% | 0.75x | MODERATE 59/100 | VERY_HIGH 81/100 | Watch |
| 5 | PEPE/USD | 3.505e-06 | 67.03 | +0.55% | 0.49x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 6 | HYPE/USD | 64.02 | 66.03 | +0.30% | 0.66x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 7 | XBT/USD ⭐ | 59767.9 | 65.25 | +0.13% | 1.44x | STRONG 78/100 | HIGH 55/100 | Watch |
| 8 | NIGHT/USD | 0.05375 | 63.16 | +0.17% | 0.47x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 9 | XDG/USD | 0.0576526 | 59.71 | +0.01% | 1.28x | MODERATE 55/100 | HIGH 55/100 | Watch |
| 10 | XRP/USD | 0.94605 | 58.80 | +0.25% | 0.78x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 11 | ZEC/USD | 729.25 | 56.53 | +0.19% | 0.43x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 12 | LINK/USD | 9.30575 | 55.13 | +0.04% | 0.22x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 72.01 | 76.92 | +0.11% | 1.33x | 35721 | STRONG 83/100 | HIGH 55/100 | Watch |
| 2 | FUN/USD ⭐ | 0.01077 | 71.62 | +0.28% | 1.00x | 3699 | MODERATE 66/100 | EXTREME 86/100 | Do nothing |
| 3 | XBT/USD ⭐ | 59807 | 63.89 | +0.13% | 1.44x | 118612 | STRONG 77/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SOL/USD, FUN/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
