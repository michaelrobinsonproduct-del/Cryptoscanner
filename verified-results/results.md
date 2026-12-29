# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T22:14:28.739894+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52624500394
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 29b14158d08452c344ed7ec4cfa3af3399df2672 (atomic ledger/results publication)
**Ledger generation:** 5858 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 868.81 | 93.059 | 95.793 | +6.34% | +0.15% | 0.65x | 7.1 | 2026-12-29T22:14:19.556746+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.1138 | 86.677 | 96.925 | +6.74% | -0.45% | 0.20x | 6.1 | 2026-12-29T22:14:19.556746+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | PEARL/USD | 1.3989 | 70.811 | 55.381 | +3.01% | +0.09% | 6.25x | 5.7 | 2026-12-29T22:14:19.556746+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | STRK/USD | 0.05741 | 67.580 | 76.089 | +5.34% | -1.49% | 0.90x | 13.9 | 2026-12-29T22:14:19.556746+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 5 | BASED/USD | 0.06082 | 54.404 | 69.733 | +9.13% | -2.21% | 0.57x | 14.8 | 2026-12-29T22:14:19.556746+00:00 | Not calibrated | WEAK 27/100 | EXTREME 91/100 | Do nothing | WATCH |
| 6 | CAP/USD | 0.103593 | 51.004 | 59.181 | +3.81% | -0.22% | 0.29x | 1.0 | 2026-12-29T22:14:19.556746+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 7 | PENGU/USD | 0.003215 | 48.511 | 47.507 | +1.39% | -0.56% | 1.38x | 6.2 | 2026-12-29T22:14:19.556746+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 8 | AKT/USD | 0.3495 | 34.098 | 27.492 | +0.29% | -0.20% | 1.76x | 11.4 | 2026-12-29T22:14:19.556746+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.286225 | 33.502 | 41.605 | +0.68% | +0.02% | 0.18x | 1.2 | 2026-12-29T22:14:19.556746+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 96.925 | 0.1138 | -0.45% | 0.20x |
| 2 | ZEC/USD | 95.793 | 868.81 | +0.15% | 0.65x |
| 3 | STRK/USD | 76.089 | 0.05741 | -1.49% | 0.90x |
| 4 | BASED/USD | 69.733 | 0.06082 | -2.21% | 0.57x |
| 5 | CAP/USD | 59.181 | 0.103593 | -0.22% | 0.29x |
| 6 | PEARL/USD | 55.381 | 1.3989 | +0.09% | 6.25x |
| 7 | PENGU/USD | 47.507 | 0.003215 | -0.56% | 1.38x |
| 8 | TRX/USD | 41.605 | 0.286225 | +0.02% | 0.18x |
| 9 | AKT/USD | 27.492 | 0.3495 | -0.20% | 1.76x |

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

- Persisted scans: 5858; predictions: 56354; observations: 3537691.
- Matured sampled outcomes across 1/6/24/48h: 171618; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1153 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52624500394 · **Generation:** 5858 · **Legacy run:** 52624500394
**Main quote time:** 2026-12-29T22:14:28.739894+00:00 · **Legacy report time:** 2026-12-29T22:15:02.617885+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 868.81 | 93.06 | +0.15% | 0.65x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 2 | ALGO/USD | 0.1138 | 86.68 | -0.45% | 0.20x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 3 | PEARL/USD | 1.3989 | 70.81 | +0.09% | 6.25x | STRONG 80/100 | HIGH 55/100 | Watch |
| 4 | STRK/USD | 0.05741 | 67.58 | -1.49% | 0.90x | WEAK 34/100 | VERY_HIGH 78/100 | Do nothing |
| 5 | BASED/USD | 0.06082 | 54.40 | -2.21% | 0.57x | WEAK 27/100 | EXTREME 91/100 | Do nothing |
| 6 | CAP/USD | 0.103593 | 51.00 | -0.22% | 0.29x | WEAK 31/100 | VERY_HIGH 81/100 | Do nothing |
| 7 | PENGU/USD | 0.003215 | 48.51 | -0.56% | 1.38x | WEAK 44/100 | HIGH 61/100 | Watch |
| 8 | AKT/USD | 0.3495 | 34.10 | -0.20% | 1.76x | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing |
| 9 | TRX/USD | 0.286225 | 33.50 | +0.02% | 0.18x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
