# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T19:33:16.214128+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50529492570
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2aee3f02af8e1c570ec6e4a6d1b4bb38a18eab85 (atomic ledger/results publication)
**Ledger generation:** 4710 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1289 | 107.060 | 90.494 | +7.15% | +0.31% | 7.05x | 7.7 | 2026-12-19T19:33:08.141506+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | LTC/USD | 43.7 | 106.805 | 86.024 | +4.60% | +1.16% | 10.60x | 2.3 | 2026-12-19T19:33:08.141506+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | TAO/USD | 177.6045 | 101.927 | 96.550 | +8.15% | -0.12% | 1.60x | 6.9 | 2026-12-19T19:33:08.141506+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PEPE/USD | 4.157e-06 | 88.867 | 88.806 | +5.00% | +0.39% | 0.81x | 2.4 | 2026-12-19T19:33:08.141506+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XMR/USD | 373.3 | 87.169 | 81.496 | +4.28% | +0.26% | 1.44x | 7.0 | 2026-12-19T19:33:08.141506+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.03818 | 80.412 | 87.833 | +6.41% | -0.42% | 0.47x | 5.2 | 2026-12-19T19:33:08.141506+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | SOL/USD | 59.97 | 78.295 | 81.831 | +3.95% | +0.15% | 0.57x | 1.7 | 2026-12-19T19:33:08.141506+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | WLD/USD | 0.2588 | 76.642 | 81.162 | +10.32% | +0.54% | 0.28x | 11.6 | 2026-12-19T19:33:08.141506+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | SUI/USD | 0.6028 | 75.713 | 68.630 | +2.07% | +0.57% | 1.42x | 1.7 | 2026-12-19T19:33:08.141506+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XRP/USD | 0.79197 | 74.624 | 74.863 | +2.85% | +0.15% | 0.90x | 0.1 | 2026-12-19T19:33:08.141506+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XBT/USD | 47017.4 | 73.546 | 75.167 | +2.88% | +0.21% | 0.74x | 0.0 | 2026-12-19T19:33:08.141506+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ZEC/USD | 677.18 | 72.293 | 55.032 | +0.34% | +0.45% | 2.92x | 4.7 | 2026-12-19T19:33:08.141506+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.550 | 177.6045 | -0.12% | 1.60x |
| 2 | ENA/USD | 90.494 | 0.1289 | +0.31% | 7.05x |
| 3 | PEPE/USD | 88.806 | 4.157e-06 | +0.39% | 0.81x |
| 4 | NIGHT/USD | 87.833 | 0.03818 | -0.42% | 0.47x |
| 5 | LTC/USD | 86.024 | 43.7 | +1.16% | 10.60x |
| 6 | SOL/USD | 81.831 | 59.97 | +0.15% | 0.57x |
| 7 | XMR/USD | 81.496 | 373.3 | +0.26% | 1.44x |
| 8 | WLD/USD | 81.162 | 0.2588 | +0.54% | 0.28x |
| 9 | XBT/USD | 75.167 | 47017.4 | +0.21% | 0.74x |
| 10 | XRP/USD | 74.863 | 0.79197 | +0.15% | 0.90x |
| 11 | SUI/USD | 68.630 | 0.6028 | +0.57% | 1.42x |
| 12 | ZEC/USD | 55.032 | 677.18 | +0.45% | 2.92x |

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

- Persisted scans: 4710; predictions: 46384; observations: 2846131.
- Matured sampled outcomes across 1/6/24/48h: 136738; gap abstentions: 44846. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50529492570 · **Generation:** 4710 · **Legacy run:** 50529492570
**Main quote time:** 2026-12-19T19:33:16.214128+00:00 · **Legacy report time:** 2026-12-19T19:33:46.405648+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1289 | 107.06 | +0.31% | 7.05x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 43.7 | 106.80 | +1.16% | 10.60x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | TAO/USD | 177.6045 | 101.93 | -0.12% | 1.60x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | PEPE/USD | 4.157e-06 | 88.87 | +0.39% | 0.81x | STRONG 74/100 | HIGH 62/100 | Watch |
| 5 | XMR/USD ⭐ | 373.3 | 87.17 | +0.26% | 1.44x | STRONG 99/100 | HIGH 55/100 | Watch |
| 6 | NIGHT/USD | 0.03818 | 80.41 | -0.42% | 0.47x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 7 | SOL/USD | 59.97 | 78.30 | +0.15% | 0.57x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 8 | WLD/USD | 0.2588 | 76.64 | +0.54% | 0.28x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 9 | SUI/USD | 0.6028 | 75.71 | +0.57% | 1.42x | STRONG 83/100 | HIGH 55/100 | Watch |
| 10 | XRP/USD | 0.79197 | 74.62 | +0.15% | 0.90x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 11 | XBT/USD | 47017.4 | 73.55 | +0.21% | 0.74x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 12 | ZEC/USD | 677.18 | 72.29 | +0.45% | 2.92x | STRONG 91/100 | HIGH 55/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 43.68 | 100.00 | +1.16% | 10.60x | 17540 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1291 | 90.59 | +0.31% | 7.05x | 6329 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD ⭐ | 373.51 | 89.67 | +0.26% | 1.44x | 10803 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | INJ/USD | 5.083 | 88.07 | +0.45% | 3.19x | 3871 | STRONG 99/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ENA/USD, LTC/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
