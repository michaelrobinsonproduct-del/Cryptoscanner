# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T07:47:25.956166+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50597524367
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** db44a29a708cf3616f9e321b909e847ca877c5b0 (atomic ledger/results publication)
**Ledger generation:** 4762 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.11811 | 76.019 | 55.144 | +4.19% | +1.18% | 9.05x | 18.7 | 2026-12-20T07:47:19.434743+00:00 | Not calibrated | STRONG 88/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.10823 | 73.126 | 60.890 | +3.59% | +1.74% | 1.35x | 9.2 | 2026-12-20T07:47:19.434743+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 3 | VVV/USD | 29.397 | 59.022 | 62.989 | +2.88% | +0.09% | 0.56x | 9.9 | 2026-12-20T07:47:19.434743+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PROS/USD | 0.6085 | 53.549 | 39.543 | +1.35% | +0.77% | 2.01x | 3.3 | 2026-12-20T07:47:19.434743+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 3.675 | 51.122 | 40.934 | +2.21% | +3.15% | 0.45x | 17.5 | 2026-12-20T07:47:19.434743+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 91/100 | Do nothing | WATCH |
| 6 | PONS/USD | 0.1575 | 48.319 | 41.793 | +2.41% | -0.31% | 1.81x | 12.7 | 2026-12-20T07:47:19.434743+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.4674 | 38.432 | 36.849 | +0.34% | +0.14% | 1.09x | 3.4 | 2026-12-20T07:47:19.434743+00:00 | Not calibrated | WEAK 44/100 | HIGH 67/100 | Watch | WATCH |
| 8 | EIGEN/USD | 0.0873 | 28.668 | 38.094 | +3.31% | -0.23% | 0.17x | 34.5 | 2026-12-20T07:47:19.434743+00:00 | Not calibrated | WEAK 9/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 62.989 | 29.397 | +0.09% | 0.56x |
| 2 | ALGO/USD | 60.890 | 0.10823 | +1.74% | 1.35x |
| 3 | USELESS/USD | 55.144 | 0.11811 | +1.18% | 9.05x |
| 4 | PONS/USD | 41.793 | 0.1575 | -0.31% | 1.81x |
| 5 | PIEVERSE/USD | 40.934 | 3.675 | +3.15% | 0.45x |
| 6 | PROS/USD | 39.543 | 0.6085 | +0.77% | 2.01x |
| 7 | EIGEN/USD | 38.094 | 0.0873 | -0.23% | 0.17x |
| 8 | PEARL/USD | 36.849 | 1.4674 | +0.14% | 1.09x |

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

- Persisted scans: 4762; predictions: 46823; observations: 2877434.
- Matured sampled outcomes across 1/6/24/48h: 138331; gap abstentions: 45479. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50597524367 · **Generation:** 4762 · **Legacy run:** 50597524367
**Main quote time:** 2026-12-20T07:47:25.956166+00:00 · **Legacy report time:** 2026-12-20T07:48:08.505779+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.11811 | 76.02 | +1.18% | 9.05x | STRONG 98/100 | HIGH 66/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10823 | 73.13 | +1.74% | 1.35x | STRONG 92/100 | HIGH 55/100 | Watch |
| 3 | VVV/USD | 29.397 | 59.02 | +0.09% | 0.56x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 4 | PROS/USD ⭐ | 0.6085 | 53.55 | +0.77% | 2.01x | STRONG 92/100 | HIGH 60/100 | Consider small entry |
| 5 | PIEVERSE/USD | 3.675 | 51.12 | +3.15% | 0.45x | MODERATE 51/100 | EXTREME 91/100 | Do nothing |
| 6 | PONS/USD | 0.1575 | 48.32 | -0.31% | 1.81x | WEAK 39/100 | VERY_HIGH 79/100 | Watch |
| 7 | PEARL/USD ⭐ | 1.4674 | 38.43 | +0.14% | 1.09x | MODERATE 54/100 | HIGH 67/100 | Watch |
| 8 | EIGEN/USD | 0.0873 | 28.67 | -0.23% | 0.17x | WEAK 9/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.11776 | 83.19 | +1.18% | 9.05x | 4318 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10814 | 76.90 | +1.74% | 1.35x | 5690 | STRONG 88/100 | HIGH 61/100 | Watch |
| 3 | PROS/USD ⭐ | 0.6076 | 43.82 | +0.77% | 2.01x | 4051 | STRONG 77/100 | VERY_HIGH 72/100 | Watch |
| 4 | PEARL/USD ⭐ | 1.4688 | 42.58 | +0.14% | 1.09x | 7890 | MODERATE 56/100 | HIGH 67/100 | Watch |

**Same-run overlap:** USELESS/USD, ALGO/USD, PROS/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
