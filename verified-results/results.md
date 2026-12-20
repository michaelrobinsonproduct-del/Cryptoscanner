# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T06:17:56.805596+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50589584113
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cc7b545b8be02551abc0afca4a6fe6c234e36109 (atomic ledger/results publication)
**Ledger generation:** 4755 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.04802 | 89.201 | 75.434 | +7.96% | +1.87% | 1.44x | 18.8 | 2026-12-20T06:17:51.382154+00:00 | Not calibrated | STRONG 85/100 | HIGH 61/100 | Watch | WATCH |
| 2 | RIVER/USD | 1.3055 | 74.558 | 66.431 | +9.01% | +1.44% | 1.09x | 22.9 | 2026-12-20T06:17:51.382154+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1603 | 71.891 | 54.693 | +4.23% | +1.64% | 1.90x | 12.5 | 2026-12-20T06:17:51.382154+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | VVV/USD | 29.573 | 64.352 | 68.550 | +3.49% | +0.04% | 0.56x | 7.8 | 2026-12-20T06:17:51.382154+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.1051 | 52.391 | 38.372 | +0.59% | +0.64% | 2.08x | 9.5 | 2026-12-20T06:17:51.382154+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 6 | VET/USD | 0.004684 | 37.266 | 33.673 | +2.67% | -0.64% | 1.68x | 32.2 | 2026-12-20T06:17:51.382154+00:00 | Not calibrated | WEAK 29/100 | EXTREME 85/100 | Do nothing | WATCH |
| 7 | MORPHO/USD | 1.74146 | 30.641 | 37.030 | +1.51% | +0.23% | 0.24x | 12.0 | 2026-12-20T06:17:51.382154+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 75.434 | 0.04802 | +1.87% | 1.44x |
| 2 | VVV/USD | 68.550 | 29.573 | +0.04% | 0.56x |
| 3 | RIVER/USD | 66.431 | 1.3055 | +1.44% | 1.09x |
| 4 | PONS/USD | 54.693 | 0.1603 | +1.64% | 1.90x |
| 5 | ALGO/USD | 38.372 | 0.1051 | +0.64% | 2.08x |
| 6 | MORPHO/USD | 37.030 | 1.74146 | +0.23% | 0.24x |
| 7 | VET/USD | 33.673 | 0.004684 | -0.64% | 1.68x |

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

- Persisted scans: 4755; predictions: 46770; observations: 2873221.
- Matured sampled outcomes across 1/6/24/48h: 138161; gap abstentions: 45407. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50589584113 · **Generation:** 4755 · **Legacy run:** 50589584113
**Main quote time:** 2026-12-20T06:17:56.805596+00:00 · **Legacy report time:** 2026-12-20T06:18:28.917769+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04802 | 89.20 | +1.87% | 1.44x | STRONG 95/100 | HIGH 61/100 | Watch |
| 2 | RIVER/USD ⭐ | 1.3055 | 74.56 | +1.44% | 1.09x | STRONG 72/100 | VERY_HIGH 79/100 | Watch |
| 3 | PONS/USD ⭐ | 0.1603 | 71.89 | +1.64% | 1.90x | STRONG 86/100 | VERY_HIGH 73/100 | Watch |
| 4 | VVV/USD | 29.573 | 64.35 | +0.04% | 0.56x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 5 | ALGO/USD ⭐ | 0.1051 | 52.39 | +0.64% | 2.08x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 6 | VET/USD | 0.004684 | 37.27 | -0.64% | 1.68x | WEAK 29/100 | EXTREME 85/100 | Do nothing |
| 7 | MORPHO/USD | 1.74146 | 30.64 | +0.23% | 0.24x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04802 | 83.27 | +1.87% | 1.44x | 4332 | STRONG 87/100 | HIGH 67/100 | Watch |
| 2 | PONS/USD ⭐ | 0.1603 | 79.33 | +1.64% | 1.90x | 4409 | STRONG 90/100 | VERY_HIGH 73/100 | Watch |
| 3 | RIVER/USD ⭐ | 1.3112 | 76.42 | +1.44% | 1.09x | 3095 | STRONG 73/100 | VERY_HIGH 79/100 | Watch |
| 4 | ALGO/USD ⭐ | 0.10516 | 41.45 | +0.64% | 2.08x | 5223 | STRONG 86/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** STRK/USD, RIVER/USD, PONS/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
