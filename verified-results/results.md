# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T17:20:06.035574+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48834019681
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5c860148d8aaa45c730ae7b9e7b51abc72d4116f (atomic ledger/results publication)
**Ledger generation:** 3814 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 39.36 | 104.081 | 97.459 | +9.24% | +0.72% | 1.30x | 5.1 | 2026-12-11T17:19:59.171011+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | TRUST/USD | 0.08085 | 93.997 | 73.178 | +8.04% | +1.16% | 6.51x | 19.9 | 2026-12-11T17:19:59.171011+00:00 | Not calibrated | STRONG 97/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | XLM/USD | 0.121845 | 90.493 | 74.026 | +3.88% | +0.29% | 2.63x | 3.4 | 2026-12-11T17:19:59.171011+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SENT/USD | 0.025709 | 88.579 | 73.501 | +10.77% | +0.02% | 3.39x | 5.1 | 2026-12-11T17:19:59.171011+00:00 | Not calibrated | STRONG 89/100 | HIGH 67/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 4.6284 | 82.841 | 62.899 | +5.63% | +0.99% | 2.84x | 19.5 | 2026-12-11T17:19:59.171011+00:00 | Not calibrated | STRONG 91/100 | HIGH 66/100 | Consider small entry | WATCH |
| 6 | ALGO/USD | 0.10148 | 80.959 | 86.230 | +5.10% | -0.99% | 0.97x | 8.9 | 2026-12-11T17:19:59.171011+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 7 | PONS/USD | 0.1169 | 60.465 | 67.667 | +10.70% | -0.26% | 0.41x | 17.1 | 2026-12-11T17:19:59.171011+00:00 | Not calibrated | WEAK 30/100 | EXTREME 94/100 | Do nothing | WATCH |
| 8 | SUI/USD | 0.5751 | 59.027 | 60.147 | +0.86% | +0.07% | 0.85x | 1.7 | 2026-12-11T17:19:59.171011+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 9 | UNI/USD | 3.7623 | 58.118 | 42.093 | +0.88% | +0.20% | 3.64x | 0.3 | 2026-12-11T17:19:59.171011+00:00 | Not calibrated | STRONG 84/100 | HIGH 60/100 | Watch | WATCH |
| 10 | QNT/USD | 114.91 | 53.328 | 37.849 | +0.32% | +0.10% | 7.79x | 5.2 | 2026-12-11T17:19:59.171011+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 11 | SHIB/USD | 3.23e-06 | 46.703 | 28.744 | +0.31% | +0.59% | 7.21x | 9.3 | 2026-12-11T17:19:59.171011+00:00 | Not calibrated | STRONG 78/100 | HIGH 67/100 | Watch | WATCH |
| 12 | XAUT/USD | 3693.9 | 46.503 | 41.234 | +1.01% | -0.18% | 1.62x | 0.3 | 2026-12-11T17:19:59.171011+00:00 | Not calibrated | WEAK 43/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 97.459 | 39.36 | +0.72% | 1.30x |
| 2 | ALGO/USD | 86.230 | 0.10148 | -0.99% | 0.97x |
| 3 | XLM/USD | 74.026 | 0.121845 | +0.29% | 2.63x |
| 4 | SENT/USD | 73.501 | 0.025709 | +0.02% | 3.39x |
| 5 | TRUST/USD | 73.178 | 0.08085 | +1.16% | 6.51x |
| 6 | PONS/USD | 67.667 | 0.1169 | -0.26% | 0.41x |
| 7 | PIEVERSE/USD | 62.899 | 4.6284 | +0.99% | 2.84x |
| 8 | SUI/USD | 60.147 | 0.5751 | +0.07% | 0.85x |
| 9 | UNI/USD | 42.093 | 3.7623 | +0.20% | 3.64x |
| 10 | XAUT/USD | 41.234 | 3693.9 | -0.18% | 1.62x |
| 11 | QNT/USD | 37.849 | 114.91 | +0.10% | 7.79x |
| 12 | SHIB/USD | 28.744 | 3.23e-06 | +0.59% | 7.21x |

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

- Persisted scans: 3814; predictions: 36019; observations: 2308534.
- Matured sampled outcomes across 1/6/24/48h: 103242; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 707 (sampled only; not a success-rate estimate).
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

**Writer:** 48834019681 · **Generation:** 3814 · **Legacy run:** 48834019681
**Main quote time:** 2026-12-11T17:20:06.035574+00:00 · **Legacy report time:** 2026-12-11T17:20:41.072298+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 39.36 | 104.08 | +0.72% | 1.30x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | TRUST/USD ⭐ | 0.08085 | 94.00 | +1.16% | 6.51x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | XLM/USD ⭐ | 0.121845 | 90.49 | +0.29% | 2.63x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SENT/USD ⭐ | 0.025709 | 88.58 | +0.02% | 3.39x | STRONG 99/100 | HIGH 67/100 | Watch |
| 5 | PIEVERSE/USD ⭐ | 4.6284 | 82.84 | +0.99% | 2.84x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 6 | ALGO/USD ⭐ | 0.10148 | 80.96 | -0.99% | 0.97x | MODERATE 55/100 | HIGH 68/100 | Watch |
| 7 | PONS/USD | 0.1169 | 60.47 | -0.26% | 0.41x | WEAK 30/100 | EXTREME 94/100 | Do nothing |
| 8 | SUI/USD | 0.5751 | 59.03 | +0.07% | 0.85x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 9 | UNI/USD | 3.7623 | 58.12 | +0.20% | 3.64x | STRONG 84/100 | HIGH 60/100 | Watch |
| 10 | QNT/USD | 114.91 | 53.33 | +0.10% | 7.79x | STRONG 72/100 | HIGH 55/100 | Watch |
| 11 | SHIB/USD | 3.23e-06 | 46.70 | +0.59% | 7.21x | STRONG 78/100 | HIGH 67/100 | Watch |
| 12 | XAUT/USD | 3693.9 | 46.50 | -0.18% | 1.62x | WEAK 43/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 39.32 | 100.00 | +1.52% | 1.53x | 17669 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10151 | 93.38 | +0.13% | 3.59x | 18201 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | TRUST/USD ⭐ | 0.08085 | 85.62 | +0.91% | 3.50x | 5788 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | XLM/USD ⭐ | 0.122009 | 85.59 | +0.16% | 1.84x | 9183 | STRONG 88/100 | HIGH 55/100 | Watch |
| 5 | SENT/USD ⭐ | 0.025789 | 79.50 | +0.29% | 3.68x | 5001 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 6 | PIEVERSE/USD ⭐ | 4.6164 | 73.84 | +0.99% | 2.84x | 1631 | STRONG 92/100 | VERY_HIGH 72/100 | Watch |
| 7 | DOT/USD | 0.5518 | 70.53 | +0.64% | 1.37x | 13104 | STRONG 80/100 | HIGH 60/100 | Watch |

**Same-run overlap:** LTC/USD, TRUST/USD, XLM/USD, SENT/USD, PIEVERSE/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
