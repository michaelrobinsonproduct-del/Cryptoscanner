# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T03:31:51.937613+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50575419354
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3661ce8704bfb01bf26ed8f0d30fe513f807c787 (atomic ledger/results publication)
**Ledger generation:** 4744 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ARB/USD | 0.1135 | 58.126 | 45.762 | +2.90% | -0.53% | 7.82x | 17.6 | 2026-12-20T03:31:47.661126+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | VVV/USD | 29.307 | 52.276 | 61.490 | +2.56% | -0.26% | 0.21x | 8.6 | 2026-12-20T03:31:47.661126+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | RIVER/USD | 1.2118 | 51.629 | 24.411 | +1.19% | +2.44% | 7.27x | 33.3 | 2026-12-20T03:31:47.661126+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | PONS/USD | 0.1548 | 47.710 | 29.448 | +0.65% | +0.65% | 4.27x | 12.9 | 2026-12-20T03:31:47.661126+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.4858 | 42.492 | 39.169 | +1.59% | -0.09% | 1.38x | 16.9 | 2026-12-20T03:31:47.661126+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 72/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 61.490 | 29.307 | -0.26% | 0.21x |
| 2 | ARB/USD | 45.762 | 0.1135 | -0.53% | 7.82x |
| 3 | PEARL/USD | 39.169 | 1.4858 | -0.09% | 1.38x |
| 4 | PONS/USD | 29.448 | 0.1548 | +0.65% | 4.27x |
| 5 | RIVER/USD | 24.411 | 1.2118 | +2.44% | 7.27x |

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

- Persisted scans: 4744; predictions: 46705; observations: 2866599.
- Matured sampled outcomes across 1/6/24/48h: 137823; gap abstentions: 45278. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50575419354 · **Generation:** 4744 · **Legacy run:** 50575419354
**Main quote time:** 2026-12-20T03:31:51.937613+00:00 · **Legacy report time:** 2026-12-20T03:32:27.599355+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ARB/USD | 0.1135 | 58.13 | -0.53% | 7.82x | MODERATE 54/100 | VERY_HIGH 72/100 | Watch |
| 2 | VVV/USD | 29.307 | 52.28 | -0.26% | 0.21x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | RIVER/USD ⭐ | 1.2118 | 51.63 | +2.44% | 7.27x | STRONG 81/100 | VERY_HIGH 72/100 | Watch |
| 4 | PONS/USD ⭐ | 0.1548 | 47.71 | +0.65% | 4.27x | STRONG 84/100 | VERY_HIGH 73/100 | Watch |
| 5 | PEARL/USD | 1.4858 | 42.49 | -0.09% | 1.38x | WEAK 36/100 | VERY_HIGH 72/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.2079 | 49.30 | +2.44% | 7.27x | 3230 | STRONG 80/100 | VERY_HIGH 72/100 | Watch |
| 2 | PONS/USD ⭐ | 0.1551 | 44.98 | +0.65% | 4.27x | 4557 | STRONG 87/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** RIVER/USD, PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
