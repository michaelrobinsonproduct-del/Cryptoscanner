# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T13:21:33.957758+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48978541669
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 72757f9d8c68d32486f8c8ec6dafe6e2ab05238b (atomic ledger/results publication)
**Ledger generation:** 3903 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 743.47 | 80.844 | 79.894 | +3.70% | +0.29% | 0.95x | 2.0 | 2026-12-12T13:21:25.360398+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 2 | XBT/USD | 47719 | 67.227 | 66.717 | +1.68% | -0.03% | 1.07x | 0.0 | 2026-12-12T13:21:25.360398+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 3 | TRX/USD | 0.271816 | 65.042 | 49.893 | +1.55% | +0.03% | 2.63x | 1.8 | 2026-12-12T13:21:25.360398+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 4 | FLR/USD | 0.004227 | 63.416 | 60.093 | +5.33% | +0.14% | 1.26x | 16.6 | 2026-12-12T13:21:25.360398+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | XRP/USD | 0.78262 | 59.389 | 62.650 | +1.10% | -0.18% | 0.76x | 0.1 | 2026-12-12T13:21:25.360398+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 6 | BNB/USD | 450.48 | 58.498 | 43.753 | +1.11% | -0.05% | 10.95x | 1.8 | 2026-12-12T13:21:25.360398+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1465.56 | 57.090 | 62.757 | +1.16% | +0.02% | 0.42x | 0.7 | 2026-12-12T13:21:25.360398+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SOL/USD | 57.89 | 55.613 | 61.467 | +1.05% | +0.05% | 0.39x | 1.7 | 2026-12-12T13:21:25.360398+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LTC/USD | 38.82 | 54.776 | 55.320 | +0.41% | -0.59% | 1.24x | 5.2 | 2026-12-12T13:21:25.360398+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 10 | DGAI/USD | 0.7879 | 52.290 | 54.611 | +2.59% | -0.48% | 1.01x | 15.0 | 2026-12-12T13:21:25.360398+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 11 | ENA/USD | 0.0988 | 51.051 | 52.733 | +2.60% | +0.41% | 0.63x | 20.3 | 2026-12-12T13:21:25.360398+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 12 | CC/USD | 0.07011 | 50.282 | 37.319 | +0.99% | +0.10% | 2.25x | 5.7 | 2026-12-12T13:21:25.360398+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 79.894 | 743.47 | +0.29% | 0.95x |
| 2 | XBT/USD | 66.717 | 47719 | -0.03% | 1.07x |
| 3 | ETH/USD | 62.757 | 1465.56 | +0.02% | 0.42x |
| 4 | XRP/USD | 62.650 | 0.78262 | -0.18% | 0.76x |
| 5 | SOL/USD | 61.467 | 57.89 | +0.05% | 0.39x |
| 6 | FLR/USD | 60.093 | 0.004227 | +0.14% | 1.26x |
| 7 | LTC/USD | 55.320 | 38.82 | -0.59% | 1.24x |
| 8 | DGAI/USD | 54.611 | 0.7879 | -0.48% | 1.01x |
| 9 | ENA/USD | 52.733 | 0.0988 | +0.41% | 0.63x |
| 10 | TRX/USD | 49.893 | 0.271816 | +0.03% | 2.63x |
| 11 | BNB/USD | 43.753 | 450.48 | -0.05% | 10.95x |
| 12 | CC/USD | 37.319 | 0.07011 | +0.10% | 2.25x |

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

- Persisted scans: 3903; predictions: 37073; observations: 2361988.
- Matured sampled outcomes across 1/6/24/48h: 107401; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 820 (sampled only; not a success-rate estimate).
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

**Writer:** 48978541669 · **Generation:** 3903 · **Legacy run:** 48978541669
**Main quote time:** 2026-12-12T13:21:33.957758+00:00 · **Legacy report time:** 2026-12-12T13:22:24.004556+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 743.47 | 80.84 | +0.29% | 0.95x | STRONG 70/100 | HIGH 62/100 | Watch |
| 2 | XBT/USD | 47719 | 67.23 | -0.03% | 1.07x | WEAK 44/100 | HIGH 68/100 | Watch |
| 3 | TRX/USD | 0.271816 | 65.04 | +0.03% | 2.63x | STRONG 78/100 | HIGH 55/100 | Watch |
| 4 | FLR/USD ⭐ | 0.004227 | 63.42 | +0.14% | 1.26x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 5 | XRP/USD | 0.78262 | 59.39 | -0.18% | 0.76x | WEAK 35/100 | HIGH 68/100 | Watch |
| 6 | BNB/USD | 450.48 | 58.50 | -0.05% | 10.95x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD | 1465.56 | 57.09 | +0.02% | 0.42x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 8 | SOL/USD | 57.89 | 55.61 | +0.05% | 0.39x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 9 | LTC/USD | 38.82 | 54.78 | -0.59% | 1.24x | WEAK 37/100 | HIGH 68/100 | Watch |
| 10 | DGAI/USD | 0.7879 | 52.29 | -0.48% | 1.01x | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing |
| 11 | ENA/USD | 0.0988 | 51.05 | +0.41% | 0.63x | MODERATE 46/100 | VERY_HIGH 82/100 | Watch |
| 12 | CC/USD | 0.07011 | 50.28 | +0.10% | 2.25x | STRONG 70/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FLR/USD ⭐ | 0.004232 | 62.99 | +0.14% | 1.26x | 1547 | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** FLR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
