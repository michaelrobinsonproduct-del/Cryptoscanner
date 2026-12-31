# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T05:30:32.712850+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52908283339
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 55ba871ea8b3786285ac28514771a79dee868532 (atomic ledger/results publication)
**Ledger generation:** 6020 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DASH/USD | 36.58 | 105.508 | 95.069 | +6.91% | -0.47% | 2.28x | 9.9 | 2026-12-31T05:30:24.838496+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LIGHTER/USD | 2.57 | 97.247 | 85.617 | +6.82% | +0.59% | 1.87x | 11.7 | 2026-12-31T05:30:24.838496+00:00 | Not calibrated | STRONG 89/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 69.95 | 95.891 | 93.558 | +5.71% | +0.13% | 1.17x | 2.9 | 2026-12-31T05:30:24.838496+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ZEC/USD | 1037.68 | 92.843 | 96.577 | +6.61% | -0.07% | 0.66x | 6.8 | 2026-12-31T05:30:24.838496+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | CC/USD | 0.10503 | 92.167 | 97.620 | +7.91% | -1.45% | 1.18x | 4.8 | 2026-12-31T05:30:24.838496+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 6 | STRK/USD | 0.08211 | 84.103 | 90.238 | +11.58% | -1.52% | 1.15x | 19.5 | 2026-12-31T05:30:24.838496+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 7 | NEAR/USD | 2.6427 | 80.811 | 76.352 | +3.67% | +0.54% | 1.18x | 8.7 | 2026-12-31T05:30:24.838496+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.003698 | 80.730 | 91.857 | +6.20% | -0.91% | 0.34x | 8.1 | 2026-12-31T05:30:24.838496+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | LTC/USD | 41.39 | 75.867 | 75.231 | +3.06% | +0.17% | 0.98x | 2.4 | 2026-12-31T05:30:24.838496+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ZAMA/USD | 0.03946 | 74.342 | 73.257 | +9.10% | -0.73% | 1.47x | 10.1 | 2026-12-31T05:30:24.838496+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 11 | PENGU/USD | 0.003752 | 69.407 | 81.217 | +5.63% | -0.74% | 0.19x | 8.0 | 2026-12-31T05:30:24.838496+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ETH/USD | 1642.26 | 67.513 | 75.909 | +2.99% | -0.13% | 0.23x | 0.1 | 2026-12-31T05:30:24.838496+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 97.620 | 0.10503 | -1.45% | 1.18x |
| 2 | ZEC/USD | 96.577 | 1037.68 | -0.07% | 0.66x |
| 3 | DASH/USD | 95.069 | 36.58 | -0.47% | 2.28x |
| 4 | HYPE/USD | 93.558 | 69.95 | +0.13% | 1.17x |
| 5 | PUMP/USD | 91.857 | 0.003698 | -0.91% | 0.34x |
| 6 | STRK/USD | 90.238 | 0.08211 | -1.52% | 1.15x |
| 7 | LIGHTER/USD | 85.617 | 2.57 | +0.59% | 1.87x |
| 8 | PENGU/USD | 81.217 | 0.003752 | -0.74% | 0.19x |
| 9 | NEAR/USD | 76.352 | 2.6427 | +0.54% | 1.18x |
| 10 | ETH/USD | 75.909 | 1642.26 | -0.13% | 0.23x |
| 11 | LTC/USD | 75.231 | 41.39 | +0.17% | 0.98x |
| 12 | ZAMA/USD | 73.257 | 0.03946 | -0.73% | 1.47x |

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

- Persisted scans: 6020; predictions: 58260; observations: 3635635.
- Matured sampled outcomes across 1/6/24/48h: 178623; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1197 (sampled only; not a success-rate estimate).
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

**Writer:** 52908283339 · **Generation:** 6020 · **Legacy run:** 52908283339
**Main quote time:** 2026-12-31T05:30:32.712850+00:00 · **Legacy report time:** 2026-12-31T05:31:13.777118+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DASH/USD | 36.58 | 105.51 | -0.47% | 2.28x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | LIGHTER/USD ⭐ | 2.57 | 97.25 | +0.59% | 1.87x | STRONG 99/100 | HIGH 61/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 69.95 | 95.89 | +0.13% | 1.17x | STRONG 83/100 | HIGH 62/100 | Watch |
| 4 | ZEC/USD | 1037.68 | 92.84 | -0.07% | 0.66x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 5 | CC/USD | 0.10503 | 92.17 | -1.45% | 1.18x | MODERATE 56/100 | VERY_HIGH 72/100 | Do nothing |
| 6 | STRK/USD | 0.08211 | 84.10 | -1.52% | 1.15x | MODERATE 47/100 | VERY_HIGH 78/100 | Do nothing |
| 7 | NEAR/USD ⭐ | 2.6427 | 80.81 | +0.54% | 1.18x | STRONG 85/100 | HIGH 62/100 | Watch |
| 8 | PUMP/USD | 0.003698 | 80.73 | -0.91% | 0.34x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 9 | LTC/USD | 41.39 | 75.87 | +0.17% | 0.98x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 10 | ZAMA/USD | 0.03946 | 74.34 | -0.73% | 1.47x | MODERATE 52/100 | VERY_HIGH 72/100 | Watch |
| 11 | PENGU/USD | 0.003752 | 69.41 | -0.74% | 0.19x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 12 | ETH/USD | 1642.26 | 67.51 | -0.13% | 0.23x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 69.92 | 98.20 | +0.13% | 1.17x | 16613 | STRONG 84/100 | HIGH 62/100 | Watch |
| 2 | LIGHTER/USD ⭐ | 2.57 | 85.12 | +0.59% | 1.87x | 7059 | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.6437 | 84.45 | +0.54% | 1.18x | 32969 | STRONG 87/100 | HIGH 62/100 | Watch |
| 4 | AERO/USD | 0.4317 | 82.13 | +0.58% | 4.16x | 2979 | STRONG 91/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** LIGHTER/USD, HYPE/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
