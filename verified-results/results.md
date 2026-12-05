# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T23:35:19.024589+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47582641431
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 3d0601edf1b899ad2293207345a5b8c659fd0297 (atomic ledger/results publication)
**Ledger generation:** 3177 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 2.971e-06 | 109.274 | 98.316 | +6.83% | -0.34% | 2.26x | 3.4 | 2026-12-05T23:35:10.673270+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XLM/USD | 0.11508 | 101.239 | 98.045 | +10.93% | -0.89% | 1.77x | 3.9 | 2026-12-05T23:35:10.673270+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | VVV/USD | 23.183 | 92.383 | 98.059 | +7.23% | -0.51% | 0.69x | 3.9 | 2026-12-05T23:35:10.673270+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | SKY/USD | 0.04313 | 84.776 | 74.371 | +7.83% | -0.92% | 2.60x | 9.3 | 2026-12-05T23:35:10.673270+00:00 | Not calibrated | STRONG 72/100 | HIGH 66/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.7384 | 83.506 | 76.329 | +7.14% | -0.07% | 1.75x | 5.4 | 2026-12-05T23:35:10.673270+00:00 | Not calibrated | MODERATE 62/100 | HIGH 66/100 | Watch | WATCH |
| 6 | TON/USD | 0.76 | 77.875 | 68.726 | +10.63% | -1.17% | 2.70x | 26.3 | 2026-12-05T23:35:10.673270+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 7 | ENA/USD | 0.0874 | 70.594 | 63.310 | +2.82% | -0.57% | 2.01x | 22.9 | 2026-12-05T23:35:10.673270+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | BILL/USD | 0.003474 | 68.264 | 71.228 | +9.25% | -0.09% | 0.75x | 11.5 | 2026-12-05T23:35:10.673270+00:00 | Not calibrated | WEAK 34/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | ICP/USD | 1.538 | 45.294 | 40.630 | +1.52% | +0.46% | 1.24x | 13.0 | 2026-12-05T23:35:10.673270+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | APT/USD | 0.3188 | 38.756 | 38.064 | +1.17% | +0.75% | 0.69x | 6.3 | 2026-12-05T23:35:10.673270+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | SEI/USD | 0.02902 | 30.418 | 40.059 | +1.33% | -0.10% | 0.09x | 6.9 | 2026-12-05T23:35:10.673270+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | XDC/USD | 0.02376 | 22.211 | 31.777 | +0.59% | +0.00% | 0.04x | 16.9 | 2026-12-05T23:35:10.673270+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 98.316 | 2.971e-06 | -0.34% | 2.26x |
| 2 | VVV/USD | 98.059 | 23.183 | -0.51% | 0.69x |
| 3 | XLM/USD | 98.045 | 0.11508 | -0.89% | 1.77x |
| 4 | TRUMP/USD | 76.329 | 0.7384 | -0.07% | 1.75x |
| 5 | SKY/USD | 74.371 | 0.04313 | -0.92% | 2.60x |
| 6 | BILL/USD | 71.228 | 0.003474 | -0.09% | 0.75x |
| 7 | TON/USD | 68.726 | 0.76 | -1.17% | 2.70x |
| 8 | ENA/USD | 63.310 | 0.0874 | -0.57% | 2.01x |
| 9 | ICP/USD | 40.630 | 1.538 | +0.46% | 1.24x |
| 10 | SEI/USD | 40.059 | 0.02902 | -0.10% | 0.09x |
| 11 | APT/USD | 38.064 | 0.3188 | +0.75% | 0.69x |
| 12 | XDC/USD | 31.777 | 0.02376 | +0.00% | 0.04x |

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

- Persisted scans: 3177; predictions: 29085; observations: 1926785.
- Matured sampled outcomes across 1/6/24/48h: 81042; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 439 (sampled only; not a success-rate estimate).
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

**Writer:** 47582641431 · **Generation:** 3177 · **Legacy run:** 47582641431
**Main quote time:** 2026-12-05T23:35:19.024589+00:00 · **Legacy report time:** 2026-12-05T23:35:48.683184+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 2.971e-06 | 109.27 | -0.34% | 2.26x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | XLM/USD | 0.11508 | 101.24 | -0.89% | 1.77x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | VVV/USD | 23.183 | 92.38 | -0.51% | 0.69x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 4 | SKY/USD | 0.04313 | 84.78 | -0.92% | 2.60x | STRONG 72/100 | HIGH 66/100 | Watch |
| 5 | TRUMP/USD | 0.7384 | 83.51 | -0.07% | 1.75x | MODERATE 62/100 | HIGH 66/100 | Watch |
| 6 | TON/USD | 0.76 | 77.87 | -1.17% | 2.70x | MODERATE 59/100 | VERY_HIGH 77/100 | Watch |
| 7 | ENA/USD | 0.0874 | 70.59 | -0.57% | 2.01x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |
| 8 | BILL/USD | 0.003474 | 68.26 | -0.09% | 0.75x | WEAK 34/100 | EXTREME 87/100 | Do nothing |
| 9 | ICP/USD | 1.538 | 45.29 | +0.46% | 1.24x | MODERATE 53/100 | VERY_HIGH 73/100 | Watch |
| 10 | APT/USD | 0.3188 | 38.76 | +0.75% | 0.69x | MODERATE 49/100 | VERY_HIGH 75/100 | Watch |
| 11 | SEI/USD | 0.02902 | 30.42 | -0.10% | 0.09x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | XDC/USD | 0.02376 | 22.21 | +0.00% | 0.04x | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing |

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
