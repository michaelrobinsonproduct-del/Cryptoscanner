# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T15:33:40.635614+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46915224444
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 6425a59575ca62bca41a26aae0a1809f17042297 (atomic ledger/results publication)
**Ledger generation:** 2745 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEUS/USD | 0.00551 | 113.686 | 73.686 | +9.33% | +5.38% | 4.26x | 18.2 | 2026-12-02T15:33:31.745765+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | QNT/USD | 147.67 | 71.025 | 57.177 | +2.98% | -0.23% | 3.48x | 5.4 | 2026-12-02T15:33:31.745765+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | BILL/USD | 0.004467 | 61.139 | 59.692 | +4.76% | -0.31% | 1.30x | 9.0 | 2026-12-02T15:33:31.745765+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | SENT/USD | 0.027049 | 57.436 | 66.928 | +5.47% | -0.79% | 0.45x | 5.9 | 2026-12-02T15:33:31.745765+00:00 | Not calibrated | WEAK 34/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | XAUT/USD | 3631.2 | 52.356 | 41.317 | +1.17% | -0.32% | 2.26x | 0.3 | 2026-12-02T15:33:31.745765+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 6 | CC/USD | 0.07739 | 50.730 | 55.233 | +3.17% | -0.15% | 0.63x | 5.2 | 2026-12-02T15:33:31.745765+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 7 | TRX/USD | 0.291875 | 44.532 | 47.812 | +1.25% | -0.02% | 0.68x | 0.4 | 2026-12-02T15:33:31.745765+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | PNUT/USD | 0.02887 | 43.884 | 49.271 | +4.37% | -0.93% | 0.92x | 24.3 | 2026-12-02T15:33:31.745765+00:00 | Not calibrated | WEAK 17/100 | EXTREME 92/100 | Do nothing | WATCH |
| 9 | UNI/USD | 4.8319 | 41.715 | 36.956 | +0.42% | -0.21% | 1.58x | 4.8 | 2026-12-02T15:33:31.745765+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 10 | FIL/USD | 0.5312 | 40.135 | 48.536 | +2.91% | -0.26% | 0.29x | 7.5 | 2026-12-02T15:33:31.745765+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | PENGU/USD | 0.004445 | 38.599 | 32.652 | +0.50% | -0.38% | 1.79x | 4.5 | 2026-12-02T15:33:31.745765+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | ICP/USD | 1.963 | 31.453 | 38.495 | +1.08% | -0.10% | 0.35x | 10.2 | 2026-12-02T15:33:31.745765+00:00 | Not calibrated | WEAK 16/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEUS/USD | 73.686 | 0.00551 | +5.38% | 4.26x |
| 2 | SENT/USD | 66.928 | 0.027049 | -0.79% | 0.45x |
| 3 | BILL/USD | 59.692 | 0.004467 | -0.31% | 1.30x |
| 4 | QNT/USD | 57.177 | 147.67 | -0.23% | 3.48x |
| 5 | CC/USD | 55.233 | 0.07739 | -0.15% | 0.63x |
| 6 | PNUT/USD | 49.271 | 0.02887 | -0.93% | 0.92x |
| 7 | FIL/USD | 48.536 | 0.5312 | -0.26% | 0.29x |
| 8 | TRX/USD | 47.812 | 0.291875 | -0.02% | 0.68x |
| 9 | XAUT/USD | 41.317 | 3631.2 | -0.32% | 2.26x |
| 10 | ICP/USD | 38.495 | 1.963 | -0.10% | 0.35x |
| 11 | UNI/USD | 36.956 | 4.8319 | -0.21% | 1.58x |
| 12 | PENGU/USD | 32.652 | 0.004445 | -0.38% | 1.79x |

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

- Persisted scans: 2745; predictions: 25006; observations: 1664531.
- Matured sampled outcomes across 1/6/24/48h: 68722; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 327 (sampled only; not a success-rate estimate).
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

**Writer:** 46915224444 · **Generation:** 2745 · **Legacy run:** 46915224444
**Main quote time:** 2026-12-02T15:33:40.635614+00:00 · **Legacy report time:** 2026-12-02T15:34:51.420560+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEUS/USD | 0.00551 | 113.69 | +5.38% | 4.26x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | QNT/USD | 147.67 | 71.03 | -0.23% | 3.48x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | BILL/USD | 0.004467 | 61.14 | -0.31% | 1.30x | MODERATE 51/100 | VERY_HIGH 73/100 | Watch |
| 4 | SENT/USD | 0.027049 | 57.44 | -0.79% | 0.45x | WEAK 34/100 | EXTREME 88/100 | Do nothing |
| 5 | XAUT/USD | 3631.2 | 52.36 | -0.32% | 2.26x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 6 | CC/USD | 0.07739 | 50.73 | -0.15% | 0.63x | WEAK 30/100 | VERY_HIGH 81/100 | Do nothing |
| 7 | TRX/USD | 0.291875 | 44.53 | -0.02% | 0.68x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | PNUT/USD | 0.02887 | 43.88 | -0.93% | 0.92x | WEAK 17/100 | EXTREME 92/100 | Do nothing |
| 9 | UNI/USD | 4.8319 | 41.71 | -0.21% | 1.58x | WEAK 41/100 | HIGH 66/100 | Watch |
| 10 | FIL/USD | 0.5312 | 40.13 | -0.26% | 0.29x | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | PENGU/USD | 0.004445 | 38.60 | -0.38% | 1.79x | WEAK 39/100 | VERY_HIGH 73/100 | Watch |
| 12 | ICP/USD | 1.963 | 31.45 | -0.10% | 0.35x | WEAK 16/100 | EXTREME 87/100 | Do nothing |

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
