# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T10:41:02.335331+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51035417511
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7d5594c57bea611e41e938e6662cae486e15e828 (atomic ledger/results publication)
**Ledger generation:** 5006 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 576; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.15726 | 114.768 | 94.904 | +6.49% | +0.97% | 3.28x | 10.2 | 2026-12-22T10:40:54.272424+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | WLD/USD | 0.2615 | 109.491 | 81.110 | +9.37% | +2.68% | 3.57x | 3.8 | 2026-12-22T10:40:54.272424+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ALGO/USD | 0.10119 | 87.056 | 86.399 | +4.98% | +0.58% | 0.78x | 6.9 | 2026-12-22T10:40:54.272424+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 4 | GRASS/USD | 0.3126 | 84.150 | 67.867 | +6.51% | +0.26% | 5.44x | 19.2 | 2026-12-22T10:40:54.272424+00:00 | Not calibrated | STRONG 92/100 | HIGH 66/100 | Consider small entry | WATCH |
| 5 | HYPE/USD | 66.31 | 83.394 | 65.735 | +1.75% | +0.53% | 2.90x | 3.0 | 2026-12-22T10:40:54.272424+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | CC/USD | 0.08427 | 68.928 | 72.026 | +5.00% | -0.71% | 1.04x | 1.2 | 2026-12-22T10:40:54.272424+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 7 | TRX/USD | 0.278915 | 66.838 | 50.373 | +0.53% | +0.29% | 2.50x | 1.6 | 2026-12-22T10:40:54.272424+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XBT/USD | 45631.2 | 65.221 | 64.842 | +1.41% | +0.60% | 0.74x | 0.0 | 2026-12-22T10:40:54.272424+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ZEC/USD | 616.85 | 63.582 | 61.881 | +1.25% | +0.80% | 0.77x | 3.7 | 2026-12-22T10:40:54.272424+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 10 | LTC/USD | 42.07 | 63.179 | 55.389 | +0.98% | +0.99% | 1.29x | 2.4 | 2026-12-22T10:40:54.272424+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XLM/USD | 0.111812 | 62.365 | 45.912 | +0.37% | +0.65% | 2.32x | 3.4 | 2026-12-22T10:40:54.272424+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 12 | DGAI/USD | 0.72668 | 55.756 | 52.138 | +3.15% | +0.18% | 1.27x | 27.0 | 2026-12-22T10:40:54.272424+00:00 | Not calibrated | WEAK 43/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 94.904 | 0.15726 | +0.97% | 3.28x |
| 2 | ALGO/USD | 86.399 | 0.10119 | +0.58% | 0.78x |
| 3 | WLD/USD | 81.110 | 0.2615 | +2.68% | 3.57x |
| 4 | CC/USD | 72.026 | 0.08427 | -0.71% | 1.04x |
| 5 | GRASS/USD | 67.867 | 0.3126 | +0.26% | 5.44x |
| 6 | HYPE/USD | 65.735 | 66.31 | +0.53% | 2.90x |
| 7 | XBT/USD | 64.842 | 45631.2 | +0.60% | 0.74x |
| 8 | ZEC/USD | 61.881 | 616.85 | +0.80% | 0.77x |
| 9 | LTC/USD | 55.389 | 42.07 | +0.99% | 1.29x |
| 10 | DGAI/USD | 52.138 | 0.72668 | +0.18% | 1.27x |
| 11 | TRX/USD | 50.373 | 0.278915 | +0.29% | 2.50x |
| 12 | XLM/USD | 45.912 | 0.111812 | +0.65% | 2.32x |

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

- Persisted scans: 5006; predictions: 48727; observations: 3024673.
- Matured sampled outcomes across 1/6/24/48h: 142723; gap abstentions: 48801. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51035417511 · **Generation:** 5006 · **Legacy run:** 51035417511
**Main quote time:** 2026-12-22T10:41:02.335331+00:00 · **Legacy report time:** 2026-12-22T10:41:55.397907+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.15726 | 114.77 | +0.97% | 3.28x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | WLD/USD ⭐ | 0.2615 | 109.49 | +2.68% | 3.57x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ALGO/USD | 0.10119 | 87.06 | +0.58% | 0.78x | STRONG 74/100 | HIGH 62/100 | Watch |
| 4 | GRASS/USD ⭐ | 0.3126 | 84.15 | +0.26% | 5.44x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 5 | HYPE/USD ⭐ | 66.31 | 83.39 | +0.53% | 2.90x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | CC/USD | 0.08427 | 68.93 | -0.71% | 1.04x | WEAK 44/100 | HIGH 68/100 | Watch |
| 7 | TRX/USD ⭐ | 0.278915 | 66.84 | +0.29% | 2.50x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 8 | XBT/USD | 45631.2 | 65.22 | +0.60% | 0.74x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 9 | ZEC/USD | 616.85 | 63.58 | +0.80% | 0.77x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 10 | LTC/USD ⭐ | 42.07 | 63.18 | +0.99% | 1.29x | STRONG 77/100 | HIGH 55/100 | Watch |
| 11 | XLM/USD | 0.111812 | 62.37 | +0.65% | 2.32x | STRONG 86/100 | HIGH 55/100 | Watch |
| 12 | DGAI/USD ⭐ | 0.72668 | 55.76 | +0.18% | 1.27x | MODERATE 53/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.15692 | 95.92 | +0.97% | 3.28x | 30172 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | WLD/USD ⭐ | 0.2602 | 90.79 | +2.68% | 3.57x | 5296 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 66.19 | 70.90 | +0.53% | 2.90x | 12786 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | GRASS/USD ⭐ | 0.3126 | 70.15 | +0.26% | 5.44x | 1426 | STRONG 95/100 | HIGH 66/100 | Consider small entry |
| 5 | DGAI/USD ⭐ | 0.72655 | 69.37 | +0.18% | 1.27x | 41877 | MODERATE 65/100 | HIGH 61/100 | Watch |
| 6 | LTC/USD ⭐ | 42.18 | 63.19 | +0.99% | 1.29x | 12022 | STRONG 77/100 | HIGH 55/100 | Watch |
| 7 | TRX/USD ⭐ | 0.278915 | 60.31 | +0.29% | 2.50x | 5823 | STRONG 95/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ONDO/USD, WLD/USD, GRASS/USD, HYPE/USD, TRX/USD, LTC/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
