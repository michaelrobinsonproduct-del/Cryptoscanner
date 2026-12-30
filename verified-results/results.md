# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T07:14:15.376750+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52700543564
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9a917ea7d059eec5af4d8f1eb6f7ba794dddef79 (atomic ledger/results publication)
**Ledger generation:** 5910 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04391 | 106.709 | 89.524 | +7.60% | +0.44% | 6.30x | 9.1 | 2026-12-30T07:14:09.189011+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.09769 | 104.985 | 93.137 | +9.05% | -0.63% | 3.69x | 13.3 | 2026-12-30T07:14:09.189011+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 3 | STRK/USD | 0.06305 | 100.012 | 89.562 | +7.45% | -0.10% | 2.09x | 7.9 | 2026-12-30T07:14:09.189011+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PENGU/USD | 0.00363 | 92.525 | 85.794 | +10.77% | +1.26% | 1.04x | 13.8 | 2026-12-30T07:14:09.189011+00:00 | Not calibrated | STRONG 76/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ZEC/USD | 934.46 | 91.880 | 97.162 | +8.05% | -0.47% | 0.71x | 5.7 | 2026-12-30T07:14:09.189011+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | DASH/USD | 31.054 | 86.644 | 73.629 | +6.34% | +0.00% | 2.30x | 16.8 | 2026-12-30T07:14:09.189011+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1568.39 | 74.357 | 69.195 | +2.10% | -0.22% | 1.63x | 1.0 | 2026-12-30T07:14:09.189011+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SAGA/USD | 0.01159 | 61.899 | 62.778 | +8.22% | -1.19% | 1.51x | 26.0 | 2026-12-30T07:14:09.189011+00:00 | Not calibrated | WEAK 41/100 | EXTREME 89/100 | Do nothing | WATCH |
| 9 | XBT/USD | 48577.4 | 58.509 | 63.071 | +1.15% | -0.10% | 0.59x | 0.0 | 2026-12-30T07:14:09.189011+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | SOL/USD | 59.96 | 54.688 | 61.957 | +1.11% | -0.13% | 0.34x | 1.7 | 2026-12-30T07:14:09.189011+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | UNI/USD | 4.6071 | 52.316 | 62.694 | +2.08% | -0.38% | 0.15x | 5.4 | 2026-12-30T07:14:09.189011+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | HYPE/USD | 65.28 | 52.036 | 59.637 | +0.77% | -0.53% | 0.51x | 1.5 | 2026-12-30T07:14:09.189011+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.162 | 934.46 | -0.47% | 0.71x |
| 2 | CC/USD | 93.137 | 0.09769 | -0.63% | 3.69x |
| 3 | STRK/USD | 89.562 | 0.06305 | -0.10% | 2.09x |
| 4 | NIGHT/USD | 89.524 | 0.04391 | +0.44% | 6.30x |
| 5 | PENGU/USD | 85.794 | 0.00363 | +1.26% | 1.04x |
| 6 | DASH/USD | 73.629 | 31.054 | +0.00% | 2.30x |
| 7 | ETH/USD | 69.195 | 1568.39 | -0.22% | 1.63x |
| 8 | XBT/USD | 63.071 | 48577.4 | -0.10% | 0.59x |
| 9 | SAGA/USD | 62.778 | 0.01159 | -1.19% | 1.51x |
| 10 | UNI/USD | 62.694 | 4.6071 | -0.38% | 0.15x |
| 11 | SOL/USD | 61.957 | 59.96 | -0.13% | 0.34x |
| 12 | HYPE/USD | 59.637 | 65.28 | -0.53% | 0.51x |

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

- Persisted scans: 5910; predictions: 56950; observations: 3569117.
- Matured sampled outcomes across 1/6/24/48h: 173590; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1163 (sampled only; not a success-rate estimate).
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

**Writer:** 52700543564 · **Generation:** 5910 · **Legacy run:** 52700543564
**Main quote time:** 2026-12-30T07:14:15.376750+00:00 · **Legacy report time:** 2026-12-30T07:14:48.458610+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04391 | 106.71 | +0.44% | 6.30x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD | 0.09769 | 104.99 | -0.63% | 3.69x | STRONG 75/100 | HIGH 67/100 | Watch |
| 3 | STRK/USD | 0.06305 | 100.01 | -0.10% | 2.09x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | PENGU/USD ⭐ | 0.00363 | 92.52 | +1.26% | 1.04x | STRONG 86/100 | HIGH 68/100 | Watch |
| 5 | ZEC/USD | 934.46 | 91.88 | -0.47% | 0.71x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 6 | DASH/USD | 31.054 | 86.64 | +0.00% | 2.30x | STRONG 83/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD | 1568.39 | 74.36 | -0.22% | 1.63x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 8 | SAGA/USD | 0.01159 | 61.90 | -1.19% | 1.51x | WEAK 41/100 | EXTREME 89/100 | Do nothing |
| 9 | XBT/USD | 48577.4 | 58.51 | -0.10% | 0.59x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | SOL/USD | 59.96 | 54.69 | -0.13% | 0.34x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | UNI/USD | 4.6071 | 52.32 | -0.38% | 0.15x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | HYPE/USD | 65.28 | 52.04 | -0.53% | 0.51x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.0437 | 90.71 | +0.44% | 6.30x | 27405 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | PENGU/USD ⭐ | 0.003648 | 84.62 | +1.26% | 1.04x | 10442 | STRONG 87/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NIGHT/USD, PENGU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
