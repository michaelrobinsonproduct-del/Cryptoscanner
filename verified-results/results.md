# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T02:44:18.407267+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49703425071
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4c6f1f1d2a7fb74f930438d69a50b0408cda844a (atomic ledger/results publication)
**Ledger generation:** 4326 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 42.61 | 115.100 | 88.300 | +4.92% | +2.83% | 2.27x | 2.3 | 2026-12-16T02:44:11.916542+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PONS/USD | 0.1445 | 88.353 | 64.562 | +5.24% | +1.76% | 3.26x | 6.9 | 2026-12-16T02:44:11.916542+00:00 | Not calibrated | STRONG 99/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | TAO/USD | 147.6993 | 79.672 | 68.882 | +2.28% | +0.85% | 1.65x | 4.1 | 2026-12-16T02:44:11.916542+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XRP/USD | 0.7448 | 76.136 | 59.093 | +0.59% | +0.41% | 3.11x | 0.1 | 2026-12-16T02:44:11.916542+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ALGO/USD | 0.09975 | 76.082 | 58.308 | +0.54% | +0.55% | 11.37x | 1.0 | 2026-12-16T02:44:11.916542+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ZEC/USD | 629.64 | 73.475 | 66.243 | +2.05% | +0.45% | 1.50x | 6.2 | 2026-12-16T02:44:11.916542+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | DOT/USD | 0.549 | 73.356 | 55.222 | +2.89% | +0.63% | 3.33x | 1.8 | 2026-12-16T02:44:11.916542+00:00 | Not calibrated | STRONG 92/100 | HIGH 60/100 | Consider small entry | WATCH |
| 8 | SOL/USD | 55.59 | 72.619 | 63.033 | +1.40% | +0.45% | 1.73x | 3.6 | 2026-12-16T02:44:11.916542+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | LINK/USD | 7.03261 | 70.240 | 62.233 | +1.59% | +0.45% | 1.57x | 5.1 | 2026-12-16T02:44:11.916542+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | ETH/USD | 1397.39 | 65.008 | 64.217 | +1.32% | +0.37% | 0.90x | 0.1 | 2026-12-16T02:44:11.916542+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XBT/USD | 44826.7 | 63.127 | 64.293 | +1.33% | +0.23% | 0.77x | 0.0 | 2026-12-16T02:44:11.916542+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0446879 | 59.719 | 54.078 | +1.37% | +0.47% | 1.33x | 0.2 | 2026-12-16T02:44:11.916542+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 88.300 | 42.61 | +2.83% | 2.27x |
| 2 | TAO/USD | 68.882 | 147.6993 | +0.85% | 1.65x |
| 3 | ZEC/USD | 66.243 | 629.64 | +0.45% | 1.50x |
| 4 | PONS/USD | 64.562 | 0.1445 | +1.76% | 3.26x |
| 5 | XBT/USD | 64.293 | 44826.7 | +0.23% | 0.77x |
| 6 | ETH/USD | 64.217 | 1397.39 | +0.37% | 0.90x |
| 7 | SOL/USD | 63.033 | 55.59 | +0.45% | 1.73x |
| 8 | LINK/USD | 62.233 | 7.03261 | +0.45% | 1.57x |
| 9 | XRP/USD | 59.093 | 0.7448 | +0.41% | 3.11x |
| 10 | ALGO/USD | 58.308 | 0.09975 | +0.55% | 11.37x |
| 11 | DOT/USD | 55.222 | 0.549 | +0.63% | 3.33x |
| 12 | XDG/USD | 54.078 | 0.0446879 | +0.47% | 1.33x |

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

- Persisted scans: 4326; predictions: 41806; observations: 2615723.
- Matured sampled outcomes across 1/6/24/48h: 123323; gap abstentions: 38881. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49703425071 · **Generation:** 4326 · **Legacy run:** 49703425071
**Main quote time:** 2026-12-16T02:44:18.407267+00:00 · **Legacy report time:** 2026-12-16T02:44:52.788500+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 42.61 | 115.10 | +2.83% | 2.27x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PONS/USD | 0.1445 | 88.35 | +1.76% | 3.26x | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 3 | TAO/USD ⭐ | 147.6993 | 79.67 | +0.85% | 1.65x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD | 0.7448 | 76.14 | +0.41% | 3.11x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 5 | ALGO/USD | 0.09975 | 76.08 | +0.55% | 11.37x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 6 | ZEC/USD ⭐ | 629.64 | 73.47 | +0.45% | 1.50x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 7 | DOT/USD | 0.549 | 73.36 | +0.63% | 3.33x | STRONG 92/100 | HIGH 60/100 | Consider small entry |
| 8 | SOL/USD ⭐ | 55.59 | 72.62 | +0.45% | 1.73x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 9 | LINK/USD | 7.03261 | 70.24 | +0.45% | 1.57x | STRONG 80/100 | HIGH 55/100 | Consider small entry |
| 10 | ETH/USD | 1397.39 | 65.01 | +0.37% | 0.90x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 11 | XBT/USD | 44826.7 | 63.13 | +0.23% | 0.77x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 12 | XDG/USD | 0.0446879 | 59.72 | +0.47% | 1.33x | STRONG 75/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 42.41 | 100.00 | +2.83% | 2.27x | 18680 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | INJ/USD | 4.81 | 76.50 | +0.38% | 9.39x | 4335 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD ⭐ | 629.64 | 73.24 | +0.45% | 1.50x | 36119 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 55.53 | 68.23 | +0.45% | 1.73x | 31640 | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 5 | TAO/USD ⭐ | 147.5134 | 67.95 | +0.85% | 1.65x | 7727 | STRONG 89/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** LTC/USD, TAO/USD, ZEC/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
