# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T08:28:12.483837+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52481236892
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c4df23c877e204a665e351c007243d4d764c3ec8 (atomic ledger/results publication)
**Ledger generation:** 5777 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 38.397 | 85.725 | 82.356 | +4.58% | +1.41% | 0.63x | 9.4 | 2026-12-29T08:28:03.742252+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | SUI/USD | 0.5582 | 70.830 | 53.577 | +0.40% | +0.45% | 3.35x | 3.6 | 2026-12-29T08:28:03.742252+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | AKE/USD | 0.00040815 | 58.249 | 61.117 | +9.78% | +0.55% | 0.44x | 31.9 | 2026-12-29T08:28:03.742252+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | NEAR/USD | 2.2198 | 54.121 | 57.515 | +0.62% | +0.66% | 0.33x | 3.6 | 2026-12-29T08:28:03.742252+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003215 | 51.564 | 40.841 | +1.39% | +0.25% | 1.95x | 3.1 | 2026-12-29T08:28:03.742252+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 6 | KMNO/USD | 0.01919 | 48.817 | 73.550 | +9.22% | -4.32% | 0.69x | 5.2 | 2026-12-29T08:28:03.742252+00:00 | Not calibrated | WEAK 29/100 | EXTREME 92/100 | Do nothing | WATCH |
| 7 | UNI/USD | 4.6568 | 41.322 | 42.188 | +0.43% | +0.43% | 0.70x | 5.2 | 2026-12-29T08:28:03.742252+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.72 | 40.688 | 41.025 | +0.26% | -0.36% | 1.14x | 8.5 | 2026-12-29T08:28:03.742252+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.285657 | 39.783 | 40.951 | +0.48% | +0.21% | 0.78x | 0.0 | 2026-12-29T08:28:03.742252+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 10 | LINK/USD | 7.61117 | 39.213 | 42.593 | +0.40% | +0.69% | 0.32x | 4.3 | 2026-12-29T08:28:03.742252+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | HBAR/USD | 0.04578 | 39.106 | 42.505 | +0.75% | +0.68% | 0.32x | 4.4 | 2026-12-29T08:28:03.742252+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ICP/USD | 1.412 | 27.373 | 28.149 | +0.28% | +0.36% | 0.74x | 14.2 | 2026-12-29T08:28:03.742252+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 82.356 | 38.397 | +1.41% | 0.63x |
| 2 | KMNO/USD | 73.550 | 0.01919 | -4.32% | 0.69x |
| 3 | AKE/USD | 61.117 | 0.00040815 | +0.55% | 0.44x |
| 4 | NEAR/USD | 57.515 | 2.2198 | +0.66% | 0.33x |
| 5 | SUI/USD | 53.577 | 0.5582 | +0.45% | 3.35x |
| 6 | LINK/USD | 42.593 | 7.61117 | +0.69% | 0.32x |
| 7 | HBAR/USD | 42.505 | 0.04578 | +0.68% | 0.32x |
| 8 | UNI/USD | 42.188 | 4.6568 | +0.43% | 0.70x |
| 9 | DGAI/USD | 41.025 | 0.72 | -0.36% | 1.14x |
| 10 | TRX/USD | 40.951 | 0.285657 | +0.21% | 0.78x |
| 11 | PENGU/USD | 40.841 | 0.003215 | +0.25% | 1.95x |
| 12 | ICP/USD | 28.149 | 1.412 | +0.36% | 0.74x |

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

- Persisted scans: 5777; predictions: 55417; observations: 3488705.
- Matured sampled outcomes across 1/6/24/48h: 168765; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1145 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52481236892 · **Generation:** 5777 · **Legacy run:** 52481236892
**Main quote time:** 2026-12-29T08:28:12.483837+00:00 · **Legacy report time:** 2026-12-29T08:28:47.053051+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 38.397 | 85.73 | +1.41% | 0.63x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 2 | SUI/USD ⭐ | 0.5582 | 70.83 | +0.45% | 3.35x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | AKE/USD | 0.00040815 | 58.25 | +0.55% | 0.44x | MODERATE 49/100 | EXTREME 87/100 | Do nothing |
| 4 | NEAR/USD | 2.2198 | 54.12 | +0.66% | 0.33x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 5 | PENGU/USD | 0.003215 | 51.56 | +0.25% | 1.95x | STRONG 71/100 | HIGH 60/100 | Watch |
| 6 | KMNO/USD | 0.01919 | 48.82 | -4.32% | 0.69x | WEAK 29/100 | EXTREME 92/100 | Do nothing |
| 7 | UNI/USD | 4.6568 | 41.32 | +0.43% | 0.70x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 8 | DGAI/USD | 0.72 | 40.69 | -0.36% | 1.14x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 9 | TRX/USD | 0.285657 | 39.78 | +0.21% | 0.78x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 10 | LINK/USD | 7.61117 | 39.21 | +0.69% | 0.32x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 11 | HBAR/USD | 0.04578 | 39.11 | +0.68% | 0.32x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 12 | ICP/USD | 1.412 | 27.37 | +0.36% | 0.74x | WEAK 39/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.5576 | 59.76 | +0.45% | 3.35x | 5329 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 2 | ZAMA/USD | 0.02993 | 56.06 | +0.64% | 1.68x | 1195 | MODERATE 68/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
