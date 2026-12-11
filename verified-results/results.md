# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T19:00:54.042056+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48852446082
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e7e4099663e0397cbe6b529941d4a91c015390be (atomic ledger/results publication)
**Ledger generation:** 3822 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10098 | 78.667 | 83.572 | +4.58% | -0.16% | 0.59x | 6.9 | 2026-12-11T19:00:47.044459+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | SENT/USD | 0.025737 | 70.293 | 72.198 | +10.89% | -0.61% | 1.11x | 7.8 | 2026-12-11T19:00:47.044459+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 3 | XLM/USD | 0.121705 | 68.323 | 74.641 | +3.76% | -0.49% | 0.62x | 4.4 | 2026-12-11T19:00:47.044459+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5803 | 59.535 | 65.676 | +1.77% | -0.03% | 0.40x | 3.4 | 2026-12-11T19:00:47.044459+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | LINK/USD | 7.22 | 58.092 | 56.062 | +0.65% | -0.04% | 1.22x | 7.0 | 2026-12-11T19:00:47.044459+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 6 | APE/USD | 0.05414 | 57.259 | 63.473 | +6.22% | -0.22% | 0.49x | 22.3 | 2026-12-11T19:00:47.044459+00:00 | Not calibrated | WEAK 24/100 | EXTREME 100/100 | Do nothing | WATCH |
| 7 | AUD/USD | 0.65224 | 56.965 | 41.896 | +0.50% | +0.01% | 178.69x | 2.5 | 2026-12-11T19:00:47.044459+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 8 | BCH/USD | 188.12 | 56.948 | 58.587 | +3.52% | -0.22% | 0.94x | 5.3 | 2026-12-11T19:00:47.044459+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 9 | PEARL/USD | 1.501 | 56.303 | 50.076 | +2.39% | +0.50% | 1.37x | 3.3 | 2026-12-11T19:00:47.044459+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 10 | TAO/USD | 146.3102 | 49.456 | 57.301 | +1.14% | -0.16% | 0.30x | 7.8 | 2026-12-11T19:00:47.044459+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XDG/USD | 0.0472351 | 49.338 | 55.593 | +0.72% | +0.01% | 0.37x | 0.1 | 2026-12-11T19:00:47.044459+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5471 | 42.719 | 52.021 | +2.63% | -0.58% | 0.36x | 1.8 | 2026-12-11T19:00:47.044459+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 83.572 | 0.10098 | -0.16% | 0.59x |
| 2 | XLM/USD | 74.641 | 0.121705 | -0.49% | 0.62x |
| 3 | SENT/USD | 72.198 | 0.025737 | -0.61% | 1.11x |
| 4 | SUI/USD | 65.676 | 0.5803 | -0.03% | 0.40x |
| 5 | APE/USD | 63.473 | 0.05414 | -0.22% | 0.49x |
| 6 | BCH/USD | 58.587 | 188.12 | -0.22% | 0.94x |
| 7 | TAO/USD | 57.301 | 146.3102 | -0.16% | 0.30x |
| 8 | LINK/USD | 56.062 | 7.22 | -0.04% | 1.22x |
| 9 | XDG/USD | 55.593 | 0.0472351 | +0.01% | 0.37x |
| 10 | DOT/USD | 52.021 | 0.5471 | -0.58% | 0.36x |
| 11 | PEARL/USD | 50.076 | 1.501 | +0.50% | 1.37x |
| 12 | AUD/USD | 41.896 | 0.65224 | +0.01% | 178.69x |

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

- Persisted scans: 3822; predictions: 36115; observations: 2313332.
- Matured sampled outcomes across 1/6/24/48h: 103626; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 722 (sampled only; not a success-rate estimate).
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

**Writer:** 48852446082 · **Generation:** 3822 · **Legacy run:** 48852446082
**Main quote time:** 2026-12-11T19:00:54.042056+00:00 · **Legacy report time:** 2026-12-11T19:01:45.153309+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10098 | 78.67 | -0.16% | 0.59x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 2 | SENT/USD | 0.025737 | 70.29 | -0.61% | 1.11x | MODERATE 45/100 | VERY_HIGH 80/100 | Watch |
| 3 | XLM/USD | 0.121705 | 68.32 | -0.49% | 0.62x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 4 | SUI/USD | 0.5803 | 59.54 | -0.03% | 0.40x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 5 | LINK/USD | 7.22 | 58.09 | -0.04% | 1.22x | WEAK 39/100 | HIGH 68/100 | Watch |
| 6 | APE/USD | 0.05414 | 57.26 | -0.22% | 0.49x | WEAK 24/100 | EXTREME 100/100 | Do nothing |
| 7 | AUD/USD | 0.65224 | 56.97 | +0.01% | 178.69x | STRONG 73/100 | HIGH 55/100 | Watch |
| 8 | BCH/USD | 188.12 | 56.95 | -0.22% | 0.94x | WEAK 33/100 | VERY_HIGH 73/100 | Do nothing |
| 9 | PEARL/USD | 1.501 | 56.30 | +0.50% | 1.37x | STRONG 73/100 | HIGH 60/100 | Watch |
| 10 | TAO/USD | 146.3102 | 49.46 | -0.16% | 0.30x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XDG/USD | 0.0472351 | 49.34 | +0.01% | 0.37x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 12 | DOT/USD | 0.5471 | 42.72 | -0.58% | 0.36x | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing |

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
