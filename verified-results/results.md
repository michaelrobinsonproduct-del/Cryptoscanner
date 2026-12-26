# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T10:41:11.055273+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51935398290
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ff0b09a312b759ba93784e79f45b4bbbd35e228f (atomic ledger/results publication)
**Ledger generation:** 5466 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.00925 | 69.233 | 70.400 | +7.56% | +0.76% | 0.50x | 10.8 | 2026-12-26T10:41:08.390527+00:00 | Not calibrated | MODERATE 60/100 | EXTREME 88/100 | Do nothing | WATCH |
| 2 | CAP/USD | 0.107778 | 64.620 | 58.381 | +2.86% | +0.25% | 1.50x | 1.9 | 2026-12-26T10:41:08.390527+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 3 | CC/USD | 0.09221 | 58.636 | 66.088 | +3.95% | +0.24% | 0.14x | 2.2 | 2026-12-26T10:41:08.390527+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.72084 | 52.273 | 55.616 | +2.21% | +0.17% | 0.58x | 7.2 | 2026-12-26T10:41:08.390527+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | W/USD | 0.006411 | 33.927 | 29.821 | +0.88% | +0.39% | 1.22x | 14.1 | 2026-12-26T10:41:08.390527+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 70.400 | 0.00925 | +0.76% | 0.50x |
| 2 | CC/USD | 66.088 | 0.09221 | +0.24% | 0.14x |
| 3 | CAP/USD | 58.381 | 0.107778 | +0.25% | 1.50x |
| 4 | DGAI/USD | 55.616 | 0.72084 | +0.17% | 0.58x |
| 5 | W/USD | 29.821 | 0.006411 | +0.39% | 1.22x |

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

- Persisted scans: 5466; predictions: 52987; observations: 3300807.
- Matured sampled outcomes across 1/6/24/48h: 159360; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51935398290 · **Generation:** 5466 · **Legacy run:** 51935398290
**Main quote time:** 2026-12-26T10:41:11.055273+00:00 · **Legacy report time:** 2026-12-26T10:41:37.580297+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD | 0.00925 | 69.23 | +0.76% | 0.50x | MODERATE 60/100 | EXTREME 88/100 | Do nothing |
| 2 | CAP/USD ⭐ | 0.107778 | 64.62 | +0.25% | 1.50x | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 3 | CC/USD | 0.09221 | 58.64 | +0.24% | 0.14x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 4 | DGAI/USD | 0.72084 | 52.27 | +0.17% | 0.58x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 5 | W/USD ⭐ | 0.006411 | 33.93 | +0.39% | 1.22x | MODERATE 57/100 | VERY_HIGH 80/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.107946 | 69.56 | +0.25% | 1.50x | 8023 | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 2 | W/USD ⭐ | 0.006411 | 21.12 | +0.39% | 1.22x | 972 | MODERATE 51/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** CAP/USD, W/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
