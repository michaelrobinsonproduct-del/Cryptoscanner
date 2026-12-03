# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T03:43:11.912013+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47029330709
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 049f07d043f4a3406e16518ef5598e4e744273ba (atomic ledger/results publication)
**Ledger generation:** 2813 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BILL/USD | 0.005905 | 78.042 | 53.557 | +3.80% | +4.93% | 0.98x | 20.3 | 2026-12-03T03:43:02.921423+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 84/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.2157 | 72.566 | 69.819 | +2.36% | +0.62% | 0.96x | 3.4 | 2026-12-03T03:43:02.921423+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ZEC/USD | 780.01 | 65.273 | 62.626 | +1.31% | -0.12% | 1.32x | 3.1 | 2026-12-03T03:43:02.921423+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 71.09 | 64.412 | 60.355 | +0.87% | +0.03% | 1.39x | 1.4 | 2026-12-03T03:43:02.921423+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ETH/USD | 1661.29 | 63.858 | 61.743 | +0.97% | +0.01% | 1.20x | 0.1 | 2026-12-03T03:43:02.921423+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XBT/USD | 59308.1 | 58.097 | 60.250 | +0.75% | +0.01% | 0.78x | 0.0 | 2026-12-03T03:43:02.921423+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XMR/USD | 393.08 | 55.244 | 60.672 | +1.16% | -0.01% | 0.46x | 4.8 | 2026-12-03T03:43:02.921423+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | SUI/USD | 0.6651 | 53.601 | 55.024 | +1.05% | -0.06% | 0.89x | 1.5 | 2026-12-03T03:43:02.921423+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | XRP/USD | 0.92864 | 49.503 | 56.699 | +0.25% | +0.04% | 0.26x | 0.1 | 2026-12-03T03:43:02.921423+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | HBAR/USD | 0.05014 | 48.713 | 34.213 | +0.32% | -0.10% | 3.35x | 4.0 | 2026-12-03T03:43:02.921423+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 11 | ADA/USD | 0.145154 | 47.367 | 52.652 | +1.07% | +0.00% | 0.47x | 4.5 | 2026-12-03T03:43:02.921423+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0579144 | 39.754 | 47.007 | +0.33% | +0.03% | 0.26x | 0.0 | 2026-12-03T03:43:02.921423+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 69.819 | 3.2157 | +0.62% | 0.96x |
| 2 | ZEC/USD | 62.626 | 780.01 | -0.12% | 1.32x |
| 3 | ETH/USD | 61.743 | 1661.29 | +0.01% | 1.20x |
| 4 | XMR/USD | 60.672 | 393.08 | -0.01% | 0.46x |
| 5 | SOL/USD | 60.355 | 71.09 | +0.03% | 1.39x |
| 6 | XBT/USD | 60.250 | 59308.1 | +0.01% | 0.78x |
| 7 | XRP/USD | 56.699 | 0.92864 | +0.04% | 0.26x |
| 8 | SUI/USD | 55.024 | 0.6651 | -0.06% | 0.89x |
| 9 | BILL/USD | 53.557 | 0.005905 | +4.93% | 0.98x |
| 10 | ADA/USD | 52.652 | 0.145154 | +0.00% | 0.47x |
| 11 | XDG/USD | 47.007 | 0.0579144 | +0.03% | 0.26x |
| 12 | HBAR/USD | 34.213 | 0.05014 | -0.10% | 3.35x |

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

- Persisted scans: 2813; predictions: 25797; observations: 1706019.
- Matured sampled outcomes across 1/6/24/48h: 71783; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 369 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47029330709 · **Generation:** 2813 · **Legacy run:** 47029330709
**Main quote time:** 2026-12-03T03:43:11.912013+00:00 · **Legacy report time:** 2026-12-03T03:43:51.771306+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BILL/USD | 0.005905 | 78.04 | +4.93% | 0.98x | MODERATE 59/100 | VERY_HIGH 84/100 | Watch |
| 2 | NEAR/USD | 3.2157 | 72.57 | +0.62% | 0.96x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 3 | ZEC/USD | 780.01 | 65.27 | -0.12% | 1.32x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD | 71.09 | 64.41 | +0.03% | 1.39x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD | 1661.29 | 63.86 | +0.01% | 1.20x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 6 | XBT/USD | 59308.1 | 58.10 | +0.01% | 0.78x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 7 | XMR/USD | 393.08 | 55.24 | -0.01% | 0.46x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | SUI/USD | 0.6651 | 53.60 | -0.06% | 0.89x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 9 | XRP/USD | 0.92864 | 49.50 | +0.04% | 0.26x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 10 | HBAR/USD | 0.05014 | 48.71 | -0.10% | 3.35x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 11 | ADA/USD | 0.145154 | 47.37 | +0.00% | 0.47x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD | 0.0579144 | 39.75 | +0.03% | 0.26x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD | 1.5145 | 67.80 | +0.17% | 1.34x | 4383 | MODERATE 64/100 | HIGH 66/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
