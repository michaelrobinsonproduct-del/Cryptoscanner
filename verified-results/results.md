# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T03:14:08.284556+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48218725363
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c240f88c71505758be22f484d5cb619640c9a8f7 (atomic ledger/results publication)
**Ledger generation:** 3489 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | KAT/USD | 0.002505 | 65.950 | 74.004 | +11.88% | -1.51% | 0.95x | 4.0 | 2026-12-09T03:14:04.075125+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 2 | FIGHT/USD | 0.02574 | 63.708 | 61.839 | +8.75% | -0.04% | 1.21x | 31.1 | 2026-12-09T03:14:04.075125+00:00 | Not calibrated | WEAK 32/100 | EXTREME 85/100 | Do nothing | WATCH |
| 3 | AUD/USD | 0.65924 | 54.264 | 46.682 | +0.28% | +0.07% | 1.72x | 0.9 | 2026-12-09T03:14:04.075125+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PONS/USD | 0.1124 | 49.566 | 50.086 | +3.98% | +0.45% | 0.72x | 17.9 | 2026-12-09T03:14:04.075125+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | APE/USD | 0.04231 | 46.456 | 50.945 | +5.07% | +0.29% | 0.41x | 35.5 | 2026-12-09T03:14:04.075125+00:00 | Not calibrated | WEAK 38/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | W/USD | 0.007106 | 38.950 | 27.156 | +0.88% | -0.08% | 2.22x | 19.7 | 2026-12-09T03:14:04.075125+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | XAUT/USD | 3747 | 33.665 | 34.548 | +0.43% | +0.38% | 0.72x | 0.5 | 2026-12-09T03:14:04.075125+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | AZTEC/USD | 0.008807 | 32.539 | 35.945 | +2.98% | +0.56% | 0.38x | 31.7 | 2026-12-09T03:14:04.075125+00:00 | Not calibrated | WEAK 36/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | KAT/USD | 74.004 | 0.002505 | -1.51% | 0.95x |
| 2 | FIGHT/USD | 61.839 | 0.02574 | -0.04% | 1.21x |
| 3 | APE/USD | 50.945 | 0.04231 | +0.29% | 0.41x |
| 4 | PONS/USD | 50.086 | 0.1124 | +0.45% | 0.72x |
| 5 | AUD/USD | 46.682 | 0.65924 | +0.07% | 1.72x |
| 6 | AZTEC/USD | 35.945 | 0.008807 | +0.56% | 0.38x |
| 7 | XAUT/USD | 34.548 | 3747 | +0.38% | 0.72x |
| 8 | W/USD | 27.156 | 0.007106 | -0.08% | 2.22x |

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

- Persisted scans: 3489; predictions: 32711; observations: 2115131.
- Matured sampled outcomes across 1/6/24/48h: 92553; gap abstentions: 35329. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48218725363 · **Generation:** 3489 · **Legacy run:** 48218725363
**Main quote time:** 2026-12-09T03:14:08.284556+00:00 · **Legacy report time:** 2026-12-09T03:14:44.334493+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | KAT/USD | 0.002505 | 65.95 | -1.51% | 0.95x | WEAK 38/100 | VERY_HIGH 84/100 | Do nothing |
| 2 | FIGHT/USD | 0.02574 | 63.71 | -0.04% | 1.21x | WEAK 32/100 | EXTREME 85/100 | Do nothing |
| 3 | AUD/USD ⭐ | 0.65924 | 54.26 | +0.07% | 1.72x | STRONG 72/100 | HIGH 55/100 | Watch |
| 4 | PONS/USD | 0.1124 | 49.57 | +0.45% | 0.72x | MODERATE 50/100 | EXTREME 88/100 | Do nothing |
| 5 | APE/USD | 0.04231 | 46.46 | +0.29% | 0.41x | WEAK 38/100 | EXTREME 87/100 | Do nothing |
| 6 | W/USD | 0.007106 | 38.95 | -0.08% | 2.22x | WEAK 44/100 | VERY_HIGH 79/100 | Watch |
| 7 | XAUT/USD | 3747 | 33.67 | +0.38% | 0.72x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |
| 8 | AZTEC/USD | 0.008807 | 32.54 | +0.56% | 0.38x | WEAK 36/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AUD/USD ⭐ | 0.65922 | 51.05 | +0.07% | 1.72x | 4855 | STRONG 71/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD | 347.54 | 47.89 | +0.23% | 2.93x | 12078 | STRONG 74/100 | HIGH 61/100 | Watch |

**Same-run overlap:** AUD/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
