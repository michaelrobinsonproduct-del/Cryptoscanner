# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T06:38:32.519562+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50454758407
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bc78f913dc0ce02ca695c03492bc4ca8f06c6c4c (atomic ledger/results publication)
**Ledger generation:** 4656 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03921 | 91.782 | 93.133 | +9.28% | -1.37% | 1.55x | 7.7 | 2026-12-19T06:38:24.651832+00:00 | Not calibrated | MODERATE 66/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | PEPE/USD | 4.18e-06 | 85.287 | 89.703 | +5.58% | +0.60% | 0.26x | 2.4 | 2026-12-19T06:38:24.651832+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XRP/USD | 0.79202 | 83.403 | 74.782 | +2.85% | -0.11% | 1.92x | 0.4 | 2026-12-19T06:38:24.651832+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TAO/USD | 172.4954 | 80.853 | 89.438 | +5.04% | -0.25% | 0.27x | 1.6 | 2026-12-19T06:38:24.651832+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | SOL/USD | 60.14 | 80.260 | 83.896 | +4.25% | -0.12% | 0.69x | 1.7 | 2026-12-19T06:38:24.651832+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XBT/USD | 46964.5 | 80.161 | 74.356 | +2.77% | +0.00% | 1.58x | 0.0 | 2026-12-19T06:38:24.651832+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1565.8 | 76.023 | 78.631 | +3.38% | -0.02% | 0.75x | 0.1 | 2026-12-19T06:38:24.651832+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.4339 | 72.557 | 78.554 | +3.39% | -0.15% | 0.47x | 0.4 | 2026-12-19T06:38:24.651832+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | LTC/USD | 43.21 | 72.298 | 76.641 | +3.42% | +0.42% | 0.36x | 4.6 | 2026-12-19T06:38:24.651832+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0499232 | 71.984 | 75.873 | +4.25% | +0.18% | 0.52x | 0.9 | 2026-12-19T06:38:24.651832+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SUI/USD | 0.6106 | 68.587 | 77.069 | +3.39% | -0.26% | 0.28x | 3.3 | 2026-12-19T06:38:24.651832+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XLM/USD | 0.120746 | 68.046 | 70.449 | +2.29% | -0.47% | 0.99x | 1.2 | 2026-12-19T06:38:24.651832+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 93.133 | 0.03921 | -1.37% | 1.55x |
| 2 | PEPE/USD | 89.703 | 4.18e-06 | +0.60% | 0.26x |
| 3 | TAO/USD | 89.438 | 172.4954 | -0.25% | 0.27x |
| 4 | SOL/USD | 83.896 | 60.14 | -0.12% | 0.69x |
| 5 | ETH/USD | 78.631 | 1565.8 | -0.02% | 0.75x |
| 6 | NEAR/USD | 78.554 | 2.4339 | -0.15% | 0.47x |
| 7 | SUI/USD | 77.069 | 0.6106 | -0.26% | 0.28x |
| 8 | LTC/USD | 76.641 | 43.21 | +0.42% | 0.36x |
| 9 | XDG/USD | 75.873 | 0.0499232 | +0.18% | 0.52x |
| 10 | XRP/USD | 74.782 | 0.79202 | -0.11% | 1.92x |
| 11 | XBT/USD | 74.356 | 46964.5 | +0.00% | 1.58x |
| 12 | XLM/USD | 70.449 | 0.120746 | -0.47% | 0.99x |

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

- Persisted scans: 4656; predictions: 45736; observations: 2813651.
- Matured sampled outcomes across 1/6/24/48h: 135454; gap abstentions: 43603. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50454758407 · **Generation:** 4656 · **Legacy run:** 50454758407
**Main quote time:** 2026-12-19T06:38:32.519562+00:00 · **Legacy report time:** 2026-12-19T06:39:02.083788+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03921 | 91.78 | -1.37% | 1.55x | MODERATE 66/100 | HIGH 65/100 | Do nothing |
| 2 | PEPE/USD | 4.18e-06 | 85.29 | +0.60% | 0.26x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 3 | XRP/USD | 0.79202 | 83.40 | -0.11% | 1.92x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 4 | TAO/USD | 172.4954 | 80.85 | -0.25% | 0.27x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 5 | SOL/USD | 60.14 | 80.26 | -0.12% | 0.69x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 6 | XBT/USD | 46964.5 | 80.16 | +0.00% | 1.58x | STRONG 75/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD | 1565.8 | 76.02 | -0.02% | 0.75x | WEAK 43/100 | HIGH 68/100 | Watch |
| 8 | NEAR/USD | 2.4339 | 72.56 | -0.15% | 0.47x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 9 | LTC/USD | 43.21 | 72.30 | +0.42% | 0.36x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 10 | XDG/USD | 0.0499232 | 71.98 | +0.18% | 0.52x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 11 | SUI/USD | 0.6106 | 68.59 | -0.26% | 0.28x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 12 | XLM/USD | 0.120746 | 68.05 | -0.47% | 0.99x | WEAK 39/100 | HIGH 68/100 | Watch |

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
