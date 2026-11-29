# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T14:59:03.154128+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46275408570
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 25d4c863626b465c341b4adba7499bd9954860dd (atomic ledger/results publication)
**Ledger generation:** 2316 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 64.31 | 87.358 | 71.968 | +2.54% | +0.08% | 5.38x | 1.6 | 2026-11-29T14:58:54.503759+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.497e-06 | 82.938 | 69.363 | +3.58% | -0.28% | 13.16x | 2.9 | 2026-11-29T14:58:54.503759+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 3 | FUN/USD | 0.01099 | 80.810 | 67.234 | +8.70% | +1.19% | 1.76x | 18.2 | 2026-11-29T14:58:54.503759+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | XBT/USD | 59929.4 | 77.450 | 62.145 | +1.02% | +0.06% | 2.52x | 0.0 | 2026-11-29T14:58:54.503759+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 5 | LINK/USD | 9.26775 | 67.699 | 61.298 | +2.52% | -0.42% | 1.85x | 3.9 | 2026-11-29T14:58:54.503759+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.05399 | 67.047 | 68.045 | +2.53% | +0.35% | 0.72x | 9.3 | 2026-11-29T14:58:54.503759+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | OP/USD | 0.0721 | 66.877 | 67.674 | +5.72% | -0.14% | 0.99x | 13.9 | 2026-11-29T14:58:54.503759+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 8 | ETH/USD | 1657.58 | 66.298 | 59.869 | +0.70% | +0.04% | 1.62x | 0.1 | 2026-11-29T14:58:54.503759+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 9 | LTC/USD | 44.16 | 65.053 | 54.751 | +0.89% | +0.02% | 2.02x | 2.3 | 2026-11-29T14:58:54.503759+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 10 | LIGHTER/USD | 2.783 | 64.454 | 68.930 | +9.01% | +0.47% | 0.32x | 18.0 | 2026-11-29T14:58:54.503759+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | SOL/USD | 71.9 | 64.197 | 68.408 | +2.01% | -0.04% | 0.60x | 1.4 | 2026-11-29T14:58:54.503759+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ZEC/USD | 733.4 | 61.957 | 65.654 | +1.97% | +0.07% | 0.60x | 6.3 | 2026-11-29T14:58:54.503759+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 71.968 | 64.31 | +0.08% | 5.38x |
| 2 | PEPE/USD | 69.363 | 3.497e-06 | -0.28% | 13.16x |
| 3 | LIGHTER/USD | 68.930 | 2.783 | +0.47% | 0.32x |
| 4 | SOL/USD | 68.408 | 71.9 | -0.04% | 0.60x |
| 5 | NIGHT/USD | 68.045 | 0.05399 | +0.35% | 0.72x |
| 6 | OP/USD | 67.674 | 0.0721 | -0.14% | 0.99x |
| 7 | FUN/USD | 67.234 | 0.01099 | +1.19% | 1.76x |
| 8 | ZEC/USD | 65.654 | 733.4 | +0.07% | 0.60x |
| 9 | XBT/USD | 62.145 | 59929.4 | +0.06% | 2.52x |
| 10 | LINK/USD | 61.298 | 9.26775 | -0.42% | 1.85x |
| 11 | ETH/USD | 59.869 | 1657.58 | +0.04% | 1.62x |
| 12 | LTC/USD | 54.751 | 44.16 | +0.02% | 2.02x |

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

- Persisted scans: 2316; predictions: 20205; observations: 1402858.
- Matured sampled outcomes across 1/6/24/48h: 51197; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 160 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46275408570 · **Generation:** 2316 · **Legacy run:** 46275408570
**Main quote time:** 2026-11-29T14:59:03.154128+00:00 · **Legacy report time:** 2026-11-29T15:00:04.794038+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 64.31 | 87.36 | +0.08% | 5.38x | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | PEPE/USD | 3.497e-06 | 82.94 | -0.28% | 13.16x | STRONG 71/100 | HIGH 61/100 | Watch |
| 3 | FUN/USD | 0.01099 | 80.81 | +1.19% | 1.76x | STRONG 80/100 | VERY_HIGH 73/100 | Watch |
| 4 | XBT/USD | 59929.4 | 77.45 | +0.06% | 2.52x | STRONG 84/100 | HIGH 55/100 | Watch |
| 5 | LINK/USD | 9.26775 | 67.70 | -0.42% | 1.85x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 6 | NIGHT/USD | 0.05399 | 67.05 | +0.35% | 0.72x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 7 | OP/USD ⭐ | 0.0721 | 66.88 | -0.14% | 0.99x | WEAK 43/100 | VERY_HIGH 79/100 | Watch |
| 8 | ETH/USD | 1657.58 | 66.30 | +0.04% | 1.62x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 9 | LTC/USD | 44.16 | 65.05 | +0.02% | 2.02x | STRONG 78/100 | HIGH 55/100 | Watch |
| 10 | LIGHTER/USD | 2.783 | 64.45 | +0.47% | 0.32x | MODERATE 57/100 | VERY_HIGH 81/100 | Watch |
| 11 | SOL/USD | 71.9 | 64.20 | -0.04% | 0.60x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 12 | ZEC/USD | 733.4 | 61.96 | +0.07% | 0.60x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | OP/USD ⭐ | 0.0724 | 74.15 | +0.14% | 1.25x | 3137 | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** OP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
