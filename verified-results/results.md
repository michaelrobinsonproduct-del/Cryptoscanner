# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T18:14:17.872505+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46481209250
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 0b3f62bbb2d35bcecc8139b295df0f7c26b746d8 (atomic ledger/results publication)
**Ledger generation:** 2477 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.9805 | 74.292 | 59.074 | +0.89% | +0.04% | 2.54x | 4.4 | 2026-11-30T18:14:09.304923+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 2 | SKY/USD | 0.04927 | 73.942 | 67.075 | +5.17% | +0.59% | 1.39x | 10.2 | 2026-11-30T18:14:09.304923+00:00 | Not calibrated | STRONG 77/100 | HIGH 66/100 | Watch | WATCH |
| 3 | ZEC/USD | 770 | 62.833 | 69.360 | +2.61% | -0.57% | 0.63x | 7.8 | 2026-11-30T18:14:09.304923+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | AVAX/USD | 6.415 | 60.338 | 45.493 | +0.45% | -0.03% | 2.60x | 4.7 | 2026-11-30T18:14:09.304923+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 5 | 2Z/USD | 0.01712 | 56.653 | 59.117 | +9.18% | -0.06% | 0.78x | 35.1 | 2026-11-30T18:14:09.304923+00:00 | Not calibrated | WEAK 18/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | TRUMP/USD | 0.741 | 52.576 | 60.910 | +4.51% | -0.01% | 0.17x | 12.2 | 2026-11-30T18:14:09.304923+00:00 | Not calibrated | WEAK 26/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | XDG/USD | 0.0579273 | 49.890 | 60.937 | +0.85% | -0.35% | 0.07x | 0.1 | 2026-11-30T18:14:09.304923+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | SENT/USD | 0.024508 | 45.265 | 46.402 | +2.73% | -0.67% | 1.22x | 6.9 | 2026-11-30T18:14:09.304923+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | DOT/USD | 0.6436 | 41.065 | 46.465 | +2.05% | +0.44% | 0.24x | 1.6 | 2026-11-30T18:14:09.304923+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | CAP/USD | 0.093661 | 39.283 | 47.676 | +2.63% | -0.28% | 0.30x | 6.1 | 2026-11-30T18:14:09.304923+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 69.360 | 770 | -0.57% | 0.63x |
| 2 | SKY/USD | 67.075 | 0.04927 | +0.59% | 1.39x |
| 3 | XDG/USD | 60.937 | 0.0579273 | -0.35% | 0.07x |
| 4 | TRUMP/USD | 60.910 | 0.741 | -0.01% | 0.17x |
| 5 | 2Z/USD | 59.117 | 0.01712 | -0.06% | 0.78x |
| 6 | NEAR/USD | 59.074 | 2.9805 | +0.04% | 2.54x |
| 7 | CAP/USD | 47.676 | 0.093661 | -0.28% | 0.30x |
| 8 | DOT/USD | 46.465 | 0.6436 | +0.44% | 0.24x |
| 9 | SENT/USD | 46.402 | 0.024508 | -0.67% | 1.22x |
| 10 | AVAX/USD | 45.493 | 6.415 | -0.03% | 2.60x |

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

- Persisted scans: 2477; predictions: 22063; observations: 1500918.
- Matured sampled outcomes across 1/6/24/48h: 57265; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46481209250 · **Generation:** 2477 · **Legacy run:** 46481209250
**Main quote time:** 2026-11-30T18:14:17.872505+00:00 · **Legacy report time:** 2026-11-30T18:15:00.169784+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.9805 | 74.29 | +0.04% | 2.54x | STRONG 82/100 | HIGH 55/100 | Watch |
| 2 | SKY/USD ⭐ | 0.04927 | 73.94 | +0.59% | 1.39x | STRONG 87/100 | HIGH 66/100 | Watch |
| 3 | ZEC/USD | 770 | 62.83 | -0.57% | 0.63x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 4 | AVAX/USD | 6.415 | 60.34 | -0.03% | 2.60x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 5 | 2Z/USD | 0.01712 | 56.65 | -0.06% | 0.78x | WEAK 18/100 | EXTREME 85/100 | Do nothing |
| 6 | TRUMP/USD | 0.741 | 52.58 | -0.01% | 0.17x | WEAK 26/100 | EXTREME 87/100 | Do nothing |
| 7 | XDG/USD | 0.0579273 | 49.89 | -0.35% | 0.07x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | SENT/USD | 0.024508 | 45.27 | -0.67% | 1.22x | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | DOT/USD | 0.6436 | 41.07 | +0.44% | 0.24x | MODERATE 51/100 | VERY_HIGH 75/100 | Watch |
| 10 | CAP/USD | 0.093661 | 39.28 | -0.28% | 0.30x | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.04927 | 76.93 | +0.59% | 1.39x | 6524 | STRONG 88/100 | HIGH 66/100 | Watch |

**Same-run overlap:** SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
