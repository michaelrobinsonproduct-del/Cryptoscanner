# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T22:15:42.115014+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51675810057
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 88386696f247bb0f2a9ce44620dc821c74e1e3c6 (atomic ledger/results publication)
**Ledger generation:** 5316 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 777.23 | 112.939 | 95.490 | +9.20% | +1.53% | 1.98x | 9.0 | 2026-12-24T22:15:33.401853+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.003063 | 96.193 | 79.380 | +9.71% | +0.36% | 5.32x | 16.3 | 2026-12-24T22:15:33.401853+00:00 | Not calibrated | STRONG 98/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | XRP/USD | 0.80126 | 88.373 | 79.339 | +3.49% | +0.36% | 1.72x | 0.1 | 2026-12-24T22:15:33.401853+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XBT/USD | 48767.8 | 87.576 | 80.673 | +3.75% | +0.47% | 1.46x | 1.2 | 2026-12-24T22:15:33.401853+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ETH/USD | 1555.34 | 86.023 | 68.397 | +2.02% | +0.53% | 2.91x | 1.5 | 2026-12-24T22:15:33.401853+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ALGO/USD | 0.11232 | 85.885 | 69.993 | +3.20% | +0.18% | 20.00x | 8.0 | 2026-12-24T22:15:33.401853+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1293 | 85.529 | 69.367 | +2.62% | +0.23% | 19.31x | 7.7 | 2026-12-24T22:15:33.401853+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | SOL/USD | 60.69 | 76.228 | 72.279 | +2.59% | +0.53% | 1.13x | 1.6 | 2026-12-24T22:15:33.401853+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 9 | HYPE/USD | 69.71 | 67.410 | 70.516 | +2.32% | +0.26% | 0.56x | 1.4 | 2026-12-24T22:15:33.401853+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0499536 | 67.034 | 56.853 | +0.43% | +0.53% | 1.75x | 2.4 | 2026-12-24T22:15:33.401853+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 11 | WLFI/USD | 0.00696 | 64.962 | 69.337 | +6.75% | -0.29% | 0.71x | 14.4 | 2026-12-24T22:15:33.401853+00:00 | Not calibrated | WEAK 32/100 | EXTREME 94/100 | Do nothing | WATCH |
| 12 | CC/USD | 0.08116 | 63.591 | 53.805 | +2.73% | -0.05% | 2.00x | 1.2 | 2026-12-24T22:15:33.401853+00:00 | Not calibrated | MODERATE 62/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 95.490 | 777.23 | +1.53% | 1.98x |
| 2 | XBT/USD | 80.673 | 48767.8 | +0.47% | 1.46x |
| 3 | PUMP/USD | 79.380 | 0.003063 | +0.36% | 5.32x |
| 4 | XRP/USD | 79.339 | 0.80126 | +0.36% | 1.72x |
| 5 | SOL/USD | 72.279 | 60.69 | +0.53% | 1.13x |
| 6 | HYPE/USD | 70.516 | 69.71 | +0.26% | 0.56x |
| 7 | ALGO/USD | 69.993 | 0.11232 | +0.18% | 20.00x |
| 8 | ENA/USD | 69.367 | 0.1293 | +0.23% | 19.31x |
| 9 | WLFI/USD | 69.337 | 0.00696 | -0.29% | 0.71x |
| 10 | ETH/USD | 68.397 | 1555.34 | +0.53% | 2.91x |
| 11 | XDG/USD | 56.853 | 0.0499536 | +0.53% | 1.75x |
| 12 | CC/USD | 53.805 | 0.08116 | -0.05% | 2.00x |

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

- Persisted scans: 5316; predictions: 51534; observations: 3210360.
- Matured sampled outcomes across 1/6/24/48h: 152890; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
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

**Writer:** 51675810057 · **Generation:** 5316 · **Legacy run:** 51675810057
**Main quote time:** 2026-12-24T22:15:42.115014+00:00 · **Legacy report time:** 2026-12-24T22:16:08.402838+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 777.23 | 112.94 | +1.53% | 1.98x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.003063 | 96.19 | +0.36% | 5.32x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.80126 | 88.37 | +0.36% | 1.72x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 48767.8 | 87.58 | +0.47% | 1.46x | STRONG 99/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD ⭐ | 1555.34 | 86.02 | +0.53% | 2.91x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ALGO/USD ⭐ | 0.11232 | 85.88 | +0.18% | 20.00x | STRONG 98/100 | HIGH 55/100 | Watch |
| 7 | ENA/USD | 0.1293 | 85.53 | +0.23% | 19.31x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 8 | SOL/USD ⭐ | 60.69 | 76.23 | +0.53% | 1.13x | STRONG 83/100 | HIGH 62/100 | Watch |
| 9 | HYPE/USD | 69.71 | 67.41 | +0.26% | 0.56x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 10 | XDG/USD | 0.0499536 | 67.03 | +0.53% | 1.75x | STRONG 79/100 | HIGH 55/100 | Watch |
| 11 | WLFI/USD | 0.00696 | 64.96 | -0.29% | 0.71x | WEAK 32/100 | EXTREME 94/100 | Do nothing |
| 12 | CC/USD | 0.08116 | 63.59 | -0.05% | 2.00x | MODERATE 62/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48755 | 99.88 | +0.47% | 1.46x | 160184 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD ⭐ | 0.8019 | 93.81 | +0.36% | 1.72x | 48460 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD ⭐ | 777.16 | 93.51 | +1.53% | 1.98x | 47391 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PUMP/USD ⭐ | 0.003062 | 86.62 | +0.36% | 5.32x | 6559 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ALGO/USD ⭐ | 0.11232 | 81.88 | +0.18% | 20.00x | 5844 | STRONG 96/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD ⭐ | 1555.09 | 80.25 | +0.53% | 2.91x | 54021 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | HBAR/USD | 0.04729 | 79.64 | +0.55% | 1.42x | 4197 | STRONG 85/100 | HIGH 60/100 | Watch |
| 8 | SOL/USD ⭐ | 60.7 | 78.76 | +0.53% | 1.13x | 32999 | STRONG 84/100 | HIGH 62/100 | Watch |
| 9 | XLM/USD | 0.117877 | 77.36 | +0.31% | 1.08x | 8630 | STRONG 74/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, PUMP/USD, XRP/USD, XBT/USD, ETH/USD, ALGO/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
