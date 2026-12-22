# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T09:08:16.862984+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51017666582
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e6a3bdee9756bb55e83cac3d656779d4fab48378 (atomic ledger/results publication)
**Ledger generation:** 4997 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10198 | 118.418 | 83.786 | +5.80% | +3.93% | 33.79x | 23.6 | 2026-12-22T09:08:10.583112+00:00 | Not calibrated | STRONG 95/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | GEN/USD | 0.03365 | 100.820 | 78.769 | +10.04% | +1.41% | 5.69x | 5.9 | 2026-12-22T09:08:10.583112+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | CC/USD | 0.08479 | 78.078 | 73.035 | +5.64% | +0.99% | 1.01x | 7.1 | 2026-12-22T09:08:10.583112+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ONDO/USD | 0.15372 | 77.639 | 78.746 | +4.09% | -0.20% | 0.99x | 9.8 | 2026-12-22T09:08:10.583112+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XBT/USD | 45512.1 | 71.753 | 62.990 | +1.14% | +0.18% | 1.79x | 0.0 | 2026-12-22T09:08:10.583112+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 6 | WLD/USD | 0.2467 | 70.919 | 56.523 | +3.18% | -0.12% | 2.55x | 4.0 | 2026-12-22T09:08:10.583112+00:00 | Not calibrated | MODERATE 65/100 | HIGH 66/100 | Watch | WATCH |
| 7 | FUN/USD | 0.00879 | 65.269 | 50.047 | +3.53% | +0.23% | 2.41x | 11.4 | 2026-12-22T09:08:10.583112+00:00 | Not calibrated | STRONG 83/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.7326 | 62.145 | 63.542 | +3.99% | -0.07% | 0.90x | 16.1 | 2026-12-22T09:08:10.583112+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 9 | ZEC/USD | 611.47 | 57.384 | 53.555 | +0.37% | +0.50% | 1.13x | 8.0 | 2026-12-22T09:08:10.583112+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XLM/USD | 0.111686 | 57.369 | 46.392 | +0.26% | +0.34% | 1.93x | 2.9 | 2026-12-22T09:08:10.583112+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 11 | PEARL/USD | 1.4374 | 40.796 | 41.544 | +1.29% | -0.34% | 1.10x | 6.3 | 2026-12-22T09:08:10.583112+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | BNB/USD | 443.61 | 33.378 | 38.228 | +0.59% | +0.17% | 0.43x | 3.2 | 2026-12-22T09:08:10.583112+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 83.786 | 0.10198 | +3.93% | 33.79x |
| 2 | GEN/USD | 78.769 | 0.03365 | +1.41% | 5.69x |
| 3 | ONDO/USD | 78.746 | 0.15372 | -0.20% | 0.99x |
| 4 | CC/USD | 73.035 | 0.08479 | +0.99% | 1.01x |
| 5 | DGAI/USD | 63.542 | 0.7326 | -0.07% | 0.90x |
| 6 | XBT/USD | 62.990 | 45512.1 | +0.18% | 1.79x |
| 7 | WLD/USD | 56.523 | 0.2467 | -0.12% | 2.55x |
| 8 | ZEC/USD | 53.555 | 611.47 | +0.50% | 1.13x |
| 9 | FUN/USD | 50.047 | 0.00879 | +0.23% | 2.41x |
| 10 | XLM/USD | 46.392 | 0.111686 | +0.34% | 1.93x |
| 11 | PEARL/USD | 41.544 | 1.4374 | -0.34% | 1.10x |
| 12 | BNB/USD | 38.228 | 443.61 | +0.17% | 0.43x |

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

- Persisted scans: 4997; predictions: 48620; observations: 3019297.
- Matured sampled outcomes across 1/6/24/48h: 142491; gap abstentions: 48739. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 997 (sampled only; not a success-rate estimate).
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

**Writer:** 51017666582 · **Generation:** 4997 · **Legacy run:** 51017666582
**Main quote time:** 2026-12-22T09:08:16.862984+00:00 · **Legacy report time:** 2026-12-22T09:09:07.918039+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10198 | 118.42 | +3.93% | 33.79x | STRONG 100/100 | VERY_HIGH 77/100 | Watch |
| 2 | GEN/USD | 0.03365 | 100.82 | +1.41% | 5.69x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.08479 | 78.08 | +0.99% | 1.01x | STRONG 84/100 | HIGH 62/100 | Watch |
| 4 | ONDO/USD | 0.15372 | 77.64 | -0.20% | 0.99x | WEAK 44/100 | HIGH 68/100 | Watch |
| 5 | XBT/USD ⭐ | 45512.1 | 71.75 | +0.18% | 1.79x | STRONG 81/100 | HIGH 55/100 | Watch |
| 6 | WLD/USD | 0.2467 | 70.92 | -0.12% | 2.55x | MODERATE 65/100 | HIGH 66/100 | Watch |
| 7 | FUN/USD ⭐ | 0.00879 | 65.27 | +0.23% | 2.41x | STRONG 93/100 | VERY_HIGH 73/100 | Watch |
| 8 | DGAI/USD | 0.7326 | 62.14 | -0.07% | 0.90x | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing |
| 9 | ZEC/USD ⭐ | 611.47 | 57.38 | +0.50% | 1.13x | STRONG 74/100 | HIGH 62/100 | Watch |
| 10 | XLM/USD ⭐ | 0.111686 | 57.37 | +0.34% | 1.93x | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 11 | PEARL/USD | 1.4374 | 40.80 | -0.34% | 1.10x | WEAK 30/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | BNB/USD | 443.61 | 33.38 | +0.17% | 0.43x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10118 | 100.00 | +3.93% | 33.79x | 10998 | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | CC/USD ⭐ | 0.08474 | 77.25 | +0.99% | 1.01x | 5507 | STRONG 84/100 | HIGH 62/100 | Watch |
| 3 | FUN/USD ⭐ | 0.00879 | 71.31 | +0.23% | 2.41x | 3922 | STRONG 96/100 | VERY_HIGH 73/100 | Watch |
| 4 | XBT/USD ⭐ | 45521.1 | 69.59 | +0.18% | 1.79x | 160118 | STRONG 80/100 | HIGH 55/100 | Watch |
| 5 | ZEC/USD ⭐ | 611.81 | 50.27 | +0.50% | 1.13x | 24667 | STRONG 70/100 | HIGH 62/100 | Watch |
| 6 | XLM/USD ⭐ | 0.111682 | 49.76 | +0.34% | 1.93x | 7385 | STRONG 80/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, CC/USD, XBT/USD, FUN/USD, ZEC/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
