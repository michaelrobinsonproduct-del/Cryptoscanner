# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T14:14:38.793607+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52537999059
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b6be781a7d04c9f6b228000a72954b7fec6a4f40 (atomic ledger/results publication)
**Ledger generation:** 5812 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09363 | 89.542 | 85.947 | +5.80% | +0.21% | 1.25x | 1.1 | 2026-12-29T14:14:30.242148+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 2 | VVV/USD | 38.438 | 84.442 | 83.019 | +4.69% | -0.71% | 1.50x | 9.6 | 2026-12-29T14:14:30.242148+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PENGU/USD | 0.0034 | 79.414 | 79.592 | +7.22% | +0.72% | 0.62x | 2.9 | 2026-12-29T14:14:30.242148+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 4 | STRK/USD | 0.05702 | 67.917 | 65.486 | +4.62% | -1.59% | 2.04x | 15.8 | 2026-12-29T14:14:30.242148+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 5 | ZEC/USD | 826.17 | 67.587 | 60.893 | +1.12% | +0.15% | 1.59x | 3.9 | 2026-12-29T14:14:30.242148+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.2246 | 67.574 | 58.364 | +0.83% | -0.04% | 1.94x | 4.9 | 2026-12-29T14:14:30.242148+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.10781 | 63.905 | 50.754 | +1.13% | -0.37% | 4.92x | 5.6 | 2026-12-29T14:14:30.242148+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 8 | CAP/USD | 0.102893 | 57.463 | 53.813 | +3.11% | +0.98% | 0.88x | 6.1 | 2026-12-29T14:14:30.242148+00:00 | Not calibrated | MODERATE 59/100 | HIGH 67/100 | Watch | WATCH |
| 9 | XMR/USD | 395.49 | 50.906 | 46.697 | +0.58% | +0.27% | 1.29x | 6.1 | 2026-12-29T14:14:30.242148+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |
| 10 | TRX/USD | 0.286259 | 38.821 | 41.698 | +0.69% | +0.03% | 0.70x | 1.2 | 2026-12-29T14:14:30.242148+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | AKT/USD | 0.35 | 38.578 | 25.456 | +0.43% | -0.26% | 2.44x | 17.1 | 2026-12-29T14:14:30.242148+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 85.947 | 0.09363 | +0.21% | 1.25x |
| 2 | VVV/USD | 83.019 | 38.438 | -0.71% | 1.50x |
| 3 | PENGU/USD | 79.592 | 0.0034 | +0.72% | 0.62x |
| 4 | STRK/USD | 65.486 | 0.05702 | -1.59% | 2.04x |
| 5 | ZEC/USD | 60.893 | 826.17 | +0.15% | 1.59x |
| 6 | NEAR/USD | 58.364 | 2.2246 | -0.04% | 1.94x |
| 7 | CAP/USD | 53.813 | 0.102893 | +0.98% | 0.88x |
| 8 | ALGO/USD | 50.754 | 0.10781 | -0.37% | 4.92x |
| 9 | XMR/USD | 46.697 | 395.49 | +0.27% | 1.29x |
| 10 | TRX/USD | 41.698 | 0.286259 | +0.03% | 0.70x |
| 11 | AKT/USD | 25.456 | 0.35 | -0.26% | 2.44x |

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

- Persisted scans: 5812; predictions: 55820; observations: 3509877.
- Matured sampled outcomes across 1/6/24/48h: 169899; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52537999059 · **Generation:** 5812 · **Legacy run:** 52537999059
**Main quote time:** 2026-12-29T14:14:38.793607+00:00 · **Legacy report time:** 2026-12-29T14:15:22.859788+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09363 | 89.54 | +0.21% | 1.25x | STRONG 90/100 | HIGH 55/100 | Watch |
| 2 | VVV/USD ⭐ | 38.438 | 84.44 | -0.71% | 1.50x | STRONG 72/100 | HIGH 61/100 | Watch |
| 3 | PENGU/USD | 0.0034 | 79.41 | +0.72% | 0.62x | STRONG 70/100 | VERY_HIGH 75/100 | Watch |
| 4 | STRK/USD | 0.05702 | 67.92 | -1.59% | 2.04x | MODERATE 59/100 | VERY_HIGH 71/100 | Do nothing |
| 5 | ZEC/USD ⭐ | 826.17 | 67.59 | +0.15% | 1.59x | STRONG 79/100 | HIGH 55/100 | Watch |
| 6 | NEAR/USD | 2.2246 | 67.57 | -0.04% | 1.94x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 7 | ALGO/USD | 0.10781 | 63.91 | -0.37% | 4.92x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 8 | CAP/USD ⭐ | 0.102893 | 57.46 | +0.98% | 0.88x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 9 | XMR/USD | 395.49 | 50.91 | +0.27% | 1.29x | MODERATE 60/100 | HIGH 55/100 | Watch |
| 10 | TRX/USD | 0.286259 | 38.82 | +0.03% | 0.70x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 11 | AKT/USD | 0.35 | 38.58 | -0.26% | 2.44x | WEAK 44/100 | VERY_HIGH 79/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09372 | 92.60 | +0.57% | 1.15x | 13456 | STRONG 91/100 | HIGH 62/100 | Watch |
| 2 | VVV/USD ⭐ | 38.438 | 87.90 | +0.37% | 1.45x | 17679 | STRONG 99/100 | HIGH 55/100 | Watch |
| 3 | CAP/USD ⭐ | 0.102935 | 68.62 | +1.47% | 1.33x | 6340 | STRONG 79/100 | VERY_HIGH 72/100 | Watch |
| 4 | ZEC/USD ⭐ | 825.55 | 64.04 | +0.65% | 3.51x | 23183 | STRONG 97/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** CC/USD, VVV/USD, ZEC/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
