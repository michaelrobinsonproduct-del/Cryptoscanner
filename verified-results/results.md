# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T14:19:19.456497+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47124427172
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 944bb6dbe7c38520a87a26a1a77e419206a06d68 (atomic ledger/results publication)
**Ledger generation:** 2870 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 807.21 | 113.013 | 80.528 | +4.84% | +5.09% | 1.75x | 16.7 | 2026-12-03T14:19:14.001696+00:00 | Not calibrated | STRONG 90/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.8336 | 109.544 | 77.027 | +7.48% | +5.22% | 1.75x | 15.6 | 2026-12-03T14:19:14.001696+00:00 | Not calibrated | STRONG 90/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 3 | NEAR/USD | 3.3388 | 104.476 | 95.517 | +6.28% | +1.43% | 1.18x | 6.9 | 2026-12-03T14:19:14.001696+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 4 | INJ/USD | 6.307 | 91.803 | 74.204 | +4.70% | +3.66% | 0.93x | 7.9 | 2026-12-03T14:19:14.001696+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | CT/USD | 0.1435 | 81.364 | 66.148 | +6.69% | +0.97% | 2.04x | 20.9 | 2026-12-03T14:19:14.001696+00:00 | Not calibrated | STRONG 86/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | BAT/USD | 0.07459 | 81.119 | 53.910 | +5.31% | +2.44% | 3.46x | 30.8 | 2026-12-03T14:19:14.001696+00:00 | Not calibrated | STRONG 86/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | PAXG/USD | 3724.4 | 76.721 | 73.317 | +2.62% | -0.31% | 1.50x | 0.0 | 2026-12-03T14:19:14.001696+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XPL/USD | 0.04671 | 69.673 | 47.288 | +2.77% | +1.48% | 11.50x | 10.7 | 2026-12-03T14:19:14.001696+00:00 | Not calibrated | STRONG 85/100 | HIGH 66/100 | Watch | WATCH |
| 9 | FET/USD | 0.1207 | 67.066 | 42.768 | +1.34% | +1.86% | 13.07x | 8.3 | 2026-12-03T14:19:14.001696+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ARB/USD | 0.1174 | 65.568 | 36.458 | +0.77% | +3.88% | 1.97x | 8.5 | 2026-12-03T14:19:14.001696+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | OP/USD | 0.07312 | 62.601 | 44.886 | +2.02% | +2.51% | 1.51x | 4.1 | 2026-12-03T14:19:14.001696+00:00 | Not calibrated | STRONG 76/100 | HIGH 60/100 | Watch | WATCH |
| 12 | XAUT/USD | 3721.8 | 58.195 | 55.375 | +2.47% | -0.22% | 1.39x | 1.1 | 2026-12-03T14:19:14.001696+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 95.517 | 3.3388 | +1.43% | 1.18x |
| 2 | ZEC/USD | 80.528 | 807.21 | +5.09% | 1.75x |
| 3 | TRUMP/USD | 77.027 | 0.8336 | +5.22% | 1.75x |
| 4 | INJ/USD | 74.204 | 6.307 | +3.66% | 0.93x |
| 5 | PAXG/USD | 73.317 | 3724.4 | -0.31% | 1.50x |
| 6 | CT/USD | 66.148 | 0.1435 | +0.97% | 2.04x |
| 7 | XAUT/USD | 55.375 | 3721.8 | -0.22% | 1.39x |
| 8 | BAT/USD | 53.910 | 0.07459 | +2.44% | 3.46x |
| 9 | XPL/USD | 47.288 | 0.04671 | +1.48% | 11.50x |
| 10 | OP/USD | 44.886 | 0.07312 | +2.51% | 1.51x |
| 11 | FET/USD | 42.768 | 0.1207 | +1.86% | 13.07x |
| 12 | ARB/USD | 36.458 | 0.1174 | +3.88% | 1.97x |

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

- Persisted scans: 2870; predictions: 26143; observations: 1740787.
- Matured sampled outcomes across 1/6/24/48h: 72778; gap abstentions: 27399. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 396 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47124427172 · **Generation:** 2870 · **Legacy run:** 47124427172
**Main quote time:** 2026-12-03T14:19:19.456497+00:00 · **Legacy report time:** 2026-12-03T14:20:18.248415+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 807.21 | 113.01 | +5.09% | 1.75x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.8336 | 109.54 | +5.22% | 1.75x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 3 | NEAR/USD | 3.3388 | 104.48 | +1.43% | 1.18x | STRONG 85/100 | HIGH 62/100 | Watch |
| 4 | INJ/USD | 6.307 | 91.80 | +3.66% | 0.93x | STRONG 76/100 | VERY_HIGH 72/100 | Watch |
| 5 | CT/USD | 0.1435 | 81.36 | +0.97% | 2.04x | STRONG 86/100 | VERY_HIGH 79/100 | Watch |
| 6 | BAT/USD ⭐ | 0.07459 | 81.12 | +2.44% | 3.46x | STRONG 96/100 | VERY_HIGH 72/100 | Watch |
| 7 | PAXG/USD | 3724.4 | 76.72 | -0.31% | 1.50x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 8 | XPL/USD ⭐ | 0.04671 | 69.67 | +1.48% | 11.50x | STRONG 95/100 | HIGH 66/100 | Consider small entry |
| 9 | FET/USD ⭐ | 0.1207 | 67.07 | +1.86% | 13.07x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 10 | ARB/USD | 0.1174 | 65.57 | +3.88% | 1.97x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 11 | OP/USD ⭐ | 0.07312 | 62.60 | +2.51% | 1.51x | STRONG 86/100 | HIGH 60/100 | Consider small entry |
| 12 | XAUT/USD | 3721.8 | 58.20 | -0.22% | 1.39x | MODERATE 49/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 812.35 | 94.61 | +2.63% | 1.43x | 57995 | STRONG 97/100 | HIGH 61/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.845 | 85.71 | +2.88% | 1.43x | 7034 | STRONG 93/100 | HIGH 61/100 | Watch |
| 3 | BAT/USD ⭐ | 0.07492 | 83.12 | +1.27% | 3.49x | 2708 | STRONG 97/100 | VERY_HIGH 72/100 | Watch |
| 4 | XPL/USD ⭐ | 0.04696 | 77.27 | +1.08% | 5.88x | 4757 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 5 | FET/USD ⭐ | 0.1212 | 62.52 | +2.28% | 8.87x | 3762 | STRONG 91/100 | HIGH 61/100 | Consider small entry |
| 6 | OP/USD ⭐ | 0.0733 | 55.47 | +1.24% | 1.19x | 2645 | STRONG 73/100 | HIGH 67/100 | Watch |
| 7 | NIGHT/USD | 0.0481 | 48.12 | +1.37% | 1.17x | 18180 | MODERATE 54/100 | HIGH 68/100 | Watch |

**Same-run overlap:** ZEC/USD, TRUMP/USD, BAT/USD, XPL/USD, FET/USD, OP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
