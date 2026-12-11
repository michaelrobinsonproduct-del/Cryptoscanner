# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T12:56:37.394672+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48786002797
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b880d16d52ec7b75c907c6b343c56a1259e55a95 (atomic ledger/results publication)
**Ledger generation:** 3794 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.107071 | 103.002 | 83.521 | +6.74% | +0.90% | 2.87x | 2.0 | 2026-12-11T12:56:28.972952+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | GRASS/USD | 0.3199 | 91.842 | 67.438 | +5.26% | +1.88% | 2.50x | 18.8 | 2026-12-11T12:56:28.972952+00:00 | Not calibrated | STRONG 96/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | LTC/USD | 37.12 | 77.740 | 74.830 | +3.03% | +0.95% | 0.82x | 2.7 | 2026-12-11T12:56:28.972952+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 4 | SENT/USD | 0.024444 | 68.170 | 64.994 | +5.32% | +1.08% | 0.78x | 6.1 | 2026-12-11T12:56:28.972952+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | XLM/USD | 0.120315 | 65.407 | 67.994 | +2.58% | -0.04% | 0.76x | 3.2 | 2026-12-11T12:56:28.972952+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 6 | PIEVERSE/USD | 4.6799 | 64.141 | 72.835 | +6.81% | +0.08% | 0.09x | 10.3 | 2026-12-11T12:56:28.972952+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | BILL/USD | 0.003921 | 62.523 | 70.932 | +6.55% | -0.93% | 0.63x | 10.2 | 2026-12-11T12:56:28.972952+00:00 | Not calibrated | WEAK 31/100 | EXTREME 94/100 | Do nothing | WATCH |
| 8 | ALGO/USD | 0.09833 | 62.043 | 63.251 | +1.83% | +1.11% | 0.33x | 9.2 | 2026-12-11T12:56:28.972952+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PAXG/USD | 3696.08 | 61.394 | 47.570 | +1.30% | -0.24% | 6.57x | 0.7 | 2026-12-11T12:56:28.972952+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 10 | AKE/USD | 0.00059159 | 60.490 | 59.501 | +11.09% | +0.82% | 0.69x | 34.8 | 2026-12-11T12:56:28.972952+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.269542 | 58.868 | 43.651 | +0.47% | +0.04% | 9.22x | 1.2 | 2026-12-11T12:56:28.972952+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 12 | GBP/USD | 1.29605 | 58.140 | 57.823 | +0.44% | +0.06% | 1.00x | 0.5 | 2026-12-11T12:56:28.972952+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 83.521 | 0.107071 | +0.90% | 2.87x |
| 2 | LTC/USD | 74.830 | 37.12 | +0.95% | 0.82x |
| 3 | PIEVERSE/USD | 72.835 | 4.6799 | +0.08% | 0.09x |
| 4 | BILL/USD | 70.932 | 0.003921 | -0.93% | 0.63x |
| 5 | XLM/USD | 67.994 | 0.120315 | -0.04% | 0.76x |
| 6 | GRASS/USD | 67.438 | 0.3199 | +1.88% | 2.50x |
| 7 | SENT/USD | 64.994 | 0.024444 | +1.08% | 0.78x |
| 8 | ALGO/USD | 63.251 | 0.09833 | +1.11% | 0.33x |
| 9 | AKE/USD | 59.501 | 0.00059159 | +0.82% | 0.69x |
| 10 | GBP/USD | 57.823 | 1.29605 | +0.06% | 1.00x |
| 11 | PAXG/USD | 47.570 | 3696.08 | -0.24% | 6.57x |
| 12 | TRX/USD | 43.651 | 0.269542 | +0.04% | 9.22x |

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

- Persisted scans: 3794; predictions: 35779; observations: 2296567.
- Matured sampled outcomes across 1/6/24/48h: 102278; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 703 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48786002797 · **Generation:** 3794 · **Legacy run:** 48786002797
**Main quote time:** 2026-12-11T12:56:37.394672+00:00 · **Legacy report time:** 2026-12-11T12:57:23.364006+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.107071 | 103.00 | +0.90% | 2.87x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | GRASS/USD ⭐ | 0.3199 | 91.84 | +1.88% | 2.50x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | LTC/USD | 37.12 | 77.74 | +0.95% | 0.82x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 4 | SENT/USD | 0.024444 | 68.17 | +1.08% | 0.78x | MODERATE 64/100 | VERY_HIGH 74/100 | Watch |
| 5 | XLM/USD | 0.120315 | 65.41 | -0.04% | 0.76x | WEAK 38/100 | HIGH 68/100 | Watch |
| 6 | PIEVERSE/USD | 4.6799 | 64.14 | +0.08% | 0.09x | MODERATE 47/100 | VERY_HIGH 81/100 | Watch |
| 7 | BILL/USD | 0.003921 | 62.52 | -0.93% | 0.63x | WEAK 31/100 | EXTREME 94/100 | Do nothing |
| 8 | ALGO/USD | 0.09833 | 62.04 | +1.11% | 0.33x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 9 | PAXG/USD | 3696.08 | 61.39 | -0.24% | 6.57x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 10 | AKE/USD | 0.00059159 | 60.49 | +0.82% | 0.69x | MODERATE 50/100 | EXTREME 87/100 | Do nothing |
| 11 | TRX/USD | 0.269542 | 58.87 | +0.04% | 9.22x | STRONG 74/100 | HIGH 55/100 | Watch |
| 12 | GBP/USD | 1.29605 | 58.14 | +0.06% | 1.00x | MODERATE 49/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3206 | 87.64 | +1.88% | 2.50x | 3123 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | CAP/USD ⭐ | 0.107345 | 85.87 | +0.90% | 2.87x | 8296 | STRONG 98/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** CAP/USD, GRASS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
