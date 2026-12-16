# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T19:09:28.257041+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49879756400
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 55452ab3cdd93c69b5efac5a280ac5b230e0b656 (atomic ledger/results publication)
**Ledger generation:** 4412 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.637e-06 | 104.334 | 80.003 | +5.21% | +1.87% | 5.42x | 8.3 | 2026-12-16T19:09:21.115091+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | FARTCOIN/USD | 0.06126 | 88.668 | 69.054 | +5.33% | +0.92% | 2.70x | 11.4 | 2026-12-16T19:09:21.115091+00:00 | Not calibrated | STRONG 94/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | TAO/USD | 150.3521 | 87.454 | 83.798 | +4.11% | +0.92% | 0.91x | 0.0 | 2026-12-16T19:09:21.115091+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1003 | 87.132 | 68.197 | +4.05% | +1.21% | 2.29x | 10.0 | 2026-12-16T19:09:21.115091+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SENT/USD | 0.024555 | 78.981 | 60.144 | +8.28% | +0.77% | 14.84x | 31.7 | 2026-12-16T19:09:21.115091+00:00 | Not calibrated | STRONG 84/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | FIL/USD | 0.3897 | 77.814 | 55.413 | +3.89% | +1.48% | 4.07x | 7.7 | 2026-12-16T19:09:21.115091+00:00 | Not calibrated | STRONG 94/100 | HIGH 60/100 | Consider small entry | WATCH |
| 7 | WLD/USD | 0.1988 | 72.177 | 73.225 | +6.77% | -0.79% | 1.29x | 10.1 | 2026-12-16T19:09:21.115091+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | PENGU/USD | 0.003128 | 71.464 | 50.989 | +3.10% | +1.09% | 5.32x | 6.4 | 2026-12-16T19:09:21.115091+00:00 | Not calibrated | STRONG 91/100 | HIGH 60/100 | Consider small entry | WATCH |
| 9 | LTC/USD | 40.83 | 70.851 | 55.113 | +0.54% | +0.15% | 2.72x | 7.4 | 2026-12-16T19:09:21.115091+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 10 | HYPE/USD | 63.24 | 69.846 | 67.073 | +1.95% | +0.48% | 1.04x | 3.2 | 2026-12-16T19:09:21.115091+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 11 | ZEC/USD | 625.25 | 66.069 | 60.119 | +1.34% | +0.69% | 1.25x | 8.5 | 2026-12-16T19:09:21.115091+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 12 | ZRO/USD | 0.637 | 65.859 | 66.920 | +5.64% | +0.63% | 0.58x | 15.7 | 2026-12-16T19:09:21.115091+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 83.798 | 150.3521 | +0.92% | 0.91x |
| 2 | PEPE/USD | 80.003 | 3.637e-06 | +1.87% | 5.42x |
| 3 | WLD/USD | 73.225 | 0.1988 | -0.79% | 1.29x |
| 4 | FARTCOIN/USD | 69.054 | 0.06126 | +0.92% | 2.70x |
| 5 | ENA/USD | 68.197 | 0.1003 | +1.21% | 2.29x |
| 6 | HYPE/USD | 67.073 | 63.24 | +0.48% | 1.04x |
| 7 | ZRO/USD | 66.920 | 0.637 | +0.63% | 0.58x |
| 8 | SENT/USD | 60.144 | 0.024555 | +0.77% | 14.84x |
| 9 | ZEC/USD | 60.119 | 625.25 | +0.69% | 1.25x |
| 10 | FIL/USD | 55.413 | 0.3897 | +1.48% | 4.07x |
| 11 | LTC/USD | 55.113 | 40.83 | +0.15% | 2.72x |
| 12 | PENGU/USD | 50.989 | 0.003128 | +1.09% | 5.32x |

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

- Persisted scans: 4412; predictions: 42829; observations: 2667265.
- Matured sampled outcomes across 1/6/24/48h: 126047; gap abstentions: 40241. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49879756400 · **Generation:** 4412 · **Legacy run:** 49879756400
**Main quote time:** 2026-12-16T19:09:28.257041+00:00 · **Legacy report time:** 2026-12-16T19:09:54.189628+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.637e-06 | 104.33 | +1.87% | 5.42x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | FARTCOIN/USD ⭐ | 0.06126 | 88.67 | +0.92% | 2.70x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | TAO/USD | 150.3521 | 87.45 | +0.92% | 0.91x | STRONG 74/100 | HIGH 62/100 | Watch |
| 4 | ENA/USD ⭐ | 0.1003 | 87.13 | +1.21% | 2.29x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SENT/USD ⭐ | 0.024555 | 78.98 | +0.77% | 14.84x | STRONG 94/100 | VERY_HIGH 79/100 | Watch |
| 6 | FIL/USD ⭐ | 0.3897 | 77.81 | +1.48% | 4.07x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 7 | WLD/USD | 0.1988 | 72.18 | -0.79% | 1.29x | WEAK 41/100 | VERY_HIGH 72/100 | Watch |
| 8 | PENGU/USD | 0.003128 | 71.46 | +1.09% | 5.32x | STRONG 91/100 | HIGH 60/100 | Consider small entry |
| 9 | LTC/USD | 40.83 | 70.85 | +0.15% | 2.72x | STRONG 80/100 | HIGH 55/100 | Watch |
| 10 | HYPE/USD ⭐ | 63.24 | 69.85 | +0.48% | 1.04x | STRONG 80/100 | HIGH 62/100 | Watch |
| 11 | ZEC/USD | 625.25 | 66.07 | +0.69% | 1.25x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 12 | ZRO/USD | 0.637 | 65.86 | +0.63% | 0.58x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.637e-06 | 98.22 | +1.87% | 5.42x | 5140 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1005 | 87.74 | +1.21% | 2.29x | 4985 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | FARTCOIN/USD ⭐ | 0.06119 | 84.03 | +0.92% | 2.70x | 3194 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | SENT/USD ⭐ | 0.024555 | 77.31 | +0.77% | 14.84x | 2211 | STRONG 99/100 | VERY_HIGH 73/100 | Watch |
| 5 | FIL/USD ⭐ | 0.3897 | 76.09 | +1.48% | 4.07x | 1887 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 6 | HYPE/USD ⭐ | 63.29 | 71.64 | +0.48% | 1.04x | 17228 | STRONG 81/100 | HIGH 62/100 | Watch |

**Same-run overlap:** PEPE/USD, FARTCOIN/USD, ENA/USD, SENT/USD, FIL/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
