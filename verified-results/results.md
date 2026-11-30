# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T02:20:42.173078+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46339646742
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 6adddbe96f5c64fed43014796d204c65980c1d5b (atomic ledger/results publication)
**Ledger generation:** 2384 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 761.59 | 58.796 | 61.937 | +1.49% | -0.43% | 0.90x | 7.0 | 2026-11-30T02:20:34.063859+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 2 | PEPE/USD | 3.517e-06 | 49.498 | 54.707 | +1.33% | -0.11% | 0.54x | 2.8 | 2026-11-30T02:20:34.063859+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | QNT/USD | 136.57 | 49.133 | 36.742 | +0.39% | -0.04% | 2.26x | 7.3 | 2026-11-30T02:20:34.063859+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 4 | FUN/USD | 0.01143 | 47.912 | 32.475 | +1.24% | +0.09% | 3.93x | 17.6 | 2026-11-30T02:20:34.063859+00:00 | Not calibrated | MODERATE 64/100 | HIGH 66/100 | Watch | WATCH |
| 5 | SENT/USD | 0.024469 | 47.609 | 45.790 | +2.57% | +0.05% | 1.16x | 6.5 | 2026-11-30T02:20:34.063859+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | XMR/USD | 410.08 | 47.520 | 55.600 | +0.57% | -0.48% | 0.43x | 6.8 | 2026-11-30T02:20:34.063859+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XTZ/USD | 0.22463 | 42.743 | 33.725 | +1.47% | -0.54% | 2.17x | 15.1 | 2026-11-30T02:20:34.063859+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | PONS/USD | 0.1212 | 41.276 | 37.058 | +1.34% | +1.25% | 0.80x | 8.3 | 2026-11-30T02:20:34.063859+00:00 | Not calibrated | MODERATE 51/100 | HIGH 67/100 | Watch | WATCH |
| 9 | ZEREBRO/USD | 0.02069 | 18.880 | 24.124 | +0.44% | -0.19% | 0.57x | 19.3 | 2026-11-30T02:20:34.063859+00:00 | Not calibrated | WEAK 9/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 61.937 | 761.59 | -0.43% | 0.90x |
| 2 | XMR/USD | 55.600 | 410.08 | -0.48% | 0.43x |
| 3 | PEPE/USD | 54.707 | 3.517e-06 | -0.11% | 0.54x |
| 4 | SENT/USD | 45.790 | 0.024469 | +0.05% | 1.16x |
| 5 | PONS/USD | 37.058 | 0.1212 | +1.25% | 0.80x |
| 6 | QNT/USD | 36.742 | 136.57 | -0.04% | 2.26x |
| 7 | XTZ/USD | 33.725 | 0.22463 | -0.54% | 2.17x |
| 8 | FUN/USD | 32.475 | 0.01143 | +0.09% | 3.93x |
| 9 | ZEREBRO/USD | 24.124 | 0.02069 | -0.19% | 0.57x |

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

- Persisted scans: 2384; predictions: 20957; observations: 1444270.
- Matured sampled outcomes across 1/6/24/48h: 53731; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46339646742 · **Generation:** 2384 · **Legacy run:** 46339646742
**Main quote time:** 2026-11-30T02:20:42.173078+00:00 · **Legacy report time:** 2026-11-30T02:21:35.559134+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 761.59 | 58.80 | -0.43% | 0.90x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 2 | PEPE/USD | 3.517e-06 | 49.50 | -0.11% | 0.54x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | QNT/USD | 136.57 | 49.13 | -0.04% | 2.26x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 4 | FUN/USD ⭐ | 0.01143 | 47.91 | +0.09% | 3.93x | STRONG 74/100 | HIGH 66/100 | Watch |
| 5 | SENT/USD | 0.024469 | 47.61 | +0.05% | 1.16x | MODERATE 49/100 | VERY_HIGH 74/100 | Watch |
| 6 | XMR/USD | 410.08 | 47.52 | -0.48% | 0.43x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XTZ/USD | 0.22463 | 42.74 | -0.54% | 2.17x | MODERATE 46/100 | VERY_HIGH 79/100 | Watch |
| 8 | PONS/USD | 0.1212 | 41.28 | +1.25% | 0.80x | MODERATE 51/100 | HIGH 67/100 | Watch |
| 9 | ZEREBRO/USD | 0.02069 | 18.88 | -0.19% | 0.57x | WEAK 9/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD ⭐ | 0.01143 | 46.70 | +0.09% | 3.93x | 5203 | STRONG 73/100 | HIGH 66/100 | Watch |

**Same-run overlap:** FUN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
